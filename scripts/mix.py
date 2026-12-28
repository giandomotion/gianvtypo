"""Musica aprovada (intacta) + efeitos -> saida/audio.wav (-14 LUFS, pico ate -1,4). So realca o grave da propria musica; nao soma sub, nao faz vacuo na musica."""
from peca import *;import numpy as np,soundfile as sf,scipy.signal as ss
from numba import njit
m=le('saida/musica.wav');n=len(m);fx=np.zeros((n,2));DUR=C['quadros']/30;B=DUR/C['corte']['compassos'];exec(open('scripts/eventos.py',encoding='utf-8').read())
T=[RAIZ/'sons',*[pathlib.Path(p) for p in CFG.get('bancos',[])]];db=lambda x:10**(x/20);falta=set();fora=[]

for nome,t,al,p,hp in EV:
    f=next((q/f'{nome}.wav' for q in T if (q/f'{nome}.wav').exists()),None)
    if not f:falta.add(nome);continue
    if not -.05<=t<=DUR+.05:fora.append((nome,round(t,2)))
    y=le(f).copy();y=ss.sosfilt(ss.butter(2,hp,'highpass',fs=SR,output='sos'),y,axis=0);y=y/np.abs(y).max()*db(p);e=np.abs(y).max(1);d={'pico':np.nonzero(e>e.max()*.45)[0][0],'fim':np.nonzero(e>e.max()*.1)[0][-1],'inicio':0}[al]
    if al=='fim':y=y[:d];k=min(400,len(y));y[-k:]*=np.linspace(1,0,k)[:,None]
    else:k=min(int(.25*SR),len(y)//3);y[-k:]*=np.linspace(1,0,k)[:,None]
    i=int(t*SR)-d
    for j in(0,-n,n):   # o que passa do fim volta no comeco (laco)
        a,b=max(0,i+j),min(n,i+j+len(y))
        if b>a:fx[a:b]+=y[a-i-j:b-i-j]
if falta:sys.exit('Faltam sons: '+' '.join(sorted(falta))+'. Faca com: python scripts/sons.py elevenlabs (ou earshot), ou aponte um banco em ~/.gianvtypo/config.json ("bancos").')
if fora:print('AVISO: efeitos fora da duracao:',fora)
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
y=limita(mix*db(G));I_,p_=mede(y);(RAIZ/'saida/_t.wav').unlink();sf.write('saida/audio.wav',y,SR,subtype='PCM_24');print('LUFS',I_,'pico',p_,'ganho',round(G,2),'efeitos',len(EV))
