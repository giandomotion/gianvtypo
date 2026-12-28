"""tira.py saida.jpg passo n t0 [t0...] : uma linha por t0, n quadros a cada `passo` s, direto do motor. Pra ver ENTRADA e PASSAGEM de 1 em 1 quadro: passo 0.0333. SO= e SAIDA= valem.
ex.: python scripts/tira.py critica/p01.jpg 0.0333 14 3.10 8.20"""
from peca import *;from PIL import Image,ImageDraw,ImageFont
o,p,n=sys.argv[1],float(sys.argv[2]),int(sys.argv[3]);T=[float(x) for x in sys.argv[4:]];S=os.environ.setdefault('SAIDA','saida-m');os.environ.setdefault('LIM','75');L=[[round(t+i*p,3) for i in range(n)] for t in T]
r=subprocess.run(['node','servidor.mjs','stills',','.join(f'{x:.3f}' for x in sorted({x for l in L for x in l})),'0.16','3'],cwd='motor',capture_output=True,text=True,encoding='utf-8');print(r.stdout.strip()[-300:]);r.returncode and sys.exit(1)
w,h=150,267;s=Image.new('RGB',(w*n,h*len(L)));F=ImageFont.load_default(13)
for y,l in enumerate(L):
    for i,x in enumerate(l):s.paste(Image.open(f'motor/{S}/q{x:06.3f}.png').convert('RGB').resize((w,h)),(i*w,y*h));ImageDraw.Draw(s).text((i*w+3,y*h+1),f'{x:.2f}',font=F,fill='#ff4',stroke_width=2,stroke_fill='#000')
s.save(o,quality=88);print(o)
