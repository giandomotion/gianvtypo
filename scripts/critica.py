"""Folhas pros dois criticos + medicao de saltos, quadros parados e quadros pretos. uso: python scripts/critica.py arquivo.mp4   (previa OU final: rode no final tambem)
Sai critica/<nome>/: geral_*.jpg (4 por segundo), densa_*.jpg (1 a cada 2 quadros), passagem_NN.jpg, pancada_*.jpg e roteiro.md (o que cada critico le primeiro)."""
from peca import *;import numpy as np;from PIL import Image,ImageDraw,ImageFont
f=pathlib.Path(sys.argv[1]);D=RAIZ/'critica'/f.stem;D.mkdir(parents=True,exist_ok=True);W,H=240,427
r=subprocess.Popen(['ffmpeg','-v','error','-threads','2','-hwaccel','auto','-i',str(f),'-vf',f'scale={W}:{H}:flags=area','-f','rawvideo','-pix_fmt','rgb24','-'],stdout=subprocess.PIPE);F=ImageFont.load_default(18);q=[];d=[];lu=[];ant=None
while len(b:=r.stdout.read(W*H*3))==W*H*3:a=np.frombuffer(b,np.uint8).reshape(H,W,3);q.append(a.copy());g=a[::2,::2].mean(2);d.append(0 if ant is None else float(np.abs(g-ant).mean()));lu.append(float(g.mean()));ant=g
N=len(q);assert N,'video vazio'
def folha(idx,nome,c=8,W=W,H=H):
    s=Image.new('RGB',(W*c,H*-(-len(idx)//c)))
    for i,k in enumerate(idx):o=Image.fromarray(q[k]);s.paste(o if o.width==W else o.resize((W,H)),(i%c*W,i//c*H));ImageDraw.Draw(s).text((i%c*W+5,i//c*H+3),f'{k/30:.2f}',font=F,fill='#ff3030',stroke_width=2,stroke_fill='#000')
    s.save(D/nome,quality=90)
for b in range(0,N,112):folha(list(range(b,min(N,b+112),7)),f'geral_{b//112:02d}.jpg')
for b in range(0,N,168):folha(list(range(b,min(N,b+168),2)),f'densa_{b//168:02d}.jpg',14,150,267)
tp=max((RAIZ/'motor').glob('saida*/tempos.json'),key=lambda p:p.stat().st_mtime);tp=json.loads(tp.read_text());ks=lambda t:[min(N-1,max(0,round(t*30)+k)) for k in range(16)]
for i,p in enumerate(tp['PASSAGENS']):folha(ks(p['t']-.27),f'passagem_{i+1:02d}.jpg')
for g in tp['IMPACTOS']:
    if g['n']>1 and g['t']<N/30-.2:folha(ks(g['t']-.1),f"pancada_{g['t']:05.2f}.jpg")
d=np.array(d);lu=np.array(lu);med=np.array([np.median(d[max(1,i-4):i+5]) for i in range(N)]);sa=[(round(i/30,2),round(float(d[i]),1),round(float(med[i]),1)) for i in range(1,N) if d[i]>3*med[i]+1.5];pa=[round(float(i+1)/30,2) for i in np.nonzero(d[1:]<.02)[0] if lu[i+1]>4]   # no preto do vacuo nao conta
pr=[round(i/30,2) for i in range(1,N-1) if lu[i]<.4*min(lu[i-1],lu[i+1])-1]
imp=[g['t'] for g in tp['IMPACTOS']];sem=[s for s in sa if all(abs(s[0]-t)>.1 for t in imp)];la=float(np.abs(q[-1].astype(float)-q[0]).mean()),float(np.abs(q[1].astype(float)-q[0]).mean())
R=[f'quadros {N} (esperado {C["quadros"]})',f'saltos fora de pancada (tempo, diferenca, normal ali): {sem or "nenhum"}',f'saltos em cima de pancada: {len(sa)-len(sem)}',f'quadros parados: {pa[:20] or "nenhum"}',f'quadros escuros isolados: {pr or "nenhum"}',f'laco: ultimo>primeiro {la[0]:.1f} contra vizinho {la[1]:.1f} (no drop do quadro 0 e normal ser maior)'];print('\n'.join(R))
br=(RAIZ/'motor/BRIEF.md').read_text('utf-8');i=br.find('\n## Cenas');pl=(RAIZ/'plano.md').read_text('utf-8')
(D/'roteiro.md').write_text(f"# {C['titulo']} ({C['artista']}), {N/30:.1f} s, 30 quadros por segundo, 1080x1920: {f.stem}\n\nFolhas: geral_NN = 4 por segundo; densa_NN = o video inteiro, 1 quadro a cada 2 (pro movimento); passagem_NN e pancada_SS = de 1 em 1 quadro. Tempo em vermelho. Cada quadro aqui tem 240 px: nao acusar falta de nitidez por isso, nem o borrao de movimento.{' Storyboard aprovado: ../../storyboard/storyboard.jpg.' if (RAIZ/'storyboard/storyboard.jpg').exists() else ' Peca sem storyboard em folha.'}\n\n## Medido no arquivo\n- "+'\n- '.join(R)+f"\n\n## Plano\n{pl}\n"+(br[i:] if i>=0 else ''),'utf-8');print(D)
