// 03 CAI. A corrente vista de lado: a ultima peca bate no C, o C no A, o A no I (um por tempo). A camera da a volta no I e ele cai na lente. O escuro debaixo dele e o escuro antes da primeira peca (laco).
//   de onde vem: os blocos ja estavam em pe no fim da corrente      no que vira: o escuro debaixo do I E o escuro de onde a primeira peca da c01 acende
import {cena} from './nucleo.js';import {mundo,camera} from './x_domino.js';
export function cria(){const c=cena('cor',{chao:false}),{s,cam}=c;const m=mundo(c,{pecas:0,gigantes:1});return{s,cam,tick(t,fx){m.tick(t);camera(cam,t);fx.brilho=.35;fx.ab=.12;fx.vinheta=.20}}}
