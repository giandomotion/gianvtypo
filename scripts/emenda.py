"""Refaz so alguns trechos (em quadros) do FINAL 1080p e emenda no h264 bruto: uma codificacao so, sem renderizar tudo de novo. Se o final ainda esta renderizando, espera.
uso: python scripts/emenda.py out/novo.mp4 444-478 836-876   (inicio incluso, fim fora; subquadros iguais aos do final em SUB=24). SO_JUNTA=1 = trechos ja gravados, so junta.
A nitidez refeito/original impressa tem que ficar perto de 1 nas bordas."""
from peca import *;import time,numpy as np;cod=CFG.get('codificador','libx264')
o,*S=sys.argv[1:];S=[tuple(map(int,s.split('-'))) for s in S];n=C['quadros'];LOG=RAIZ/'out/render.log';B='motor/saida-final/'+C['slug']+'-final.h264'
while 'PRONTO' not in LOG.read_text('utf-8'):
    assert 'FALHOU' not in LOG.read_text('utf-8'),'render final falhou';time.sleep(5)
R=[];PRE=40   # o codificador leva uns 18 quadros pra chegar na nitidez cheia: grava 40 a mais e descarta
for i,(a,z) in enumerate(S):
    if os.environ.get('SO_JUNTA'):R.append(f'motor/saida-emenda/nv{i}.h264');continue
    r=subprocess.run(['node','servidor.mjs','video',str((a-PRE)/30),f'{z/30+.0001:.5f}','1',os.environ.get('SUB','24'),f'nv{i}'],cwd='motor',env={**os.environ,'SAIDA':'saida-emenda','LIM':'900'},capture_output=True,text=True,encoding='utf-8');print(r.stdout.strip().splitlines()[-1],flush=True);assert r.returncode==0;R.append(f'motor/saida-emenda/nv{i}.h264')
def q(f,ks):
    e='+'.join(f'eq(n\\,{k})' for k in ks);d=subprocess.run(['ffmpeg','-v','error','-r','30','-i',f,'-vf',f'select={e},scale=540:960,format=gray','-fps_mode','passthrough','-f','rawvideo','-'],capture_output=True).stdout;return np.frombuffer(d,np.uint8).reshape(-1,960,540).astype(float)
for f,(a,z) in zip(R,S):
    m=z-a;A=q(B,[PRE+a,PRE+a+1,PRE+z-2,PRE+z-1]);N=q(f,[PRE,PRE+1,PRE+m-2,PRE+m-1]);niti=lambda X:np.abs(np.diff(X,axis=2)).mean((1,2));print('nitidez refeito/original',(niti(N)/niti(A)).round(3));print('bordas',a,z,'diferenca media refeito x original (0 a 255):',np.abs(A-N).mean((1,2)).round(2),flush=True)
I=['-r','30','-i',B];P=[];p=0
for i,(a,z) in enumerate(S):
    I+=['-r','30','-i',R[i]];P+=([f'[0:v]trim=start_frame={PRE+p}:end_frame={PRE+a},setpts=PTS-STARTPTS'] if a>p else [])+[f'[{i+1}:v]trim=start_frame={PRE}:end_frame={PRE+z-a},setpts=PTS-STARTPTS'];p=z
P.append(f'[0:v]trim=start_frame={PRE+p}:end_frame={PRE+n},setpts=PTS-STARTPTS')
fc=';'.join(x+f'[v{i}]' for i,x in enumerate(P))+';'+''.join(f'[v{i}]' for i in range(len(P)))+f'concat=n={len(P)}:v=1,scale=1080:1920:in_range=pc:in_color_matrix=bt709:out_range=tv:out_color_matrix=bt709,format=yuv420p[v]'
subprocess.run(['ffmpeg','-v','error','-y',*I,'-i','saida/audio.wav','-filter_complex',fc,'-map','[v]','-map',f'{len(S)+1}:a','-r','30','-color_range','tv','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709','-c:v',cod,*({'h264_nvenc':['-preset','p7','-tune','hq','-rc','vbr','-cq','17','-b:v','0','-maxrate','32M','-bufsize','64M','-bf','3','-spatial-aq','1','-aq-strength','8'],'h264_videotoolbox':['-b:v','28M'],'h264_qsv':['-global_quality','17'],'h264_amf':['-rc','cqp','-qp_i','17','-qp_p','17']}.get(cod,['-preset','medium','-crf','15'])),'-profile:v','high','-c:a','aac','-b:a','320k','-shortest','-movflags','+faststart',o],check=True)
print(subprocess.run(['ffprobe','-v','error','-count_packets','-show_entries','stream=codec_name,width,height,r_frame_rate,nb_read_packets,duration','-of','csv=p=0',o],capture_output=True,text=True).stdout,os.path.getsize(o)/1e6,'MB')
