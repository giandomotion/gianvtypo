// Os mundos da peca: luz, fundo, reflexo e chao. Troque tudo aqui para a paleta aprovada; nada de cor de peca antiga no nucleo.
// amb.cartoes = paineis de luz que as letras e os objetos refletem: [largura, altura, x, y, z, [r,g,b]] (acima de 1 = luz forte).
export const MUNDOS={
  noite:{amb:{fundo:[.004,.005,.007],cartoes:[[1.0,12,-7,5,3,[4.4,4.5,4.6]],[7,.7,0,9,2,[4.6,4.4,4.1]],[.8,10,7.5,4,-3,[2.6,2.8,3.0]],[9,.5,0,8,-5,[3.0,3.1,3.2]],[12,2.4,0,-1,-9,[.20,.22,.25]],[5,.5,1,8,7,[3.4,3.2,3.0]]]},ambForca:.55,
    fundo:{perto:[.020,.022,.027],longe:[.0025,.003,.0045],foco:[.5,.44],raio:.62},luz:{cor:0xdfe8f5,forca:.16},contra:{cor:0xcfdcf0,forca:.7},chao:{}},
  dia:{amb:{fundo:[.30,.29,.28],cartoes:[[7,10,-8,4,5,[3.0,2.9,2.8]],[9,3,0,9,2,[3.2,3.1,3.0]],[3,8,8,2,4,[1.4,1.35,1.3]],[12,6,0,2,-9,[.6,.58,.55]],[3,10,-1.5,1,9,[.05,.05,.05]]]},ambForca:1,
    fundo:{perto:[.82,.80,.77],longe:[.40,.38,.36],foco:[.5,.6],raio:.95},luz:{cor:0xfff4e8,forca:2.7,pos:[-8,14,13],sombra:1},contra:{cor:0xffffff,forca:.7,pos:[9,6,-11]},chao:{cor:[.55,.53,.50],longe:[.70,.68,.65],refl:.4,bor:.010,agua:.15,junta:.35,sombra:.3}},
  cor:{amb:{fundo:[.42,.16,.07],cartoes:[[14,9,-7,8,6,[3.4,3.1,2.8]],[9,3,0,10,0,[3.2,3.0,2.8]],[4,9,9,4,3,[1.5,1.2,1.0]],[16,8,0,2,-10,[.9,.30,.12]],[14,6,0,-8,2,[.8,.22,.08]]]},ambForca:.75,   // fundo infinito de uma cor viva, sol baixo
    fundo:{perto:[.80,.150,.036],longe:[.62,.085,.018],foco:[.5,.5],raio:1.1},luz:{cor:0xfff0dc,forca:3.2,pos:[-8,14,13],sombra:1},contra:{cor:0xffc9a0,forca:.6,pos:[9,6,-11]},chao:{}},
};
export const ACENTO=[1,.90,.74];                       // fio de luz das passagens e clarao da pancada
export const NEGATIVO=[[.985,.955,.89],[.035,.028,.02]];   // inversao de 1 a 2 quadros no drop: [onde era escuro, onde era claro]
