# Prévia, final e entrega

## Prévia
480p, 30 quadros, com som, já revisada (críticos + uma rodada). Se a dúvida é acabamento (sombra, matéria), mande em 720p: `ESCALA=0.6667`. Junto, uma linha do que mudou e no máximo um ponto em que você quer a opinião da pessoa. Nada de "está aberto para você revisar": o que chega é para assistir. Se ela estiver no celular, mande o MP4 leve no chat.

Retorno dela vira `motor/BRIEF-correcao.md`: as palavras dela, a causa MEDIDA (no quadro ou na onda), o que fica e o que muda. "Tudo que foi aprovado fica." Guarde o estado aprovado em `motor/antes/` antes de mexer. Mudou o áudio? Pede novo ok no áudio.

## Final, só com ordem ("pode renderizar")
```
python scripts/render.py final        # em segundo plano; abre a janela de progresso
python scripts/critica.py out/<slug>-final.mp4
```
1080x1920, 30 quadros, 24 subquadros, -14 LUFS. Olhe as folhas do ARQUIVO FINAL inteiras: defeito que só existe em 1080p já aconteceu (quadro preto). Confira quadros, duração e som no próprio MP4.

**Palavra em dúvida na letra** (a transcrição da música e a da voz discordam) se pergunta ANTES do final, não durante. Mudou uma palavra depois? `python scripts/emenda.py out/novo.mp4 ini-fim` refaz só aqueles quadros e emenda sem recodificar duas vezes. A nitidez impressa nas bordas tem que ficar perto de 1.

## Junto com o final, sem esperar pedido
- **Capa** `python scripts/capa.py <tempo> [recuo]`: quadro forte com a palavra que dá nome à música, artista em letra fina. Tudo dentro do recorte 3:4 (y 240 a 1680): confira em `prep/capa-guia.jpg`.
- **Legenda** `out/legenda-<slug>.txt`: "🎵 Música · Artista" e até 5 hashtags. Foi o formato das três últimas; se a pessoa tem outro na memória ou pedir, vale o dela.

## Fecho com o @
Se a pessoa tem perfil (`arroba` em `peca.json`), reserve um trecho instrumental para o @ entrar nas batidas, feito da matéria da peça (placa da estrada, carimbo do salto, letras acesas), com a chamada dela embaixo. Não precisa ser no fim: na 04AM foi no meio, numa placa. No código da cena, use a constante `ARROBA`.

## Subir e publicar
Só quando a pessoa pedir, e para onde ela disser. Padrão: os três arquivos soltos (vídeo, capa, legenda). Publicar no perfil é sempre ela.

## Limpeza
Depois do ok no final: apagar as gerações do storyboard na conta usada (ids em `storyboard/jobs.json`), prévias velhas, `motor/saida*` e `prep/st`. Encerrar processos de render. Atualizar `plano.md` e gravar a peça e as correções na memória da pessoa (`memoria.py anota peca` e `anota correcao`, e na memória que ela já usa).
