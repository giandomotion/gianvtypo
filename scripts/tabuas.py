"""Foto de tabuas (sua, de frente, tabuas em pe) -> atlas de 10 tabuas pro assoalho(): motor/pub/tab_cor.jpg e tab_alt.jpg (relevo). Tira a luz da foto e deixa o desenho da madeira.
uso: python scripts/tabuas.py foto.jpg [--deitada] [112-438 438-764 ...]   (faixas em px de cada tabua; sem elas, corta 10 iguais). Use foto que voce pode usar: sua, CC0 ou licenciada."""
import sys,numpy as np;from PIL import Image;from scipy.ndimage import gaussian_filter as G
a=sys.argv[1:] or sys.exit(__doc__);im=Image.open(a[0]).convert('RGB');im=im.rotate(90,expand=True) if '--deitada' in a else im;m=np.asarray(im).astype(np.float32)/255;w=m.shape[1]
X=[tuple(map(int,x.split('-'))) for x in a[1:] if x[0].isdigit()] or [(int(w*i/10),int(w*(i+1)/10)) for i in range(10)];X=(X*10)[:10];W,H=300,2048;C=[];A=[];v=int(m.shape[0]*.01)
for a_,b in X:
    k=int((b-a_)*.04);p=m[v:m.shape[0]-v,a_+k:b-k];p=np.asarray(Image.fromarray((p*255).astype('uint8')).resize((W,H),Image.LANCZOS)).astype(np.float32)/255
    l=p@np.array([.45,.45,.10],np.float32);lo=G(l,(170,60),mode='reflect');d=np.clip(l/(lo+.04),0,2.2);lo2=G(l,(420,200),mode='reflect');me=np.clip((lo/(lo2+.05))**.55,.6,1.5);t=(d**.92)*me**.55;t/=np.median(t);h=p/(l[...,None]+.05);h/=np.median(h.reshape(-1,3),0)
    C.append(np.clip(t[...,None]*np.array([.43,.275,.165],np.float32)*h**.10,0,1));A.append(np.clip(.4+(G(d,.7)-G(d,14)*.75)*.42,0,1))
for n,L in(('cor',C),('alt',A)):Image.fromarray((np.concatenate(L,1)*255).astype('uint8')).save(f'motor/pub/tab_{n}.jpg',quality=95)
print('atlas pronto',W*10,H)
