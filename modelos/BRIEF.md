# Brief das cenas: {{TITULO}} ({{ARTISTA}})

(2 a 4 frases: o mundo, o herói, a regra da luz e a ideia do laço. Tem que parecer UM plano-sequência.)

Você escreve `motor/src/cNN.js` das SUAS cenas e as `pNN.js` de que é dono. Leia inteiros antes: `referencias/olho.md` da skill (o que é reprovado na hora), `src/nucleo.js` (cena, chao, letras, linha, materiais, curvas, faiscas, velocidade, tremor), `src/kit.js` (mira, visor, palavra, injeta, mergulha, tomba, cacos, po, folga), `src/palco.js` (só o começo e a função `pancada`), `src/tempo.js`, e `src/c01.js`, a RÉGUA DE NÍVEL: renderize dois instantes dela e olhe antes de começar. Módulos prontos, se servirem: `m_sombra.js` (quase sempre), `m_materias.js`, `m_estrada.js`, `m_ceu.js`, `m_heroi.js`.
Veja também `../storyboard/storyboard.jpg`: a animação tem que parecer esse quadro, ou melhor, no auge.

## Régua (quem aprova é motion designer sênior, perfeccionista)
- A LETRA é a estrela: palavra-chave com 7,6 a 8,8 unidades visíveis de largura, contraste forte, legível no celular. Apoio com `linha()` no visor, tam .62 a .95.
- Palavra aparece quando é cantada (até 2 quadros de diferença) e a palavra-chave fica inteira e legível pelo menos 0,6 s. O texto é SÓ o da tabela.
- NADA cruza, encosta ou cobre letra legível. Folga de .3 em todos os quadros: confira com `folga()` (QA=1) e no olho.
- Zona segura do texto: x -4,4 a +4,2 e y -5,4 a +6,8 (fora do topo, do rodapé e dos botões do Reels). Centro óptico perto de y 0, miolo sem buraco.
- A palavra-chave velha termina de sair 2 quadros antes do apoio novo entrar. Senão a tela forma frase errada.
- Leitura de cima pra baixo na ordem cantada.
- Cada cena usa uma ENTRADA de letra diferente das outras suas. Efeito sempre com causa (luz, vento, peso, pancada).
- Nada liso ou "em branco": textura, desgaste, relevo, reflexo. Letra clara nunca estourada: sobra volume na face.
- Tudo que é sólido tem sombra projetada, sombra de contato e canto escuro: luz principal com `comSombra`, `contato()` (`m_sombra.js`). Oclusão já vem do palco. Sem isso lê como "jogo com gráfico baixo".
- Paleta: ... Fora: ...
- Proibido: gente ou silhueta; marca ou logo; selo com borda; faixa de luz varrendo a tela; travessão; texto fora da tabela; palavrão por extenso (use f***).

## Movimento e passagens (regras duras)
1. NADA NASCE DENTRO DO QUADRO por opacidade, `visible` ou escala vindo do zero. Origem válida: (a) vem do horizonte e cresce por 12 quadros ou mais; (b) entra pela borda; (c) sai de trás de algo que já estava lá; (d) levanta do chão, desdobra, gira ou se monta de peças que já estavam em cena; (e) é a transformação do que está saindo. Luz pode acender só em objeto que já se via apagado. Exceção: as linhas finas de `linha()`, que são a voz do sistema.
2. NADA MORRE NO LUGAR, e a saída tem causa e 10 quadros ou mais: sai pela borda, passa pela câmera, vai pro horizonte, cai, ou vira a próxima coisa.
3. PALAVRA PASSA A VEZ: a que sai causa ou vira a que entra.
4. TODA PASSAGEM É UM OBJETO QUE VIRA O OUTRO, no mesmo lugar, tamanho e velocidade nas duas cenas. Corte invisível: a mesma imagem nas duas, `dur:.002` com `t` meio quadro depois do quadro cheio. Quando a forma muda, `funde` com x,y > x2,y2 e za.
5. CÂMERA com percurso em curva e velocidade que muda (`kf`, nada linear), nunca mais de 1,2 s no mesmo enquadramento, e um ponto de vista diferente em cada cena (de cima, rente ao chão, por dentro, girando). Câmera de frente em toda cena = peça reprovada. Nenhum salto entre quadros.
6. CENÁRIO é 3D percorrido, nunca desenho em parede.
7. Fluido a 30 fps, SEM posterize. Entrada rápida que assenta, saída que acelera, objeto com peso (antecipa, passa do ponto, assenta).
8. Pancadas grandes já estão em `tempo.js` (soco, tremor, onda, clarão). Não dobre: faça a reação FÍSICA dos objetos.

## Técnica
- Tudo é função de t. Sem Math.random, Date ou estado entre quadros (os quadros são pedidos fora de ordem e em subquadros).
- Placa de vídeo modesta (4 GB): cena com menos de 500 mil triângulos (o reflexo desenha tudo 2 vezes), texturas até 1024, 1 luz com sombra.
- `fx` no tick: brilho .75 a .8, ab .15. `fx.ancora=[x,y,meiaLargura,meiaAltura,1]` protege uma região da distorção.
- A cena também é desenhada na passagem: tem que estar composta ali.

## Como testar (só assim, na pasta motor/)
`SO=c03,c04 SAIDA=saida-b LIM=55 node servidor.mjs stills 9.0,9.4 0.45 4 && SAIDA=saida-b python folha.py saida-b/_f.jpg 420 9.0 9.4` e abra o JPG.
Entrada e passagem: tira de 1 em 1 quadro, de 6 antes a 8 depois (na raiz da peça): `SO=c03,c04 SAIDA=saida-b python scripts/tira.py motor/saida-b/_t.jpg 0.0333 14 8.24`. Pergunta da tira: tapando o quadro anterior, dá pra adivinhar de onde cada coisa veio?
No máximo 14 quadros por chamada, um render por vez. Cada cena vista em escala 1 no auge pelo menos uma vez.
Não rode vídeo nem ffmpeg. Não mexa em nucleo, kit, palco, tempo, servidor nem em cena dos outros: o que faltar vai em `src/x_suaLetra.js`. Não apague arquivo que não criou. Não crie subagentes.

## Método
Antes do código, escreva no topo de cada cena, por palavra e por passagem: DE ONDE VEM e NO QUE VIRA. Depois codifique.

## Entrega (mensagem curta)
Por cena: o que acontece, a lista "de onde vem / no que vira", os instantes que pedem som (tempo exato, objeto, tipo) e o que ficou aquém, sem esconder.

## Costuras (contratos)
O dono exporta a função que as DUAS cenas chamam; assim a imagem bate sem combinar número por mensagem.
| p | t | Elo (o que vira o quê) | Dono | Contrato (função exportada, válida de/até, velocidade e câmera no corte) |
|---|---|---|---|---|
| p01 | | | | |

## Cenas (s do Reel; palavra@tempo)
| Cena | De/até | O que acontece | Apoio | Palavra-chave |
|---|---|---|---|---|
| c01 | | PRONTA (régua) | | |

Agentes: A = ... (saida-a, x_a.js) | B = ... (saida-b, x_b.js) | C = ... (saida-c, x_c.js) | D = ... (saida-d, x_d.js).
