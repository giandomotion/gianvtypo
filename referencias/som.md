# Som

A música aprovada fica intacta. O som da peça é ela mais efeitos por baixo, cada um com um gesto na imagem.

1. **De onde vêm os efeitos.** A pessoa escolhe no começo da peça (ver SKILL.md). Os pedidos são os mesmos nos dois caminhos, em `sons/pedidos.json`: descrevem o OBJETO e o gesto, em inglês: "heavy steel letters shaken by wind, short metallic rattle, close, single". Nunca "sound for the logo". Uns 15 a 30 por peça, saem dois de cada.
   - **ElevenLabs dela:** `python scripts/sons.py elevenlabs`. Diga antes quantos sons são. É o melhor para som de coisa específica (tecido rasgando, pneu, vidro).
   - **Earshot, sem assinatura:** `python scripts/sons.py earshot`. Tem mais de 150 sons feitos em código (impactos, sopros, subidas, reversos, metal, brilho, pancadas) e escolhe em dois passos: a família do gesto (pancada, sopro, subida, metal, brilho, tecido, queda), depois o som mais parecido dentro dela. A nota z sozinha engana: sem a família ele já deu sopro de veludo para bloco de concreto, com nota alta. Errou a família? Escreva-a como terceiro item do pedido. O banco é de GESTOS: som de coisa específica (pneu, motor, vidro quebrando, voz) ele não tem, e sai em CONFERIR. Para esses, nesta ordem: descreva pelo gesto em vez do objeto ("fast soft cloth swish" em vez de "satin"); componha com dois sons do banco no mesmo instante em `eventos.py` (pancada de concreto = impacto grave + estalo curto); ou crie o som em código com a skill `earshot` (`earshot forge`), que tenta, ouve e melhora.
   - Se ela já tem um banco de sons, aponte a pasta em `~/.gianvtypo/config.json`, lista `bancos`: entra junto com qualquer um dos dois.
   - Dos dois jeitos, confira de ouvido: `python scripts/sons.py ouvir` diz se cada arquivo parece com o pedido. Não diga que um som ficou bom sem isso.
2. **`scripts/eventos.py`**: um bloco por cena, com os instantes que os agentes devolveram. Âncora P (o pico cai no tempo), I (começa), F (termina: o reverso que chega na pancada), C_ (o corpo cai no tempo: sopro e travessia, em que o pico engana). Extras: `dura`, `lado=(-1,1)` para o som cruzar o quadro com o objeto, `entra`.
3. **Níveis:** detalhe -20 a -28 dB, gesto -15 a -20, pancada grande -7 a -12. Passa-altas de 200 Hz ou mais em tudo que não é pancada.
4. **`mix.py`** entrega -14 LUFS, pico até -1,4. **`testa_som.py`** no MP4, não no WAV: o AAC muda o fim, e foi assim que um defeito de som passou para a prévia. Com o Earshot instalado, `earshot sheet previa.mp4 -o folha.png` mostra se cada som caiu em cima do gesto.

## O que já deu errado
- **Sub somado em cima do 808 da música** anulou até 9 dB do grave por fase. Nunca somar: `REALCE` levanta o grave da própria música.
- **Vácuo no áudio no meio do groove** soou como defeito ("ainda tá bugado o som no 31s"). O vácuo é na imagem; no som, só num drop de verdade, e mesmo assim com cuidado.
- **Golpe grave fora do bumbo** soa como erro. Palavra forte fora da batida: a imagem estoura, o som fica com a música.
- **Recolar voz e base separadas** deixou a mix "estranha". Voz separada é só para medir.
- Reclamação de som: medir primeiro no segundo exato contra a última versão boa, antes de mexer.

Efeitos variados por cena: trocar o tempo todo cansa menos do que repetir o mesmo sopro em toda passagem.
