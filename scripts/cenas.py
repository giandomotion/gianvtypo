"""Troca o exemplo pelo esqueleto da peca. uso: python scripts/cenas.py 3.30 8.44 11.04 ... (instante em que cada cena TROCA; o fim e do laco)
Cria cNN.js vazios e pNN.js de corte invisivel. O exemplo vai pra motor/exemplo/. Nunca passa por cima de cena que ja existe."""
from peca import *;import shutil
T=[float(x) for x in sys.argv[1:]];S=RAIZ/'motor/src';X=RAIZ/'motor/exemplo';D=C['quadros']/30;assert T and T==sorted(T) and T[-1]<D,'tempos em ordem crescente e menores que a duracao ('+str(round(D,2))+' s)'
if (S/'x_domino.js').exists():
    X.mkdir(exist_ok=True)
    for f in[*S.glob('c??.js'),*S.glob('p??.js'),S/'x_domino.js']:shutil.move(f,X/f.name)
    t=(S/'tempo.js').read_text('utf-8');shutil.copy(S/'tempo.js',X/'tempo.js')
    t=re.sub(r'export const IMPACTOS=.*',f"export const IMPACTOS=[{{t:0,n:3,x:.5,y:.5,seminv:1}},{{t:DUR,n:3,x:.5,y:.5,seminv:1}}];",t);t=re.sub(r'export const REFORCO=.*','export const REFORCO=[];',t);t=t.replace('const ABERTO=.6;','const ABERTO=.5;');(S/'tempo.js').write_text(t,'utf-8')
fez=[]
for i in range(1,len(T)+2):
    a=0 if i==1 else T[i-2];b=T[i-1] if i<=len(T) else D;f=S/f'c{i:02d}.js'
    if not f.exists():f.write_text(f"// {i:02d} de {a:.2f} a {b:.2f}. O que acontece:\n//   de onde vem:            no que vira:\nimport {{THREE,cena,seg,E,kf,lim,mix,soco}} from './nucleo.js';import {{mira,visor}} from './kit.js';\nexport function cria(){{const{{s,cam,chao}}=cena();const V=visor(s,cam);\n  return{{s,cam,tick(t,fx){{chao.tick(t);mira(cam,{{h:6.4,z:38.2,sy:3.7}});V.ajusta();fx.brilho=.8;fx.ab=.15}}}}}}\n",'utf-8');fez.append(f.name)
    p=S/f'p{i:02d}.js';para='c01, laco' if i>len(T) else f'c{i+1:02d}';t=b-.5 if i>len(T) else b
    if not p.exists():p.write_text(f"// passagem {i} (c{i:02d} > {para}). O que sai VIRA o que entra:            Dono:\nexport default {{t:{round(t*30)/30+1/60:.4f},dur:.002,tipo:'funde',x:.5,y:.5}};\n",'utf-8');fez.append(p.name)
print('criados:',' '.join(fez) or 'nada (ja existiam)')
