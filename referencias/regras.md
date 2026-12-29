# Regras de imagem e movimento, com o porquê

Vieram de correções reais, nas palavras de quem aprova (Gian, motion designer sênior). O `modelos/BRIEF.md` já leva a versão curta para quem faz as cenas. Aqui está o motivo, para decidir os casos que a regra não prevê.

## A letra
**A letra é a estrela.** Objeto no centro com letra pequena no topo foi reprovado ("fraco demais, o que é essa bola no meio?"). O objeto serve a letra: revela, empurra, corta, pisa. Palavra-chave com 75 a 80% da largura.

**A letra é usada.** Ela é digitada, lida por um ponteiro, vira ouro, leva uma pisada, é placa na beira. Letra que só aparece por cima do cenário é legenda.

**Nada cruza, encosta ou cobre letra legível.** Nem fumaça, nem estilhaço, nem a linha de apoio. Folga de .3 unidade (30 px). A exceção é passar por dentro do vão de uma letra sem tocar.

**Frase errada na tela.** A tela já disse "eu vou MENTIRA", porque o apoio da frase nova entrou com a palavra-chave velha ainda ali. A velha termina de sair 2 quadros antes do apoio novo. Confira também a ordem de cima pra baixo ("e TUDO NINGUÉM" em vez de "TUDO e NINGUÉM").

**Tempo.** Palavra entra quando é cantada, com até 2 quadros de diferença. Palavra-chave inteira e legível por 0,6 s no mínimo; se a frase é curta demais, segure a palavra durante a pausa.

**Zona segura do Reels.** O Instagram cobre o topo (uns 220 px), o rodapé (uns 420 px) e a coluna de botões à direita. Texto entre x -4,4 e +4,2, y -5,4 e +6,8, mesmo com câmera em movimento.

**Palavrão** sai mascarado na tela (f***, p***), inteiro no áudio.

## De onde vem, no que vira
**Nada surge do nada.** "Tem coisa que tá aparecendo do nada." Fade, `visible` ou escala saindo do zero no meio do quadro lê como erro. Origem válida: horizonte crescendo por 12 quadros ou mais, borda, atrás de algo, levantar ou desdobrar do chão, transformação do que sai. Vale igual para sair: nada morre no lugar.

**Saída vale tanto quanto entrada.** "Sai de uma forma muito ruim." A palavra vai embora por uma ação do mundo dela: a rede fecha e abraça as letras, a porta fecha e espreme a luz que escreve. Nunca apagar, encolher ou escorrer sem causa. A cobertura leva 10 quadros ou mais; em 4 lê como corte.

**Toda passagem é um objeto que vira o outro.** "Precisa mesclar mais umas nas outras." Gota vira ouro; o O de elos vira pneu; o relógio vira lua; o zero vira o O de POSTO; o O de ESPAÇO vira planeta; a pisada troca o mundo. Trocar o mundo num quadro com o herói parado parece corte disfarçado, e foi reprovado.

**Escrever antes de codificar.** Por palavra e por passagem, uma linha: de onde vem, no que vira. Foi o que transformou uma versão com 25 "surge do nada" na versão "ficou ótimo".

## Câmera e mundo
**Percurso contínuo.** Câmera nunca fica mais de 1,2 s no mesmo enquadramento. Curva com `kf`, nada linear, nenhum degrau. Parar só quando a parada é a ideia (o vácuo antes do drop).

**Cenário é 3D percorrido.** "Aparece uma parede com a pista desenhada, a animação disso tá muito ruim." O herói percorre o lugar de verdade: sobe, inclina, some atrás.

**Salto de escala e de mundo.** Lugar ou situação nova a cada 2 a 4 s; do macro ao enorme. Um plano só e uma escala só perdem gente. Dois mundos com paletas opostas dão respiro e contraste.

**Matéria.** Objeto liso é inacabado ("estão em branco, não tem nada"). Relevo, costura, desgaste, reflexo. Filmagem de banco como cenário é amador; mundo próprio em código.

**Sombra em tudo que é sólido.** "Parece jogo com gráfico baixo, queria mais realista." "Mal renderizado eu falo justamente sobre sombra, ambient occlusion." Letra, porta, móvel, objeto pequeno: cada um projeta sombra, tem contato com o que apoia e escurece nos cantos. Vale para a peça inteira: consertar só a abertura faz o resto parecer pior. Como fazer: `motor.md`, "Luz e sombra".

**Efeito é acento.** Brilho, separação de cor e tremor o tempo todo dão cara de modelo pronto. Efeito com causa, na batida, e some.

**Nada varrendo a tela** (faixa de luz), nada de selo com borda, nada de gente ou silhueta, nada de marca.

## Batida
**Pancada.** "Em batida mais forte, tem que ter muito mais impacto." No drop: 0,26 s de vácuo na IMAGEM, soco, tremor, 1 a 2 quadros em negativo, onda, estilhaços na direção da câmera. O drop bate o dobro das outras. Entre os drops, energia mais baixa de propósito, para sobrar contraste.

**30 quadros por segundo, sem posterize.** "Como é pra rede social é 30 fps." Poses fixas foram testadas e reprovadas: o movimento fica fluido.

## Receita de velocidade (qualquer coisa correndo)
"Queria a sensação que está correndo mais rápido." O que resolveu:
1. Chão, faixas e beira ao DOBRO do que parecia certo (62 virou 126 unidades/s; arrancada 170 a 220).
2. Obturador aberto (`ABERTO` .92): o que passa vira rastro, a letra que anda com a câmera fica nítida.
3. Espaçar o que se repete (14 a 24 unidades), senão parece parado.
4. `velocidade()` e riscos de vento só nas laterais, fora da área da letra.
5. `tremor()` leve, zerado 0,3 s antes de cada passagem.
6. Nos trechos sem palavra: câmera baixa, colada, herói grande e reagindo.
7. Tudo isso com os dois lados da costura na MESMA velocidade.

## Conferir antes de mostrar
1. Tira de 1 em 1 quadro de toda entrada e passagem (`tira.py`). Tapando o quadro anterior, dá pra saber de onde cada coisa veio? E de toda SAÍDA também, com a linha de apoio no quadro: objeto que passa por trás do apoio derruba a leitura.
2. `critica.py` na prévia: zero salto fora de pancada, zero quadro parado, zero quadro preto.
3. Uma leitura "a frio" das folhas: que história a pessoa que não conhece a música entende?
4. A equipe: dois críticos, espectador e aprovador (ver `equipe.md`).
5. No FINAL, tudo de novo: um quadro preto só apareceu no 1080p.
