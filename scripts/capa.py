"""Capa 1080x1920 (tudo que importa entre y 240 e 1680, o recorte 3:4 do perfil) + legenda do post. uso: python scripts/capa.py tempo [recuo]   recuo 1.15 = afasta 15% pra caber no recorte
Sai out/capa-<slug>.jpg, prep/capa-guia.jpg (com o recorte marcado, pra conferir) e out/legenda-<slug>.txt."""
from peca import *;from PIL import Image,ImageDraw,ImageFont,ImageFilter
t=float(sys.argv[1]);rec=sys.argv[2] if len(sys.argv)>2 else '1';r=subprocess.run(['node','servidor.mjs','stills',f'{t:.3f}','1','24',rec],cwd='motor',env={**os.environ,'SAIDA':'saida-capa'},capture_output=True,text=True,encoding='utf-8');assert r.returncode==0,r.stdout
b=Image.open(f'motor/saida-capa/q{t:06.3f}.png').convert('RGB');F=ImageFont.truetype('motor/pub/rg.ttf',36);tx=C['artista'].upper();tr=20;w=sum(F.getlength(c)+tr for c in tx)-tr;L=Image.new('L',b.size,0);d=ImageDraw.Draw(L);x=(1080-w)/2
for c in tx:d.text((x,1608),c,font=F,fill=255);x+=F.getlength(c)+tr
s=L.filter(ImageFilter.GaussianBlur(16)).point(lambda v:min(255,v*3));b=Image.composite(Image.new('RGB',b.size,(6,5,4)),b,s.point(lambda v:int(v*.75)));b.paste((246,238,228),(0,0),L);b.save(f"out/capa-{C['slug']}.jpg",quality=95,subsampling=0)
p=b.copy();ImageDraw.Draw(p).rectangle([0,240,1079,1680],outline=(80,255,120),width=3);p.resize((540,960)).save('prep/capa-guia.jpg');l=RAIZ/f"out/legenda-{C['slug']}.txt"
if not l.exists():l.write_text(f"🎵 {C['titulo']} · {C['artista']}\n\n{C.get('tags','')}\n",'utf-8')
print('out/capa, prep/capa-guia.jpg e',l.name)
