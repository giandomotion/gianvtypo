"""Musica aprovada (intacta) + efeitos -> saida/mix.wav e a copia saida/audio.wav, que o render.py usa (-14 LUFS, pico ate -1,4). So realca o grave da propria musica; nao soma sub, nao faz vacuo na musica."""
from peca import *;import numpy as np,soundfile as sf,scipy.signal as ss
from numba import njit
m=le('saida/musica.wav');n=len(m);fx=np.zeros((n,2));trav=np.zeros((n,2));VACUO=[];ABAFA=[];DUR=C['quadros']/30;B=DUR/C['corte']['compassos'];exec(open('scripts/eventos.py',encoding='utf-8').read())
T=[RAIZ/'sons',*[pathlib.Path(p) for p in CFG.get('bancos',[])]];db=lambda x:10**(x/20);falta=set();fora=[]

for nome,t,al,p,hp,*mais in EV:   # mais: [duracao em s ou None, (lado de, lado ate), subida em s] com -1 esquerda e +1 direita
    f=next((q/f'{nome}.wav' for q in T if (q/f'{nome}.wav').exists()),None)
    if not f:falta.add(nome);continue
    if not -.05<=t<=DUR+.05:fora.append((nome,round(t,2)))
    dura,lado,entra=(mais+[None]*3)[:3];y=le(f).copy();y=ss.sosfilt(ss.butter(2,hp,'highpass',fs=SR,output='sos'),y,axis=0);y=y/np.abs(y).max()*db(p);e=np.abs(y).max(1);d={'pico':np.nonzero(e>e.max()*.45)[0][0],'fim':np.nonzero(e>e.max()*.1)[0][-1],'inicio':0,'corpo':int(np.convolve((y**2).mean(1),np.ones(1920)/1920,'same').argmax())}[al]   # corpo: o trecho de 40 ms mais forte (sopro tem estalinho antes, o pico engana)
    if al=='fim':y=y[:d];k=min(400,len(y));y[-k:]*=np.linspace(1,0,k)[:,None]
    else:k=min(int(.25*SR),len(y)//3);y[-k:]*=np.linspace(1,0,k)[:,None]
    if dura and len(y)>d+int(dura*SR):y=y[:d+int(dura*SR)];k=min(int(.15*SR),len(y)//3);y[-k:]*=np.linspace(1,0,k)[:,None]
    if entra:k=int(entra*SR);y[:k]*=(np.linspace(0,1,k)**1.5)[:,None]
    if lado:x=y.mean(1);x*=np.abs(y).max()/max(np.abs(x).max(),1e-9);a_=(np.linspace(lado[0],lado[1],len(x))+1)*np.pi/4;y=np.stack([x*np.cos(a_),x*np.sin(a_)],1)*2**.5*.85
    i=int(t*SR)-d
    for j in(0,-n,n):   # o que passa do fim volta no comeco (laco)
        a,b=max(0,i+j),min(n,i+j+len(y))
        if b>a:(trav if nome.startswith('travessia') else fx)[a:b]+=y[a-i-j:b-i-j]
if falta:sys.exit('Faltam sons: '+' '.join(sorted(falta))+'. Faca com: python scripts/sons.py elevenlabs (ou earshot), ou aponte um banco em ~/.gianvtypo/config.json ("bancos").')
if fora:print('AVISO: efeitos fora da duracao:',fora)
# so nos efeitos (a musica nunca passa por aqui). ABAFA: (de, ate, Hz, entrada s, saida s) = o mundo que fica para tras abafa; a travessia em si nao. VACUO: (de, ate) = efeitos em silencio antes do impacto
_t=np.arange(n)/SR
for a,b,hz,ea,sa in ABAFA:
    w=np.clip((_t-a)/ea,0,1)*np.clip((b-_t)/sa,0,1);w=(w*w*(3-2*w))[:,None];fx=fx*(1-w)+ss.sosfiltfilt(ss.butter(2,hz,'low',fs=SR,output='sos'),fx,axis=0)*w
fx+=trav
for a,b in VACUO:fx*=(1-np.clip((_t-a)/.06,0,1)*np.clip((b-_t)/.004,0,1))[:,None]
# a voz manda: na faixa da fala (1 a 5 kHz), quando ha voz, o efeito nunca passa dela. So o efeito abaixa; musica e voz nao sao tocadas
def protege(fx):
    if not (RAIZ/'saida/voz.wav').exists():return fx
    v=le('saida/voz.wav')[:n];bp=ss.butter(4,[1000,5000],'band',fs=SR,output='sos');w=int(.06*SR);Vb=ss.sosfiltfilt(bp,v,axis=0)
    r=lambda x:np.sqrt(np.convolve((x**2).mean(1),np.ones(w)/w,'same')+1e-12)
    lig=np.clip((20*np.log10(r(v))+36)/8,0,1);j=np.hanning(1440);j/=j.sum()
    for _ in range(3):   # 3 passadas: chega a 3 dB abaixo da voz na faixa, o corpo (abaixo de 1 kHz) fica inteiro
        Fb=ss.sosfiltfilt(bp,fx,axis=0);g=np.clip(r(Vb)*db(-3)/r(Fb),db(-24),1)**lig;fx=fx+Fb*(np.convolve(g,j,'same')-1)[:,None]
    return fx
fx=protege(fx)
tt=np.arange(n)/SR;gan=np.zeros(n)
for t,g in REALCE:q=tt-t;j=(q>=0)&(q<1.2);gan[j]=np.maximum(gan[j],g*np.exp(-q[j]/.35)*np.minimum(1,q[j]/.006))
gr=ss.sosfiltfilt(ss.butter(2,130,'low',fs=SR,output='sos'),m,axis=0);mix=m+gr*(db(gan)-1)[:,None]+fx
@njit
def env(g,w,a):
    o=np.empty(len(g));s=1.
    for i in range(len(g)):
        x=g[i:i+w].min();s=x if x<s else a*s+(1-a)*x;o[i]=s
    return o
def limita(y,teto=db(-1.4)):g=np.minimum(1,teto/np.maximum(np.abs(y).max(1),1e-9));return y*env(g,int(.004*SR),np.exp(-1/(.06*SR)))[:,None]
def mede(y):sf.write('saida/_t.wav',y,SR);return lufs('saida/_t.wav')
G=0
for _ in range(3):I_,p_=mede(limita(mix*db(G)));G+=-14-I_
y=limita(mix*db(G));I_,p_=mede(y);(RAIZ/'saida/_t.wav').unlink();sf.write('saida/audio.wav',y,SR,subtype='PCM_24');sf.write('saida/mix.wav',y,SR,subtype='PCM_24');sf.write('saida/_efeitos.wav',fx*db(G),SR,subtype='PCM_24');print('LUFS',I_,'pico',p_,'ganho',round(G,2),'efeitos',len(EV))
