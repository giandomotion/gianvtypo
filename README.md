# gianvtypo

Skill do Claude Code que transforma um trecho de música em Reel de letra em 3D, do jeito que o [@giannedt](https://www.instagram.com/giannedt) faz: um herói, a letra sendo usada por ele, passagens em que um objeto vira o outro, tudo na batida, fechando em laço.

![exemplo](docs/exemplo.gif)

Exemplo que vem com o motor. [Vídeo com som](docs/exemplo.mp4).

## Instalar

Cole isto no Claude Code:

```
Instala essa skill pra mim: https://github.com/giandomotion/gianvtypo
Clona em ~/.claude/skills/gianvtypo e roda o scripts/instalar.py. Me mostra o que falta antes de instalar.
```

Ou à mão:

```
git clone https://github.com/giandomotion/gianvtypo ~/.claude/skills/gianvtypo
python ~/.claude/skills/gianvtypo/scripts/instalar.py --instalar
```

Abra uma sessão nova depois: os agentes da equipe só aparecem no começo da sessão.

## Atualizar

Já tem a skill? Cole no Claude Code:

```
Atualiza a skill gianvtypo: roda git pull em ~/.claude/skills/gianvtypo e depois scripts/instalar.py --instalar
```

Ou à mão:

```
git -C ~/.claude/skills/gianvtypo pull
python ~/.claude/skills/gianvtypo/scripts/instalar.py --instalar
```

O segundo comando atualiza os agentes da equipe. Peça que você já começou não muda: cada uma tem a própria cópia do motor.

### Novidades

**29/12/2026, imagem mais real**
- Oclusão de ambiente e anti-serrilhado em toda cena, sem configurar nada.
- `m_sombra.js`: luz com sombra macia, sombra de contato e reflexo real do lugar nos espelhos.
- `m_materias.js`: reboco, barro, terra, madeira, ferro e assoalho feito com foto de tábua sua (`scripts/tabuas.py`).
- Abertura do vídeo com nitidez cheia (o codificador começava mole).
- `scripts/emenda.py`: troca só um trecho do final sem renderizar tudo de novo.
- Prévia em 720p com `ESCALA=0.6667`; efeitos com lado, duração e entrada na mix.
- Regras novas para sombra e para a saída das palavras, nos agentes e nas referências.

## Usar

```
/gianvtypo faz uma tipografia dessa música, dos 1:16 pra frente: C:/musicas/minha.mp3
```

Ou só peça: "faz um Reel com a letra dessa música".

Ela procura no que você já tem salvo (claude-mem, Obsidian, memórias do Claude), pergunta duas coisas e trabalha:

| Pergunta | Com assinatura | Sem assinatura |
|---|---|---|
| Storyboard | Higgsfield, Magnific ou a que você tiver | quadros do próprio motor, de graça |
| Efeitos sonoros | ElevenLabs | [Earshot](https://github.com/Leonxlnx/earshot), local, de graça |

Ela para e espera o seu ok no áudio, na ideia, no storyboard e na prévia. O final em 1080p só sai quando você mandar.

## O que vem dentro

- **Motor** em Three.js, desenhado na placa de vídeo, com borrão de movimento de verdade.
- **Scripts** que acham o trecho contínuo da música, medem batida e laço, tiram o tempo de cada palavra pela voz isolada, mixam, renderizam e conferem o arquivo.
- **Equipe de 6 agentes**: cenas, som, crítico de cena, crítico de movimento, espectador e aprovador. Nada chega em você sem passar por eles.
- **O olho do Gian** (`referencias/olho.md`): o que ele reprova e por quê, para o resultado não depender de ter a memória dele.

## Precisa de

Claude Code, Python 3.10 ou mais novo e uma placa de vídeo. O instalador cuida do resto: Node, ffmpeg, Chrome, Three.js, separador de voz e agentes.

Testado em Windows 11 com GTX 1650. Em Mac e Linux o código está preparado, mas ainda não foi testado: se algo falhar, abra uma issue.

## Música e direitos

A skill não baixa música nem contorna bloqueio de site. Use um arquivo seu e lembre que música comercial pode ser silenciada ou limitada pela rede social.

A trilha do exemplo é original, feita com amostras CC0 ([Virtuosity Drums](https://github.com/sfzinstruments/virtuosity_drums), [Black And Blue Basses](https://github.com/sfzinstruments/karoryfer.black-and-blue-basses) e o violoncelo da Karoryfer com bigcat), e os efeitos são do banco do Earshot (MIT). As fontes Inter e Instrument Serif seguem a SIL Open Font License (`motor/pub/OFL.txt`).
