# O motor

`motor/servidor.mjs` junta o código (esbuild), abre o Chrome sem janela na placa de vídeo, desenha com Three.js, acumula subquadros (borrão de movimento de verdade) e codifica direto na placa (WebCodecs). Nada de captura de tela. Numa GTX 1650, com oclusão e luz com sombra em toda cena: cerca de 0,4 s por quadro em 720p (14 subquadros) e 1,0 a 1,2 s em 1080p (30 subquadros); 53 s de vídeo final levaram 30 min. Cena simples é bem mais rápida.

## Comandos (dentro de `motor/`, salvo indicação)
| Para | Comando |
|---|---|
| ver instantes | `node servidor.mjs stills 0.5,1.8 0.45 6` e `python folha.py saida/_f.jpg 420 0.5 1.8` |
| só algumas cenas | `SO=c03,c04 SAIDA=saida-b LIM=55 node servidor.mjs stills ...` |
| medir folga entre letra e objeto | `QA=1` antes do comando (imprime a menor distância em cada quadro) |
| ver entrada ou passagem | na raiz da peça: `python scripts/tira.py critica/x.jpg 0.0333 14 3.10` |
| prévia com som | `python scripts/render.py previa previa-v1` |
| prévia para julgar sombra e acabamento | `ESCALA=0.6667 python scripts/render.py previa previa-v2 14` (720p) |
| final | `python scripts/render.py final` (só com ordem) |
| refazer só um trecho do final | `python scripts/emenda.py out/novo.mp4 444-478` (em quadros) |

No PowerShell as variáveis vão assim: `$env:SO='c03'; node servidor.mjs ...`. No Bash (Git Bash) funciona como na tabela.

## Unidades e quadro
1 unidade = 100 px do 1080x1920 em z=0. Quadro: x -5,4 a 5,4; y -9,6 a 9,6; chão em y -5,6 (`CHAO`). Tempo sempre em segundos do Reel. A cena é desenhada 14% maior que o quadro, então zoom e tremor nunca mostram borda.

## Arquivos
| Arquivo | O que é | Quem mexe |
|---|---|---|
| `src/batidas.js` | duração, BPM, graves e caixas medidos | gerado por `scripts/batidas.py` |
| `src/mundos.js` | os mundos: luz, reflexo, fundo, chão, cor de acento | coordenador, no começo |
| `src/tempo.js` | pancadas (IMPACTOS), reforço de subquadros (REFORCO), obturador | coordenador |
| `src/cNN.js`, `src/pNN.js` | cenas e passagens; entram sozinhas, em ordem. Número de passagens = número de cenas (a última é a do laço) | cada agente, as suas |
| `src/x_a.js` ... | auxiliares de cada agente e contratos das costuras | cada agente |
| `src/nucleo.js`, `kit.js`, `palco.js` | núcleo, kit e acabamento | ninguém durante as cenas |
| `src/m_estrada.js`, `m_ceu.js`, `m_heroi.js` | módulos opcionais: pista e farol; estrelas e lua; objeto em GLB e o andar na batida | importar se servir |
| `src/m_sombra.js`, `m_materias.js` | módulos opcionais: sombra, contato e reflexo real; reboco, barro, terra, madeira, assoalho com foto, ferro | importar se servir (sombra: quase sempre) |

`python scripts/cenas.py 3.30 8.44 ...` troca o exemplo pelo esqueleto das cenas da peça. O exemplo fica em `motor/exemplo/`.

## Uma cena
```js
import {THREE,cena,linha,tinta,seg,E,kf,soco} from './nucleo.js';import {mira,visor,palavra,folga} from './kit.js';
export function cria(){const{s,cam,chao}=cena('noite');const V=visor(s,cam);
  const g=palavra('TUDO',{larg:8.4,alt:4.6,prof:.9,mat:tinta()});g.position.y=-5.6;s.add(g);      // em pé no chão
  const L=new THREE.PointLight(0xffd2a0,40,60,1.15);L.position.set(0,-2,6);s.add(L);                    // a noite é escura de propósito: a letra só existe com uma luz de verdade em cena
  const ap=linha('eu quero',[1.2,1.45],{tam:.85,cor:0xf3eee4});ap.position.set(0,4.2,0);V.add(ap); // apoio preso ao quadro, no tempo da voz
  return{s,cam,tick(t,fx){chao.tick(t);chao.u.anda.value=40*t;mira(cam,{h:6.4,z:kf(t,[[0,39],[2,36]]),sy:3.7});V.ajusta();ap.tick(t,2.6);
    folga('c03',t,cam,[g],[]);fx.brilho=.8;fx.ab=.15}}}
```
**Escolha a câmera antes de tudo.** `mira` serve para um plano de frente curto. Para câmera de verdade use `olha(cam,{p,a,up,rol,fov})` com o percurso em `kf3(t,[[tempo,[x,y,z]],...])`: ela corre rente ao chão, sobe, olha de cima (`up:[0,0,-1]`), dá a volta. `src/x_domino.js` é o exemplo completo: um percurso só, do começo ao fim, dividido em três cenas. Mude o `fov` no caminho (60 perto e rápido, 28 de cima).

Peças do kit que resolvem quase tudo: `letras` (palavra em letras soltas), `palavra` (medida exata, sem esticar acento), `linha` (apoio cantado palavra a palavra), `mira` (câmera alta sem deitar as letras), `mergulha` (entrar num objeto e sair no mesmo objeto da outra cena), `tomba` (levantar e deitar letra pela base), malha instanciada com ângulo por peça (`mundo()` em `x_domino.js`: 2.500 peças caindo a 20 ms por quadro), `injeta` (material com shader próprio), `cacos`, `po`, `faiscas`, `estilhacos`, `lajes` (chão que racha), `espelho.v` (trocar o que aparece só no reflexo), `mola`, `kf`, `seg`, `deriva`, `soco` (pulso do grave).

## Luz e sombra (o que separa "real" de "jogo com gráfico baixo")
"Mal renderizado" foi a reprovação mais repetida de uma peça, e a causa era falta de sombra, não de resolução. Em toda cena com objeto sólido:
1. **Uma luz principal que projeta sombra**: `comSombra(new THREE.SpotLight(...))` de `m_sombra.js`, com `castShadow` e `receiveShadow` nos objetos. Luz só ambiente deixa tudo colado no fundo.
2. **Contato**: `contato(larg, fundura)` embaixo do que está apoiado. Sem ele a letra flutua.
3. **Oclusão de ambiente**: o palco já faz em toda cena. Ajuste por cena com `s.userData.ao={r:1.1,f:1.6}` (raio no mundo, força). `f:0` desliga: use em trecho visto através de vidro ou de grade fina, onde ela desenha fantasma. Luz forte não escurece.
4. **Espelho e metal** refletem o lugar: `reflexoReal(s,{pos,fora:[objeto]})` uma vez, no primeiro tick. Reflexo genérico denuncia.
5. **Matéria de foto** onde a lente chega perto: `python scripts/tabuas.py foto.jpg` e `assoalho()` de `m_materias.js`. A foto é da pessoa (dela, CC0 ou licenciada): a skill não traz nenhuma.
6. Objeto claro sobre fundo claro: abaixe a luz do fundo antes de subir a da letra.
Confira com um quadro em escala 1, não na miniatura.

## Chão
`chao.u`: `anda` (o mundo corre), `junta` (juntas de placa: sem elas o chão liso parece parado), `luz` (mancha de luz), `onda` (anel na água, x,z,raio,força), `rac` (rachadura 0 a 1). O reflexo é a cena desenhada de novo: conte os triângulos em dobro.

## Pancadas
`IMPACTOS` em `tempo.js`: n 3 = drop (no máximo 3 por peça), 2 = grave forte, 1 = grave. Traz sozinho: puxada antes (0,26 s no drop), soco de zoom, tremor, giro, onda, aberração, clarão, fatias e, no n 3, 2 quadros em negativo. `seminv:1` tira o negativo (use no quadro 0). `pre:.001` tira o escuro que vem antes da pancada: use no drop da abertura, posto 1 quadro depois do 0, para o quadro 0 (a capa) ficar aceso e limpo. A cena só faz a reação física. A onda dura 5 quadros: mais que isso a letra "derrete".

## Obturador e subquadros
- `ABERTO` .5 é o normal (180 graus); .92 para peça de velocidade.
- Rastro com cópias visíveis ("pente") = pôr o trecho em `REFORCO` com 2 (câmera rápida) ou 4 (chicote). A prévia usa 6 por quadro e o final 24, então o pente leve da prévia some no final; o forte não.

## Costuras
- Mesma imagem nas duas cenas: `{t: quadro + 1/60, dur: .002, tipo:'funde'}`. O jeito seguro é as duas chamarem a MESMA função (câmera, objeto, chão), como `mundo()` e `camera()` em `x_domino.js`.
- Objetos parecidos, forma muda: `tipo:'funde'` com x,y (centro na que sai), x2,y2 (na que entra), za (tamanho na que entra dividido pelo da que sai), dur .40 a .60.
- `iris`, `mergulho`, `chicote`, `fenda` existem. Chicote e íris mostram dois heróis ao mesmo tempo se ele estiver nas duas cenas: não use com herói em quadro.

## Defeitos conhecidos e a causa
| Sintoma | Causa e conserto |
|---|---|
| quadro preto isolado, só no final | conta inválida (NaN) num subquadro. O palco já filtra; se aparecer, procure divisão por zero ou `pow` de negativo no shader da cena |
| M, N, V, W, Z com face tapada | contorno da fonte se cruza; `limpa()` já corta. Use `letras`/`palavra`, não o TextGeometry direto |
| cor da pancada pinta a abertura | ECO de cor no quadro 0: tire |
| corte "invisível" pula | diferença de objeto na borda (algo ainda em quadro só de um lado). A lista de saltos do `critica.py` acusa o tempo |
| faixas da estrada parecem paradas | espaçamento igual ao que anda por quadro: aumente o passo (24 a 126 unidades/s) |
| laço pula no chão | velocidade x duração não é múltiplo do passo das juntas |
| serrilhado ou relevo em blocos | o palco já desloca a lente em cada subquadro; use 6 ou mais. Relevo próprio: diferença finita com passo filtrado, como em `veste()` de `m_materias.js`, nunca dFdx da altura |
| textura cintila com a câmera andando | relevo ou brilho finos demais para a distância: menos altura, `roughness` mínima perto de .3 |
| primeiros quadros de um vídeo mais moles | codificador começa frio. O `render.py` e o `emenda.py` já gravam 40 quadros antes e descartam; se chamar o `servidor.mjs video` à mão, faça igual (início negativo vale) |
| objeto some depois do reflexo real | visibilidade guardada duas vezes: use `reflexoReal`, que já trata |
| desenho lento, aviso de CPU no log | Chrome sem placa: driver, ou outro programa usando a GPU |
| memória estoura | peças demais criadas ao mesmo tempo: menos triângulos, texturas de 1024 |

Versões testadas: three 0.170.0, esbuild 0.28.1. Depois de mexer no motor, rode `python scripts/autoteste.py` (na pasta da skill).

## Técnicas de peças antigas
Procure na memória da pessoa um índice de técnicas (pastas de peças já feitas neste computador). Achou: abra e copie a técnica, trocando o visual. Terminou uma peça com efeito novo: anote lá onde ele está (`python scripts/memoria.py anota`).
