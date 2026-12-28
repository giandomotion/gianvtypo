# Áudio: escolher, cortar, medir

O áudio vem primeiro porque tudo sincroniza nele. Nenhuma imagem antes do ok no áudio ("sempre me mostra como vai ficar o áudio antes da tipografia").

## 1. Conseguir o arquivo
1. O melhor caminho é a pessoa mandar o arquivo.
2. Só link: em 28/12/2026 o YouTube barrou o `yt-dlp` ("Sign in to confirm you're not a bot"). Não usar cookies, não trocar de cliente até passar, não resolver nem contornar verificação. Diga em uma linha e peça o arquivo.
3. Se a pessoa autorizar explicitamente o navegador dela ("vai pelo meu navegador"): abrir a música no Chrome dela, tocar do começo ao fim e gravar o som do próprio player na página (elemento de vídeo ligado a um AudioContext de 48 kHz, amostras em float), pôr um botão de salvar na página e a PESSOA clica. Conferir a duração contra a do player. Gravação em float passa de 0 dB: o `preparar.py` já abaixa antes de gravar.
4. Aviso honesto em uma linha quando couber: música comercial pode ser silenciada ou limitada pela plataforma; quem decide publicar é a pessoa.

## 2. Um bloco contínuo, PRIMEIRO
Escolher um pedaço único e contínuo da música (40 a 62 s) antes de pensar em roteiro.
**Por quê:** na Rainha da Finesse, cinco versões de emenda e um "avanço de DJ" perderam para o trecho sem emenda. Quem conhece a música ouve o pulo na hora ("pra mim, que escuto a música, ainda pula"), mesmo com a emenda tecnicamente limpa.

```
python scripts/preparar.py            # limpa e mostra o mapa de energia
python scripts/separa.py              # voz isolada (placa de vídeo), só pra medir
python scripts/blocos.py 76 40 62     # "dos 1:16 pra frente"
python scripts/corte.py 77.155 25 98.007
```
- "Dos 1:16 pra frente" quer dizer a partir da entrada de parte mais perto dali. O `blocos.py` mostra o tempo 1 do compasso e onde a energia salta.
- Começar no drop ou até 12 s antes dele. Drop tarde perde gente (22 s foi "demorado").
- A lista vem por voz calada na borda. A escolha final é pelo sentido: terminar numa frase que fecha.
- BPM errado em 0,08 já dá 45 ms de tropeço em 70 s. Use o que o `blocos.py` mediu pela repetição, não o de site.
- Palavrão no trecho: avisar e mascarar na tela (f***), sem trocar o áudio.

## 3. O laço
A base não para: o final da música segue morrendo por baixo do começo (0,30 s). Respiro de silêncio na virada a pessoa ouve como "faltou o loop". O `corte.py` diz "LACO OK" quando a batida atravessa a virada com menos de 8 ms de desvio e sem degrau.

## 4. Mandar para aprovar
Dois MP3: `saida/<slug>-trecho.mp3` e `saida/<slug>-prova-do-laco.mp3` (8 s antes + 8 s depois da virada). Dizer onde começa, onde termina, a duração e o porquê. Parar e esperar.

## 5. Tempo da letra: na voz isolada
```
python scripts/letra.py
python scripts/batidas.py
```
**Por quê:** a transcrição da música inteira grudou um improviso no "eu" e adiantou o "se" em 2 s ("'se eu' entra antes de ele falar"). O `letra.py` transcreve as duas versões e aponta: diferença acima de 0,12 s, palavra com mais de 0,75 s e palavra que só existe numa delas. Cada uma dessas se confere no ataque da voz, e o tempo certo vai para o plano.
- Grafia: comparar com um site de letras E com a voz. O site também erra ("demônio" era "demônia": quem canta manda).
- Na tela vai o que é cantado, inclusive "tá", "pra", "nós vai". Letra de música não se corrige.
- Não colar a letra inteira em lugar nenhum: o plano leva só as palavras do trecho com tempo.
