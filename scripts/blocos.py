"""Acha o bloco CONTINUO da musica (sem emenda) que fecha em laco. uso: python scripts/blocos.py inicio [min] [max]   (segundos na musica.wav; padrao 40 a 62)
Mede o BPM fino pela repeticao, o tempo 1 do compasso perto do inicio pedido e, para cada numero de compassos, se a voz esta calada nas bordas e se a batida segue igual na virada."""
from peca import *;import numpy as np,scipy.signal as ss
A=float(sys.argv[1]);mn=float(sys.argv[2]) if len(sys.argv)>2 else 40;mx=float(sys.argv[3]) if len(sys.argv)>3 else 62
m=le('musica/musica.wav');v=le('prep/voz.wav') if (RAIZ/'prep/voz.wav').exists() else m*0;n=min(len(m),len(v));b=(m[:n]-v[:n]).mean(1);v=v[:n].mean(1);R=4000;H=SR//R
def env(x,lo,hi):e=np.abs(ss.sosfilt(ss.butter(4,[lo,hi],'bandpass',fs=SR,output='sos'),x));e=np.convolve(e,np.ones(48)/48,'same')[::H];return e
f=lambda e:np.maximum(np.diff(e,prepend=e[0]),0);ag=f(env(b,3000,12000));gr=env(b,35,110);gf=np.maximum(gr-np.roll(gr,int(.025*R)),0);i=lambda t:int(t*R);T=n/SR;fim=min(T-2,A+mx+6)
def casa(t0,t1,dur,folga=.06):   # quanto o trecho em t1 repete o de t0: (semelhanca, desvio s)
    x=ag[i(t0):i(t0+dur)];k=i(folga);w=ag[max(0,i(t1)-k):i(t1+dur)+k]
    if len(w)<len(x)+k:return 0,0
    c=ss.correlate(w,x,'valid');j=c.argmax();return float(c[j]/(np.linalg.norm(x)*np.linalg.norm(w[j:j+len(x)])+1e-9)),(j-k)/R
# BPM fino: atraso entre compassos repetidos
q=C['bpm_aprox'];best=[]
for k in(4,8,12,16):
    L=k*240/q;r=[(s,60*4*k/(L+d)) for t0 in np.arange(A,fim-L-6,240/q) for s,d in[casa(t0,t0+L,4*60/q*1.9)]];r.sort(reverse=True)
    if r:best+=[(s*k,b_) for s,b_ in r[:3]]
w=np.array(best);o=np.argsort(w[:,1]);c=np.cumsum(w[o,0]);bpm=float(w[o,1][np.searchsorted(c,c[-1]/2)]);r=round(bpm);bpm=float(r) if abs(bpm-r)<.004 else round(bpm,3);BAR=240/bpm;print(f'BPM fino {bpm} | compasso {BAR:.4f} s')
# tempo 1: dobra a musica no compasso e procura a fase com grave nela e caixa no meio (tempo 3) ou nos tempos 2 e 4. Se perto do pedido a energia salta de vez (drop, entrada de parte), o bloco comeca ali
sn=f(env(b,1500,6000));t=np.arange(i(A),min(i(fim),len(gf)));nb=int(BAR/.01);fase=(((t/R-A)%BAR)/BAR*nb).astype(int)%nb
def dobra(e):h=np.bincount(fase,e[t],nb);h=sum(np.roll(h,k) for k in range(-3,4));h=h-np.median(h);return np.maximum(h,0)/(h.max()+1e-9)
g_,s_,a_=dobra(gf),dobra(sn),dobra(ag);ro=lambda h,q:np.roll(h,-int(round(nb*q)));pt=g_+.5*a_+np.maximum(ro(s_,.5),.5*(ro(s_,.25)+ro(s_,.75)))-.6*s_;pk=[k for k in range(nb) if pt[k]==max(pt[(k+q)%nb] for q in range(-8,9))]
hh=env(b,6000,12000);nv=lambda x:max(20*np.log10((e[i(x):i(x+.12)].mean()+2e-5)/(e[max(0,i(x-.25)):i(x-.02)].mean()+2e-5)) for e in(hh,gr));at,_=ss.find_peaks((ag/ag.max()+gf/gf.max())[i(A-.6*BAR):i(A+1.3*BAR)],distance=i(.06));at=at/R+A-.6*BAR;sal=sorted(((float(nv(x)),float(x)) for x in at),reverse=True)[:3];cand=[]
for k in pk:
    for v_ in(-1,0,1):
        x=A+k/nb*BAR+v_*BAR
        if not A-.6*BAR<=x<=A+1.1*BAR:continue
        w=(ag+gf*2)[i(x-.04):i(x+.04)];x=x-.04+w.argmax()/R;cand.append((float(pt[k]-.25*abs(x-A)/BAR),float(x)))
cand.sort(reverse=True);cand=cand[:5];print('tempo 1 do compasso, do mais provavel (nota, s):',[(round(s,2),round(x,3)) for s,x in cand]);print('entrada de parte (salto de energia em dB, s):',[(round(q),round(x,3)) for q,x in sal]);ju=(ag/ag.max()+gf/gf.max());fino=lambda x:x-.02+ju[i(x-.02):i(x+.06)].argmax()/R;D=float(os.environ.get('INI') or (fino(sal[0][1]) if sal[0][0]>35 else cand[0][1]))   # 35 dB = saiu do silencio
db=lambda a,z:20*np.log10(np.sqrt((v[int(a*SR):int(z*SR)]**2).mean())+1e-9) if z<T else -99
print(f'\ninicio {D:.3f} ({int(D//60)}:{D%60:04.1f}) | voz no inicio {db(D-.02,D+.12):.0f} dB\ncompassos  dura   termina   voz no corte   a base depois do corte');L=[]
for N in range(int(np.ceil(mn/BAR)),int(mx/BAR)+1):
    F=D+N*BAR
    if F>T-1:break
    s,d=casa(D,F,BAR*1.7);vz=max(db(F-.10,F),db(F,F+.08));nota=-max(0,(vz+40)/20)+.5*s+(.10 if N%8==0 else .06 if N%4==0 else 0);L.append((nota,N,F,vz,s,d))
for nota,N,F,vz,s,d in sorted(L,reverse=True)[:9]:print(f'{N:6d}   {N*BAR:6.2f}  {int(F//60)}:{F%60:04.1f}   {vz:6.0f} dB      '+(f'repete o comeco ({s:.2f}, desvio {d*1000:+.1f} ms): laco facil' if s>.3 else 'muda ou some ali: so serve se a musica respira nesse ponto'))
print('\nVoz no corte perto de -40 dB ou menos = calada. Outro comeco: INI=segundos python scripts/blocos.py ... A lista e ordem de voz calada, nao de gosto: escolha pelo sentido da letra (frase que fecha) e rode, por exemplo:\n  python scripts/corte.py',round(D,3),sorted(L,reverse=True)[0][1],bpm)
grava(bpm=bpm)
