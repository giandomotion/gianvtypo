# O motor

`motor/servidor.mjs` junta o código (esbuild), abre o Chrome sem janela na placa de vídeo, desenha com Three.js, acumula subquadros (borrão de movimento de verdade) e codifica direto na placa (WebCodecs). Nada de captura de tela. Numa GTX 1650: 25 a 60 ms por quadro em 480p, 200 a 400 ms em 1080p com 24 subquadros (1 minuto de vídeo final sai em 6 a 10 min).

## Comandos (dentro de `motor/`, salvo indicação)
| Para | Comando |
|---|---|
| ver instantes | `node servidor.mjs stills 0.5,1.8 0.45 6` e `python folha.py saida/_f.jpg 420 0.5 1.8` |
| só algumas cenas | `SO=c03,c04 SAIDA=saida-b LIM=55 node servidor.mjs stills ...` |
| medir folga entre letra e objeto | `QA=1` antes do comando (imprime a menor distância em cada quadro) |
| ver entrada ou passagem | na raiz da peça: `python scripts/tira.py critica/x.jpg 0.0333 14 3.10` |
| prévia com som | `python scripts/render.py previa previa-v1` |
| final | `python scripts/render.py final` (só com ordem) |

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
| desenho lento, aviso de CPU no log | Chrome sem placa: driver, ou outro programa usando a GPU |
| memória estoura | peças demais criadas ao mesmo tempo: menos triângulos, texturas de 1024 |

Versões testadas: three 0.170.0, esbuild 0.28.1. Depois de mexer no motor, rode `python scripts/autoteste.py` (na pasta da skill).

## Índice de técnicas nas peças antigas
Só se as pastas existirem neste computador. É código específico: copie a técnica, adapte e troque o visual.
| Técnica | Onde |
|---|---|
| letra líquida (tinta, ouro) com campo de distância | `conteudo/2026-12-27-a-meu-favor/motor/src/x_a.js`, `c03.js`, `c04.js` |
| corrente de elos por curva, pingente com relevo por mapa de altura | mesma pasta, `nucleo.js`, `scripts/relevos.py` |
| pó, névoa e letra que se condensa | mesma pasta, `x_d.js`, `c14.js` |
| cetim que ondula e rasga, letra em relevo no tecido | `conteudo/2026-12-28-rainha-da-finesse/motor/src/c03.js`, `c09.js`, `x_a.js`, `x_c.js` |
| fumaça que escreve, contador rolando, chuva com reflexo trocado | mesma pasta, `c12.js`, `c10.js`, `c16.js` |
| objeto 3D gerado e separado em peças no Blender | mesma pasta, `scripts/pecas.py`, `monta.py` |
| serra percorrida, retrovisor, letreiro de acrílico, looping, constelação, regolito | `conteudo/2026-12-28-04am/motor/src/x_a.js` a `x_d.js` |
| painel de instrumentos desenhado em código (Python) | `conteudo/2026-10-20-noite-perfeita/scripts/painel.py` |
| letra digitada em telas reais, mergulho no ponto (fframes) | `conteudo/2026-10-18-freestyle-de-luxo/` |
