// 02 CRESCE. A camera MERGULHA do alto pra beira da fila, corre ao lado das pecas que crescem (1,5 vez cada) e CAEM enquanto ela passa, e abre de lado ate a corrente inteira caber: tres blocos no fim.
//   de onde vem: a mesma fila que saiu da palavra      no que vira: a maior cai em cima do C (c03)
import {cena} from './nucleo.js';import {mundo,camera} from './x_domino.js';
export function cria(){const c=cena('cor',{chao:false}),{s,cam}=c;const m=mundo(c);return{s,cam,tick(t,fx){m.tick(t);camera(cam,t);fx.brilho=.35;fx.ab=.12;fx.vinheta=.20}}}
