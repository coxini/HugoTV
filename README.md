# HugoTV

[Lista M3U](https://raw.githubusercontent.com/coxini/HugoTV/main/HugoTV.m3u) · [Estado das ligações](https://github.com/coxini/HugoTV/actions/workflows/verificar.yml)

## Ver televisão

No GigaPlay, com o carro estacionado, abre **TV → My TV**. Lê o código QR com o telemóvel, escolhe **M3U** e cola o endereço abaixo. Para receber alterações, usa **Refresh**.

```text
https://raw.githubusercontent.com/coxini/HugoTV/main/HugoTV.m3u
```

No VLC do iPhone, abre **Explorar → Abrir transmissão em rede**. Se o leitor não mostrar todos os canais, copia da lista a ligação que aparece imediatamente abaixo do nome do canal pretendido.

## Organizar

A lista principal começa pelos generalistas e pelas notícias. A seleção internacional original está em [Completa.m3u](Completa.m3u). Para mudar um canal de grupo, edita o valor de `group-title` em `HugoTV.m3u`. Mantém juntas as duas linhas de cada entrada. A lista é pública. Nunca incluas credenciais ou ligações privadas.

## Verificar

Às 06h17 UTC, o GitHub Actions testa o cabeçalho HLS de cada ligação. Abre a execução mais recente para consultar o resumo por canal. Uma falha pode dever-se à região do servidor ou a uma interrupção temporária. Os resultados não garantem reprodução no teu dispositivo e não apagam canais.

Para validar o formato sem aceder à rede, usa `python3 verificar.py --local`. Para testar as ligações, usa `python3 verificar.py`.

## Fontes

Seleção de ligações e referências de logótipos dos diretórios públicos [M3UPT](https://github.com/LITUATUI/M3UPT), [IPTV-org](https://github.com/iptv-org/iptv) e [Samsung TV Plus Alemanha](https://github.com/amazeyourself/m3u/blob/main/samsungtvplus/de.m3u). As emissões são alojadas por terceiros. A disponibilidade varia conforme a região e os direitos de cada programa.
