"""Valida a lista publicada e, com --gerar, combina duas listas locais."""
from pathlib import Path
from urllib.parse import urlsplit
from collections import Counter
import ipaddress
import re
import sys

out = Path("HugoTV.m3u")
canal = 'https://dy4isoelz3s0x.cloudfront.net/0_hd.m3u8'
first = '#EXTINF:-1 tvg-id="Canal11.pt" tvg-logo="https://raw.githubusercontent.com/LITUATUI/M3UPT/main/logos/Canal11.pt.png" group-title="Favoritos",Canal 11 Internacional'

def allowed(url):
    u = urlsplit(url)
    if u.scheme not in ('http','https') or not u.hostname or u.username is not None:
        return False
    try:
        if not ipaddress.ip_address(u.hostname).is_global:
            return False
    except ValueError:
        if '.' not in u.hostname or u.hostname.endswith(('.local','.internal')):
            return False
    return not re.search(r'(?i)(token|auth|password|username|signature|api_key|sessionid|pass|key)=|/live/[^/]+/[^/]+/\d+|^https?://[^/]+:\d+/[^/]+/[^/]+/\d+(?:\.\w+)?$',url)

def entries(path):
    lines = path.read_text(encoding="utf-8-sig").splitlines()
    if not lines[0].startswith('#EXTM3U'):
        raise ValueError('Cabeçalho inválido')
    meta = []
    for line in map(str.strip,lines[1:]):
        if line.startswith('#EXTINF:'):
            if meta: raise ValueError('Falta URL')
            meta = [line]
        elif line.startswith(('#EXTVLCOPT:http-user-agent=', '#EXTVLCOPT:http-referrer=')):
            meta.append(line)
        elif line and not line.startswith('#'):
            if not meta or not meta[0].startswith('#EXTINF:'): raise ValueError('Falta nome')
            yield meta,line
            meta = []
    if meta: raise ValueError('Lista incompleta')

if sys.argv[1:2] == ['--gerar']:
    if len(sys.argv)!=4: sys.exit('Indica os dois ficheiros de origem.')
    result = ['#EXTM3U',first,canal]
    seen = {canal}
    for path,group in zip(sys.argv[2:],['Português','Desporto internacional']):
        stats = Counter()
        for meta,url in entries(Path(path)):
            if not allowed(url) or any(not allowed(x.split('=',1)[1]) for x in meta[1:] if 'http-referrer=' in x):
                stats['excluídas']+=1
                continue
            if url in seen:
                stats['repetidas']+=1
                continue
            seen.add(url)
            meta[0]=re.sub('group-title="[^"]*"',f'group-title="{group}"',meta[0])
            result.extend([*meta,url])
            stats['incluídas']+=1
        print(group,stats)
        if not stats['incluídas']: sys.exit('Grupo vazio')
    out.write_text('\n'.join(result)+'\n',encoding='utf-8')

rows=list(entries(out))
urls=[u for _,u in rows]
if urls[0]!=canal or len(set(urls))!=len(rows) or not all(map(allowed,urls)):
    sys.exit('Verifica as ligações')
print(len(rows),Counter(re.search('group-title="([^"]+)"',m[0])[1] for m,u in rows))

if len(sys.argv)>1:
    sys.exit(0)

from concurrent.futures import ThreadPoolExecutor
from urllib.error import HTTPError
from urllib.request import urlopen
import os

channels=[(re.search('group-title="([^"]+)"',m[0])[1],m[0].split('",')[-1],u) for m,u in rows]
def test(channel):
    group, name, url = channel
    try:
        with urlopen(url, timeout=9) as response:
            header = response.read(256).decode("utf-8-sig", "replace").lstrip()
            result = "OK" if header.startswith("#EXTM3U") else "Sem cabeçalho HLS"
    except HTTPError as exc:
        result = f"HTTP {exc.code}"
    except (OSError, ValueError) as exc:
        result = type(exc).__name__
    return group, name, result

with ThreadPoolExecutor(max_workers=5) as pool:
    rows = list(pool.map(test, channels))
passed = sum(r[2] == "OK" for r in rows)
report = [f"## HugoTV · {passed}/{len(rows)} ligações devolveram HLS", "",
          "O teste confirma o manifesto, sem avaliar imagem ou som. Podem existir restrições regionais.", "",
          "| Grupo | Canal | Resultado |", "|---|---|---|"]
report.extend("| " + " | ".join(row) + " |" for row in rows)
summary = "\n".join(report) + "\n"
print(summary)
if "GITHUB_STEP_SUMMARY" in os.environ:
    Path(os.environ["GITHUB_STEP_SUMMARY"]).write_text(summary)
if not passed:
    sys.exit("Não foi possível confirmar nenhuma ligação.")
