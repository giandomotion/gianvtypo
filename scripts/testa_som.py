"""testa_som.py arquivo.(wav|mp4): a musica continua inteira por baixo dos efeitos, o grave nao foi anulado, e o laco nao tem degrau nem buraco. Teste o MP4: o AAC muda o fim."""
from peca import *;import numpy as np;from scipy.signal import butter,sosfiltfilt
y=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',sys.argv[1],'-f','f32le','-ac','1','-ar','48000','-'],capture_output=True).stdout,np.float32).astype(float);m=le('saida/musica.wav').mean(1);n=min(len(y),len(m));print('dur',round(len(y)/SR,3),'musica',round(len(m)/SR,3))
lo=butter(4,140,'low',fs=SR,output='sos');Y,M=sosfiltfilt(lo,y),sosfiltfilt(lo,m);r=lambda x,a,b:20*np.log10(np.sqrt((x[int(a*SR):int(b*SR)]**2).mean())+1e-7)
T=np.arange(.1,n/SR-.15,.04);D=np.array([r(y,t,t+.05)-r(m,t,t+.05) for t in T]);G=np.array([r(Y,t,t+.08)-r(M,t,t+.08) for t in T]);L=np.array([r(M,t,t+.08) for t in T]);ref=np.median(D)
q=[(round(float(t),2),round(float(d-ref),1)) for t,d in zip(T,D) if d-ref<-3.5];g=[(round(float(t),2),round(float(d-ref),1)) for t,d,l in zip(T,G,L) if l>-30 and d-ref<-4];print('a mix cai abaixo da musica em:',q[:12] or 'nada');print('grave anulado em:',g[:12] or 'nada')
j=np.r_[y[-int(.3*SR):],y[:int(.3*SR)]];e=[r(j,a,a+.02) for a in np.arange(0,.58,.02)];deg=abs(y[0]-y[-1]);nor=max(.12,float(np.quantile(np.abs(np.diff(y)),.9999)));print('laco: menor nivel %.1f dB, degrau %.3f (ate %.3f = o das proprias batidas)'%(min(e),deg,nor));ok=len(q)<3 and len(g)<3 and min(e)>-38 and deg<=nor
print('TUDO OK' if ok else 'REPROVADO');sys.exit(0 if ok else 1)
