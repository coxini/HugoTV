# HugoTV

[Lista M3U](https://raw.githubusercontent.com/coxini/HugoTV/main/HugoTV.m3u) · [Estado das ligações](https://github.com/coxini/HugoTV/actions/workflows/verificar.yml)

## Ver televisão

No GigaPlay, com o carro estacionado, abre **TV → My TV**. Lê o código QR com o telemóvel, escolhe **M3U** e cola o endereço abaixo. Para receber alterações, usa **Refresh**.

```text
https://raw.githubusercontent.com/coxini/HugoTV/main/HugoTV.m3u
```

No VLC do iPhone, abre **Explorar → Abrir transmissão em rede**. Se o leitor não mostrar todos os canais, copia da lista a ligação que aparece imediatamente abaixo do nome do canal pretendido.

## Fontes e organização

O Canal 11 Internacional abre a lista. Seguem-se os canais [em português](https://iptv-org.github.io/iptv/languages/por.m3u) e o [desporto internacional](https://iptv-org.github.io/iptv/categories/sports.m3u) do IPTV-org. O segundo grupo inclui outras línguas. A primeira ocorrência de cada URL prevalece.

Para renovar a seleção, descarrega as duas listas e executa `python3 verificar.py --gerar por.m3u sports.m3u`. Revê as alterações antes de publicar. A filtragem automática exclui endereços não HTTP(S) e padrões comuns de autenticação. Nunca publiques dados de acesso.

## Verificação

O teste diário verifica cabeçalhos HLS. Não atualiza a seleção. Restrições regionais ou temporárias podem alterar os resultados. Para validar apenas o formato, usa `python3 verificar.py --local`.
