// 01 A PRIMEIRA CAI. Camera nasce COLADA atras da primeira peca (escuro = o debaixo da ultima placa), ela cai no drop e a camera corre rente ao chao atras da onda, deita nas curvas, descola e SOBE girando ate ver tudo de cima: UMA / PUXA / OUTRA.
//   de onde vem: a letra ja estava la, na face de tras de cada peca; so aparece quando a peca cai      no que vira: a onda sai pelo outro lado do campo e segue viagem (c02)
import {cena,COMPASSO as B} from './nucleo.js';import {visor} from './kit.js';import {mundo,camera} from './x_domino.js';
export function cria(){const c=cena('cor',{chao:false}),{s,cam}=c;visor(s,cam);const m=mundo(c,{pecas:1,gigantes:0});return{s,cam,tick(t,fx){m.tick(t);camera(cam,t);fx.brilho=.35;fx.ab=.12;fx.vinheta=.20}}}
