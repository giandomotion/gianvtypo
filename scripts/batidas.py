"""Mede graves e caixas no tempo do Reel e grava motor/src/batidas.js (o motor le dali)."""
from peca import *;import numpy as np,scipy.signal as ss
m=le('saida/musica.wav').mean(1);v=le('saida/voz.wav').mean(1);x=m-v[:len(m)];D=C['quadros']/30;N=C['corte']['compassos'];B=D/(N*4)
def ev(lo,hi,lim,dist):
    e=np.abs(ss.sosfiltfilt(ss.butter(4,[lo,hi],'bandpass',fs=SR,output='sos'),x));e=np.convolve(e,np.ones(480)/480,'same')[::48];e=np.r_[np.zeros(30),e];d=np.maximum(e-np.roll(e,25),0);d[:25]=0;p,_=ss.find_peaks(d,height=lim*np.percentile(d,99.7),distance=dist);return[(max(0.,round(float(i-30)/1000-.012,2)),round(float(d[i]/d.max()),2)) for i in p]
g=ev(35,110,.35,160);c=[t for t,f in ev(1500,6000,.45,160) if min((t/B)%1,1-(t/B)%1)<.14]
(RAIZ/'motor/src/batidas.js').write_text(f"// GERADO por scripts/batidas.py (medido em saida/musica.wav). Nao editar na mao.\nexport const DUR={C['quadros']}/30, BPM={C['bpm']}, COMPASSO=DUR/{N};\nexport const GRAVES={json.dumps([t for t,_ in g])}, CAIXAS={json.dumps(c)};\n",'utf-8')
(RAIZ/'refs/batidas.json').write_text(json.dumps({'graves':g,'caixas':c}),'utf-8');print(f'{len(g)} graves, {len(c)} caixas | compasso {D/N:.4f} s');print('GRAVES fortes (candidatos a pancada):',[(t,f) for t,f in g if f>.6]);print('CAIXAS:',c)
