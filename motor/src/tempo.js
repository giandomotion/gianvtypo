// Relogio da peca: cenas e passagens entram sozinhas (todo src/cNN.js e pNN.js, em ordem). Aqui ficam as pancadas, o obturador e o reforco.
import {C,P} from '#cenas'; import {DUR,COMPASSO as B} from './batidas.js';
export {DUR};
const volta={cria(){const o=C[0].cria();return{...o,tick:(t,fx)=>o.tick(t-DUR,fx)}}};   // laco: o fim cai na abertura com tempo negativo
export const CENAS=[...C,volta].map(c=>({cria:c.cria})), PASSAGENS=P;
if(P.length!==C.length)throw Error(`Sao ${C.length} cenas e ${P.length} passagens. Tem que ser o mesmo numero: a ultima passagem e a do laco (volta pra c01).`);
P.forEach((p,i)=>{if(i&&p.t<=P[i-1].t)throw Error(`Passagem ${i+1} (t ${p.t}) vem antes da ${i} (t ${P[i-1].t}).`)});
/** Pancadas em cima do bumbo da musica: n 3 = drop (no maximo 3 na peca), 2 = grave forte, 1 = grave. o = forca da onda (.2 a .6). x,y = centro (0..1, y pra cima). seminv = sem o negativo. pre = segundos de escuro antes da pancada (.26 no drop; .001 = sem, quando a cena ja faz o proprio vacuo). */
export const IMPACTOS=[{t:.034,n:3,x:.5,y:.45,o:.2,seminv:1,pre:.001},...[1.5,1.75,2.0].map(k=>({t:k*B,n:1,x:.5,y:.5,o:.12})),...[4.75,5.25,5.5].map(k=>({t:k*B,n:1,x:.5,y:.5,o:.15}))];   // o drop bate 1 quadro depois do 0: o quadro 0 fica limpo
/** Separacao de cor no tempo, 3 quadros depois de um drop: {a,b,rgb:1}. Nunca no quadro 0 (pinta a abertura). */
export const ECOS=[];
/** Subquadros a mais onde a imagem corre: [de, ate, vezes]. Rastro com copias visiveis (pente) = trecho que falta aqui. 2 em camera rapida, 4 em chicote. */
export const REFORCO=[[.2,1.2*B,3],[2.2*B,4.1*B,3],[5.2*B,5.8*B,3]];
/** Abertura do obturador (fracao do quadro que borra). .5 = 180 graus, normal. .92 = peca de velocidade: o chao vira rastro e a letra que anda com a camera fica nitida. */
const ABERTO=.6;
export const OBTURADOR=t=>{let d=9;for(const p of PASSAGENS)d=Math.min(d,Math.abs(t-p.t)-p.dur/2);for(const g of IMPACTOS)if(g.n>1)d=Math.min(d,t<g.t?g.t-t:Math.max(0,t-g.t-.1));const k=Math.min(1,Math.max(0,d/.25));return .5+(ABERTO-.5)*k*k*(3-2*k)};
