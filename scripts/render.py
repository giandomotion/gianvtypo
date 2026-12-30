"""Render inteiro com som. uso:
  python scripts/render.py previa [nome] [subquadros=6]        480p com som -> saida/<nome>.mp4 (depois roda sozinho o teste de som). ESCALA=0.6667 na frente = 720p, pra julgar sombra e acabamento
  python scripts/render.py trecho ini fim [nome] [sub]         pedaco sem som, 480p
  python scripts/render.py final [subquadros=24]               1080p30 -> out/<slug>-final.mp4. SO COM ORDEM DA PESSOA.
Rode em segundo plano. Abre uma janela com o progresso (Windows)."""
from peca import *;import time
modo,*a=sys.argv[1:] or['ajuda'];D=C['quadros']/30;LOG=RAIZ/'out/render.log'
if modo not in('previa','trecho','final'):sys.exit(__doc__)
fi=modo=='final';ini,fim=(float(a.pop(0)),float(a.pop(0))) if modo=='trecho' else(0,D)
if fi:nome=C['slug']+'-final';sub=a[0] if a else '24'
else:nome=a[0] if a else modo;sub=a[1] if len(a)>1 else '6'
tot=round(fim*30)-round(ini*30);S='saida-final' if fi else 'saida-m';LOG.write_text('')
def diz(s):
    print(s)
    with LOG.open('a',encoding='utf-8') as f:f.write(s+'\n')
PRE=40   # o codificador leva uns 18 quadros pra chegar na nitidez cheia (a abertura saia 20% mais mole): grava 40 a mais antes e descarta
JAN=['powershell','-NoProfile','-WindowStyle','Hidden','-ExecutionPolicy','Bypass','-File',str(RAIZ/'scripts/janela.ps1'),'-Log',str(LOG),'-Total',str(tot+PRE),'-Pasta',str(RAIZ/('out' if fi else 'saida')),'-Titulo',f"{C['titulo']}, {'final 1080p' if fi else modo}"]   # montada sempre: assim o autoteste (que roda sem janela) pega erro aqui
if sys.platform=='win32' and tot>60 and not os.environ.get('SEM_JANELA'):subprocess.Popen(JAN,stdin=subprocess.DEVNULL,stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL,close_fds=True)   # solta: a janela aberta nao pode segurar quem espera a saida
p=subprocess.Popen(['node','servidor.mjs','video',str(ini-PRE/30),f'{fim+.0001:.5f}','1' if fi else os.environ.get('ESCALA','0.445'),sub,nome],cwd='motor',env={**os.environ,'SAIDA':S,'LIM':'9000' if fi else '4000'},stdout=subprocess.PIPE,text=True,encoding='utf-8')
for l in p.stdout:diz(l.rstrip())
if p.wait():diz('FALHOU');sys.exit(1)
h=RAIZ/f'motor/{S}/{nome}.h264';o=RAIZ/('out' if fi else 'saida')/f'{nome}.mp4';w,t=(1080,1920) if fi else((720,1280) if os.environ.get('ESCALA') else(480,854));cod=CFG.get('codificador','libx264')
Q={'h264_nvenc':['-preset','p7','-tune','hq','-rc','vbr','-cq','17','-b:v','0','-maxrate','32M','-bufsize','64M','-bf','3','-spatial-aq','1','-aq-strength','8'] if fi else['-preset','p6','-cq','21'],'h264_videotoolbox':['-b:v','28M' if fi else '5M'],'h264_qsv':['-global_quality','17' if fi else '22'],'h264_amf':['-rc','cqp','-qp_i','17' if fi else '22','-qp_p','17' if fi else '22'],'libx264':['-preset','medium','-crf','15' if fi else '20']}[cod]
som=[] if modo=='trecho' else['-i','saida/audio.wav'];c=['ffmpeg','-v','error','-y','-r','30','-i',str(h),*som,'-vf',f'trim=start_frame={PRE},setpts=PTS-STARTPTS,scale={w}:{t}:in_range=pc:in_color_matrix=bt709:out_range=tv:out_color_matrix=bt709,format=yuv420p','-color_range','tv','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709','-c:v',cod,*Q,*(['-profile:v','high'] if fi else[]),*(['-c:a','aac','-b:a','320k' if fi else '192k','-shortest'] if som else[]),'-movflags','+faststart',str(o)]
if subprocess.run(c).returncode:diz('FALHOU na exportacao');sys.exit(1)
fi or h.unlink();r=subprocess.run(['ffprobe','-v','error','-count_packets','-show_entries','stream=codec_name,width,height,r_frame_rate,nb_read_packets,duration','-of','csv=p=0',str(o)],capture_output=True,text=True).stdout;diz(r.strip());nq=int(re.search(r'(\d+)\s*$',r.splitlines()[0]).group(1));diz(f'{o}  {o.stat().st_size/1e6:.0f} MB, {nq} quadros'+('' if nq==tot else f'  ERRO: esperado {tot}'));diz('PRONTO')
if som:subprocess.run([sys.executable,'scripts/testa_som.py',str(o)])
sys.exit(0 if nq==tot else 1)
