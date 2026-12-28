"""Corta o bloco continuo e fecha o laco. uso: python scripts/corte.py inicio compassos bpm   (sem argumento: repete o ultimo). Musica original, so ganho: nada de recolar voz e base, nada de compressor.
Sai: saida/musica.wav (audio do Reel), saida/voz.wav (voz no mesmo tempo, pra medir), trecho e prova do laco em MP3 pra pessoa OUVIR E APROVAR."""
from peca import *;import numpy as np,soundfile as sf,librosa,scipy.signal as ss
if len(sys.argv)>3:grava(corte=dict(ini=float(sys.argv[1]),compassos=int(sys.argv[2]),bpm=float(sys.argv[3])))
k=C['corte'];D,N,BPM=k['ini'],k['compassos'],k['bpm'];ANT=.012;I=lambda t:int(round(t*SR));y=le('musica/musica.wav');v=le('prep/voz.wav')
bruto=N*240/BPM;Q=round(bruto*30);n=Q*(SR//30);K=n/(bruto*SR)                                  # estica menos de 0,05% pra caber em quadros inteiros a 30 fps
assert abs(K-1)<.002,f'esticaria {abs(K-1)*100:.2f}%: confira o BPM'
a0=max(0,I(D-1));z0=min(len(y),I(D+bruto+3));est=lambda x:librosa.resample(x[a0:z0].T,orig_sr=SR,target_sr=SR*K,res_type='soxr_vhq',scale=False).T;y=est(y);v=est(v);m=min(len(y),len(v));y,v=y[:m],v[:m]
a=I((D-a0/SR)*K-ANT);fim=a+n;assert fim+I(.4)<=len(y),'o bloco passa do fim da musica';o=y[a:fim].copy();voz=v[a:fim].copy()
o[:I(.005)]*=np.linspace(0,1,I(.005))[:,None]                                                 # 5 ms antes do ataque: sem degrau
c=I(.30);o[:c]+=(y[fim:fim+c]-v[fim:fim+c])*(np.cos(np.linspace(0,np.pi/2,c))**2)[:,None]     # a base nao para: a cauda do fim morre por baixo do comeco
w=I(.006);o[-w:]-=v[fim-w:fim]*np.linspace(0,1,w)[:,None]
sf.write('saida/_t.wav',o,SR,subtype='FLOAT');L,p=lufs('saida/_t.wav');g=min(-14-L,-1.2-p);o*=10**(g/20);(RAIZ/'saida/_t.wav').unlink();sf.write('saida/musica.wav',o,SR,subtype='PCM_24');sf.write('saida/voz.wav',voz*10**(g/20),SR,subtype='PCM_24')
grava(quadros=Q,bpm=BPM,inicio_na_musica=round(D-ANT,4),estica=K)
z=I(8);f=I(.03);pr=np.concatenate([o[-z:],o[:z]]);pr[:f]*=np.linspace(0,1,f)[:,None];pr[-f:]*=np.linspace(1,0,f)[:,None];sf.write('saida/_p.wav',pr,SR,subtype='PCM_24');s=C['slug'];mp3('saida/musica.wav',f'saida/{s}-trecho.mp3');mp3('saida/_p.wav',f'saida/{s}-prova-do-laco.mp3');(RAIZ/'saida/_p.wav').unlink()
j=np.abs(np.diff(pr.mean(1)));cz=j[z-240:z+240].max();print(f'dura {n/SR:.3f} s = {Q} quadros | esticou {(K-1)*100:+.3f}% | {L+g:.1f} LUFS pico {p+g:.1f} | degrau na virada {cz:.4f} (maior degrau normal {j.max():.4f})')
e=np.abs(ss.sosfiltfilt(ss.butter(4,[3000,12000],'bandpass',fs=SR,output='sos'),np.concatenate([o,o]).mean(1)));e=np.convolve(e,np.ones(48)/48,'same')[::12];e=np.maximum(np.diff(e,prepend=0),0);R=SR/12;B=n/N/SR;kk=int(.06*R);bom=True
for nome,t0,t1 in(('dentro do bloco',(N//2-2)*B,(N//2)*B),('atravessando a virada',(N-2)*B,N*B)):
    x=e[int(t0*R):int((t0+1.8*B)*R)];w=e[int(t1*R)-kk:int((t1+1.8*B)*R)+kk];d=(ss.correlate(w,x,'valid').argmax()-kk)/R*1000;print(' ',nome,f'desvio da batida {d:+.1f} ms');bom&=nome[0]=='d' or abs(d)<8
print('LACO OK' if bom and cz<=j.max()*1.02 else 'CONFIRA O LACO: ouca a prova; desvio acima de 8 ms ou degrau aparece no ouvido');print(f'tempo do Reel = (tempo na musica.wav - {D-ANT:.3f}) x {K:.5f}')
