"""Verificação leve da lista HugoTV, sem dependências externas."""
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
from urllib.error import HTTPError
from urllib.request import urlopen
import os
import re
import sys

lines = Path("HugoTV.m3u").read_text(encoding="utf-8-sig").splitlines()
if lines[:1] != ["#EXTM3U"] or len(lines) < 3 or len(lines) % 2 != 1:
    sys.exit("Cabeçalho ou número de linhas inválido.")
channels = []
for meta, url in zip(lines[1::2], lines[2::2]):
    match = re.fullmatch(r'#EXTINF:-1 tvg-id="([^"]+)" tvg-logo="(https?://[^"]+)" group-title="([^"]+)",(.+)', meta)
    axn_movies = url == "http://50.7.120.34:8080/AXN_BLACK/index.m3u8"
    if not match or not (axn_movies or re.fullmatch(r'https://[^\s]+', url)):
        sys.exit(f"Entrada inválida: {meta}")
    channels.append((match[3], match[4], url))
if len(set(c[2] for c in channels)) != len(channels):
    sys.exit("Endereços repetidos.")
print(f"{len(channels)} canais em {len(set(c[0] for c in channels))} grupos.")
if "--local" in sys.argv:
    sys.exit(0)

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
