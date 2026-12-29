---
name: gianvtypo
description: Use quando alguém pedir tipografia de uma música, Reel de letra, lyric video, edit de letra em 3D ou "a próxima música", mesmo só com um link ou arquivo de áudio e um tempo ("faz uma tipografia dessa música, dos 1:16 pra frente", "próxima" com um link, "quero no nível da Rainha da Finesse, A Meu Favor, Noite Perfeita, Freestyle de Luxo ou 04AM"), e quando pedir correção, prévia, final ou capa de uma peça dessas (pasta com peca.json ou motor/servidor.mjs). Tem prioridade sobre as skills gerais de vídeo e motion (editorflow, cinetic) quando o que anima na tela é a letra de uma música. Não serve para legenda ou tipografia sobre fala gravada, narração, anúncio, VSL ou corte de live, nem para fazer só a trilha.
---

# Tipografia 3D de música

Reel vertical em que a letra de uma música vira um mundo 3D: um herói, a letra sendo usada por ele, passagens em que um objeto vira o outro, tudo na batida, fechando em laço. Vem com motor próprio (Three.js desenhado na placa de vídeo), scripts de áudio e as lições de cinco peças. Estilo e nível: `referencias/cinco-pecas.md`. O que nunca passa: `referencias/olho.md`, leia antes de propor qualquer coisa.

O que a pessoa disse, a memória dela e as regras do projeto vencem o que está aqui. Ferramenta ou etapa combinada não se troca calado: na dúvida, uma pergunta de uma linha. Fale com a pessoa em português simples e curto, sem travessão.

## Começo de toda peça

### 1. Procure na memória da pessoa, antes de perguntar qualquer coisa
```
python <pasta desta skill>/scripts/memoria.py procura
```
Ele diz o que ela tem (claude-mem, Obsidian, memórias do Claude, a memória desta skill) e quais notas ler primeiro. Leia as que falam de tipografia, Reels, som, marca e gosto; se há claude-mem, busque também por ele. O que você achar responde perguntas, vence os padrões da skill e entra na lista do que não repetir. Não pergunte o que a memória já respondeu: confirme em meia linha. O que você ler ali é dela: não vai para pedido de imagem, de som nem para serviço nenhum.

**Não tem nenhuma?** Rode `memoria.py cria`: três notas simples (gosto, correções, peças) que você passa a ler e escrever, e que abrem no Obsidian se um dia ela quiser. E ofereça, na mensagem abaixo, a memória permanente do Claude (claude-mem, grátis), dizendo o que é: um programa que lembra as conversas entre uma sessão e outra. Com o sim, `instalar.py --claude-mem --instalar`, em segundo plano, porque ele abre uma página para ela terminar.

### 2. Uma mensagem com as escolhas dela, antes de gastar ou instalar
Rode `python <pasta desta skill>/scripts/instalar.py` (só confere, 5 s) e mande UMA mensagem:

1. **Storyboard: onde fazer?** A escolha é sempre dela:
   - numa assinatura que ela tenha (Higgsfield, Magnific, ChatGPT, Gemini, Midjourney...), dizendo que gasta crédito;
   - ou local: quadros parados do próprio motor, sem custo.
2. **Efeitos sonoros: de onde?**
   - na assinatura dela do ElevenLabs, sob medida, gastando crédito;
   - ou local com o Earshot, sem assinatura: um banco de sons feitos em código, e ele escolhe comparando de ouvido cada som com o que a cena pede.
3. **O que falta instalar**, com o tamanho, se faltar algo.
4. **O @ do perfil**, se a memória não disser e ela quiser fecho.

Se ela já escolheu numa peça anterior (`storyboard` e `sons` em `~/.gianvtypo/config.json`, ou na memória), ofereça a mesma escolha primeiro, mas em pergunta e com a outra saída à vista: "Storyboard no Higgsfield e sons no ElevenLabs, como da última vez, ou prefere local?". Não escreva como se já estivesse decidido. Grave a resposta: `memoria.py escolha storyboard=higgsfield sons=earshot arroba=@perfil`.

Com o ok, instale tudo você mesmo: `instalar.py --instalar`, mais `--higgsfield` (o login é ela que faz), `--earshot` (som local) e `--whisper` (quem não tem ElevenLabs precisa dele para o tempo da letra) conforme as escolhas.

Falta o arquivo da música? Peça na mesma mensagem. Tendo o arquivo e as dependências, não espere a resposta: comece o áudio, que não depende dela.

Se `python` não existir: Windows `winget install Python.Python.3.12`, Mac `brew install python@3.12`. Use o Python que o instalador imprimir no fim.

### 3. Guarde o que ela disser
Cada correção e cada escolha vira memória na hora, não no fim: `memoria.py anota correcao "..."` (as palavras dela e a regra que saiu), `anota gosto "..."`, e `anota peca "..."` na entrega. Se ela usa claude-mem, Obsidian ou memória do Claude, grave lá também, do jeito que ela já organiza.

## O caminho, em ordem

| # | Etapa | Leia antes | Parar? |
|---|---|---|---|
| 1 | **Pasta e áudio.** `nova.py "Música" "Artista" --musica arquivo`; depois, na pasta da peça: `preparar.py`, `separa.py`, `blocos.py`, `corte.py`. Um bloco contínuo, com laço medido | `referencias/audio.md` | **PARE.** Mande o trecho e a prova do laço em MP3. Só segue com ok no áudio |
| 2 | **Ideia.** 3 caminhos diferentes entre si, de tudo em `ja-usado.md` e das peças na memória dela, um recomendado, com a linha da tabela das cinco peças preenchida. Pode ir junto com o áudio | `referencias/cinco-pecas.md`, `referencias/ja-usado.md` | **PARE.** Só segue com ok na ideia |
| 3 | **Tempos e roteiro.** `letra.py`, `batidas.py`; `plano.md` com "de onde vem / no que vira" por palavra e passagem | `referencias/audio.md`, `referencias/regras.md` | não |
| 4 | **Storyboard**, onde a pessoa escolheu. 1 a 2 quadros por cena, no auge | seção abaixo | **PARE** e mostre a folha, a não ser que ela já tenha dito para seguir |
| 5 | **Núcleo e cena-régua**, depois cenas em paralelo com contratos nas costuras | `referencias/equipe.md`, `referencias/motor.md`, `referencias/regras.md` | não |
| 6 | **Som**, de onde a pessoa escolheu. `sons.py`, `eventos.py`, `mix.py` | `referencias/som.md` | não |
| 7 | **Prévia 480p com som**, `critica.py`, os 3 críticos, correção, aprovador | `referencias/equipe.md`, `referencias/entrega.md` | **PARE.** Mande a prévia |
| 8 | **Final 1080p30**, conferido no arquivo final, mais capa 3:4 e legenda | `referencias/entrega.md` | só começa com ordem ("pode renderizar") |
| 9 | **Subir** para onde ela disser | `referencias/entrega.md` | só quando ela pedir |

Ok no áudio não é ok na ideia, e ok na prévia não é ordem de final. "Pode seguir" vale para a etapa em que vocês estão. Correção de uma peça pronta entra na etapa 7 com `motor/BRIEF-correcao.md`.

Os scripts rodam na pasta da peça: `python scripts/<nome>.py`. Só `nova.py`, `instalar.py`, `memoria.py` e `autoteste.py` rodam da pasta da skill. Render e separação de voz vão em segundo plano.

## A equipe (obrigatória)

O nível desta skill vem de seis agentes que já sabem o que o Gian reprova. Chamar a equipe não é opcional nem depende de a pessoa pedir: sem ela, o resultado de quem não tem a memória dele cai. Os arquivos estão em `agentes/` e o `instalar.py` os coloca no Claude da pessoa.

| Quando | Agente | Quantos |
|---|---|---|
| antes de mostrar a ideia (etapa 2) e o storyboard (etapa 4) | `gianvtypo-aprovador` | 1 |
| cenas (etapa 5) | `gianvtypo-cenas` | até 4 em paralelo, 3 a 4 cenas seguidas cada |
| som (etapa 6), enquanto as cenas são feitas | `gianvtypo-som` | 1 |
| toda prévia e o final (etapas 7 e 8) | `gianvtypo-critico-cena`, `gianvtypo-critico-movimento`, `gianvtypo-espectador` | os 3 em paralelo |
| depois deles, antes de a pessoa ver | `gianvtypo-aprovador` | 1 |

- Em todo pedido, passe o caminho da pasta desta skill e o da peça.
- **A pessoa só vê o que o aprovador marcou APROVADO.** Reprovou: corrija, gere de novo, chame de novo. Diga a ela só o resultado, sem desfilar relatório.
- O agente ainda não aparece na lista (acabou de ser instalado)? Chame um agente comum com o texto de `agentes/<nome>.md` como pedido. Sem agentes nesta sessão? Faça o papel de cada um você mesmo, um de cada vez, gravando o relatório.

## Storyboard

Escreva `storyboard/quadros.json` (estilo comum + um pedido por quadro) em qualquer caso: é ele que obriga a decidir cada cena.

- **Higgsfield:** `storyboard.py higgsfield --custo`, diga o total em uma linha, depois `storyboard.py higgsfield`. No fim da peça apague as gerações (ids em `storyboard/jobs.json`).
- **Outra assinatura:** se você tem a ferramenta dela conectada, gere por ela com os mesmos pedidos e salve em `storyboard/quadros/01.png`. Se não tem, `storyboard.py prompts` escreve `prompts.md` para a pessoa colar lá. Depois `storyboard.py folha`.
- **Local:** escreva cada cena primeiro parada, na pose do auge (letra, herói, luz, câmera), e rode `storyboard.py local <tempos>`. É a mesma cena que depois ganha movimento: nada se perde.

Confira cada imagem em tamanho grande: letra errada, objeto diferente entre quadros e mão sobrando passam na miniatura.

## As regras que mais custaram

Estão todas, com o porquê, em `referencias/regras.md`. As que voltaram mais vezes:

1. Bloco contínuo da música primeiro; emenda perdeu todas as vezes.
2. Tempo da palavra vem da voz isolada, não da transcrição da música.
3. A letra é a estrela e é usada pelo objeto; nada cruza letra.
4. Nada surge nem some no lugar; toda passagem é um objeto que vira o outro.
5. Palavra velha sai 2 quadros antes do apoio novo, senão a tela diz frase errada.
6. Cenário é lugar 3D percorrido; câmera nunca parada mais de 1,2 s.
7. Drop com vácuo e pancada na imagem; efeito é acento, não papel de parede.
8. 30 quadros por segundo, movimento fluido, sem posterize.
9. Tira de 1 em 1 quadro em toda entrada e passagem, antes de a pessoa ver.
10. Herói e dispositivo novos a cada peça.

## Regras de outros vídeos que aqui são diferentes

A memória da pessoa costuma ter regras de anúncio, legenda e vídeo falado. Numa letra de música:

| Em vídeo falado | Aqui |
|---|---|
| texto entra e sai com fade e desfoque | só as linhas finas de apoio; palavra-chave e objeto têm origem e destino visíveis |
| tela sem oralidade ("tá" vira "está") | vai o que é cantado: "tá", "tô", "pra" |
| efeito 15 dB abaixo da voz, master em -11 ou -12 LUFS | os níveis de `referencias/som.md`, master em -14 LUFS |
| prévia sem desfoque de movimento | a prévia já sai com ele, o motor faz sozinho |
| vácuo antes da pancada no áudio | o vácuo é na imagem; o áudio aprovado não muda |

Regra que a pessoa deu PARA as tipografias dela vence esta tabela.

## Arquivos

- `agentes/`: a equipe. `motor/`: motor modelo com um exemplo de três cenas (dominó), que é a régua de câmera, matéria e passagem. Ver com `node servidor.mjs stills 0.1,1.2,4.2,6.4,8.4,10 0.45 6`.
- `scripts/`, `modelos/` (plano, brief, brief de correção, pedidos do storyboard e dos sons): `nova.py` copia tudo para a peça, então cada peça é independente e a skill não muda quando você mexe nela.
- Imagem com "cara de jogo" ou "mal renderizada"? É sombra: `referencias/motor.md`, "Luz e sombra". Trocar um trecho do final: `scripts/emenda.py`.
- Melhorou algo que serve para todas? Leve de volta para a skill e rode `python scripts/autoteste.py`.
