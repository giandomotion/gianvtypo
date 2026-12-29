"""Confere e instala tudo que a skill usa. Uso:
  python instalar.py                 so confere e diz o que falta (com tamanho)
  python instalar.py --instalar      instala o que falta
  opcoes: --sem-voz (pula o separador de voz) --whisper (transcricao local, pra quem nao tem ElevenLabs) --higgsfield (CLI do Higgsfield)
           --earshot (efeitos sonoros sem assinatura: banco local que escolhe por escuta) --claude-mem (memoria permanente do Claude)
O que instala fica em ~/.gianvtypo (Three.js, esbuild e, se precisar, um Python separado). Programas do sistema (Node, ffmpeg, Chrome) vao pelo winget ou brew."""
import json,os,pathlib,platform,shutil,subprocess,sys
CASA=pathlib.Path(os.environ.get('GIANVTYPO_CASA') or pathlib.Path.home()/'.gianvtypo');CFG=CASA/'config.json';SO=platform.system();A=set(sys.argv[1:]);FAZ='--instalar' in A
NPM={'three':'0.170.0','esbuild':'0.28.1'}                                             # versoes em que o motor foi testado: nao subir sem rodar o autoteste
PY={'numpy':'numpy','scipy':'scipy','soundfile':'soundfile','librosa':'librosa','numba':'numba','PIL':'pillow'}
def roda(c,**k):print('  >',' '.join(map(str,c)),flush=True);return subprocess.run(c,**k).returncode==0
def le():
    try:return json.loads(CFG.read_text('utf-8'))
    except Exception:return{}
def grava(**k):CASA.mkdir(parents=True,exist_ok=True);c=le();c.update(k);CFG.write_text(json.dumps(c,indent=1,ensure_ascii=False),'utf-8')
def acha(n):return shutil.which(n)
def chrome():
    e=os.environ;L=[e['CHROME']] if e.get('CHROME') else []
    L+=[os.path.join(e[k],'Google/Chrome/Application/chrome.exe') for k in('PROGRAMFILES','PROGRAMFILES(X86)','LOCALAPPDATA') if e.get(k)] if SO=='Windows' else ['/Applications/Google Chrome.app/Contents/MacOS/Google Chrome','/usr/bin/google-chrome','/usr/bin/google-chrome-stable','/opt/google/chrome/chrome']
    return next((x for x in L if os.path.exists(x)),None)
def tem(py,mods):   # quais modulos faltam nesse Python (find_spec: nao carrega o torch so pra ver se existe)
    r=subprocess.run([py,'-c','import importlib.util as u,sys;print(",".join(m for m in sys.argv[1].split(",") if not u.find_spec(m)))',','.join(mods)],capture_output=True,text=True);return [m for m in r.stdout.strip().split(',') if m] if r.returncode==0 else list(mods)
def cuda():
    try:return subprocess.run(['nvidia-smi','-L'],capture_output=True,text=True).stdout.strip().splitlines()[0]
    except Exception:return''
def codificador():   # testa de verdade: estar na lista do ffmpeg nao quer dizer que a placa aceita
    for c in('h264_nvenc','h264_videotoolbox','h264_qsv','h264_amf'):
        if subprocess.run(['ffmpeg','-v','quiet','-f','lavfi','-i','color=black:s=320x568:r=30:d=0.2','-pix_fmt','yuv420p','-c:v',c,'-f','null','-'],stdin=subprocess.DEVNULL).returncode==0:return c
    return'libx264'
def ears():   # Python que tem o Earshot: o do config, o nosso, ou o que o comando `earshot` da pessoa ja usa
    L=[le().get('earshot')];w=acha('earshot')   # o nosso so entra no config depois de provar que ouve
    if w:
        try:
            import re;x=pathlib.Path(w).read_text('utf-8',errors='ignore');L+=[m.replace('$HOME',str(pathlib.Path.home())).replace('%USERPROFILE%',str(pathlib.Path.home())) for m in re.findall(r'"?([^"\s]*python(?:\.exe)?)"?',x)]
        except OSError:pass
        L.append(pathlib.Path(w).parent/('python.exe' if SO=='Windows' else 'python'))
    return next((str(p) for p in L if p and pathlib.Path(p).exists() and not tem(str(p),['earshot','transformers'])),None)
falta=[]
def item(nome,ok,como,peso=''):print(('ok     ' if ok else 'FALTA  ')+nome+('' if ok else f'  ({peso})' if peso else ''));ok or falta.append((nome,como))
WG=lambda i:['winget','install','--id',i,'-e','--accept-source-agreements','--accept-package-agreements'];sis=lambda w,b:WG(w) if SO=='Windows' else ['brew','install',*b] if SO=='Darwin' else None
print('Pasta de apoio:',CASA)
item('Node.js',acha('node'),sis('OpenJS.NodeJS.LTS',['node']),'30 MB')
item('ffmpeg',acha('ffmpeg') and acha('ffprobe'),sis('Gyan.FFmpeg',['ffmpeg']),'100 MB')
item('Google Chrome',chrome(),sis('Google.Chrome',['--cask','google-chrome']),'120 MB')
ver=lambda n:json.loads((CASA/'node_modules'/n/'package.json').read_text('utf-8'))['version'] if (CASA/'node_modules'/n/'package.json').exists() else None
item('Three.js e esbuild',all(ver(n)==v for n,v in NPM.items()),'npm','40 MB')
py=le().get('python') or sys.executable;py=py if os.path.exists(py) else sys.executable
mods=dict(PY,**({} if '--sem-voz' in A else {'demucs':'demucs'}),**({'whisper':'openai-whisper'} if '--whisper' in A else {}));fm=tem(py,mods)
item('Python: '+', '.join(mods),not fm,'pip',('falta '+', '.join(fm)+'; o separador de voz com placa NVIDIA passa de 2 GB') if fm else '')
if '--higgsfield' in A:item('Higgsfield CLI',acha('higgsfield'),['npm','install','-g','@higgsfield/cli'],'pequeno')
if '--earshot' in A:item('Earshot (som local)',ears(),'earshot','programa 1 GB + modelos de escuta 1,1 GB')
if '--claude-mem' in A:item('claude-mem (memoria)',(pathlib.Path.home()/'.claude-mem').exists(),['npx','-y','claude-mem','install','--setup','browser','--provider','claude'],'80 MB')
ag=[f.name for f in sorted((pathlib.Path(__file__).resolve().parent.parent/'agentes').glob('gianvtypo-*.md')) if not (d:=pathlib.Path.home()/'.claude/agents'/f.name).exists() or d.read_text('utf-8')!=f.read_text('utf-8')];item('Agentes da equipe (6)',not ag,'agentes')
g=cuda();print('placa NVIDIA:',g or 'nao achei (a separacao de voz roda na CPU, mais lenta)')
if falta and not FAZ:print('\nPra instalar: python',pathlib.Path(__file__).name,'--instalar',*sorted(A));sys.exit(1)
ruim=[]
for nome,como in falta:
    print('\nInstalando',nome)
    if como is None:ruim.append(nome+': instale pelo gerenciador do seu Linux (apt/dnf), precisa de senha');continue
    if como=='agentes':continue
    if como=='npm':
        npm=acha('npm')
        if not npm:ruim.append('Three.js: abra um terminal novo (o Node acabou de entrar) e rode de novo');continue
        CASA.mkdir(parents=True,exist_ok=True);(CASA/'package.json').exists() or (CASA/'package.json').write_text('{"private":true}')
        ok=roda([npm,'install','--no-fund','--no-audit','--save-exact',*[f'{n}@{v}' for n,v in NPM.items()]],cwd=CASA)
    elif como=='earshot':
        git=acha('git');r=CASA/'earshot';v=CASA/'earshot-venv';vp=v/('Scripts/python.exe' if SO=='Windows' else 'bin/python')
        if not git and not r.exists():ruim.append('Earshot: falta o git ('+('winget install Git.Git' if SO=='Windows' else 'instale o git')+')');continue
        ok=(r.exists() or roda([git,'clone','--depth','1','https://github.com/Leonxlnx/earshot',r])) and (vp.exists() or roda([sys.executable,'-m','venv',v])) and roda([vp,'-m','pip','install','-q','torch','--index-url','https://download.pytorch.org/whl/cpu']) and roda([vp,'-m','pip','install','-q','-e',f'{r}[listen,measure,images]'])
        if ok:print('  modelo de escuta (uma vez so)',flush=True);ok=roda([vp,'-c','from earshot import vocab;vocab.get();print("escuta funcionando")'])   # baixa o modelo e prova que ouve; o `doctor` sai com sucesso mesmo quando falta peca
        if ok:grava(earshot=str(vp))
        else:ruim.append('Earshot: o programa entrou, falta o modelo de escuta. Se apareceu "429", o site dos modelos limitou os downloads: espere uns 10 minutos e rode de novo, ele continua de onde parou');continue
    elif como=='pip':   # Python separado que enxerga o que a pessoa ja tem: nada dela e trocado
        v=CASA/'venv';vp=v/('Scripts/python.exe' if SO=='Windows' else 'bin/python')
        ok=vp.exists() or roda([sys.executable,'-m','venv','--system-site-packages',v]);fm=tem(vp,mods) if ok else fm
        if ok and 'demucs' in fm and g and tem(vp,['torch']):ok=roda([vp,'-m','pip','install','-q','torch','torchaudio','--index-url','https://download.pytorch.org/whl/cu124'])
        if ok and fm:ok=roda([vp,'-m','pip','install','-q',*[mods[m] for m in fm]])
        if ok:grava(python=str(vp));py=str(vp);print('  Python da skill:',vp)
    else:
        if not acha(como[0]):ruim.append(f'{nome}: falta o {como[0]}');continue
        ok=roda([acha(como[0]),*como[1:]])
    if not ok:ruim.append(nome)
# os agentes da equipe: copiados pro Claude da pessoa (so os nossos, com prefixo proprio; nunca encosta nos dela)
AG=pathlib.Path(__file__).resolve().parent.parent/'agentes';DE=pathlib.Path.home()/'.claude/agents';DE.mkdir(parents=True,exist_ok=True);novos=[]
for f in sorted(AG.glob('gianvtypo-*.md')):
    if not (DE/f.name).exists() or (DE/f.name).read_text('utf-8')!=f.read_text('utf-8'):shutil.copy(f,DE/f.name);novos.append(f.stem)
if novos:print('agentes instalados:',', '.join(novos),'(aparecem na proxima sessao; nesta, use o texto do arquivo como pedido de um agente comum)')
if acha('ffmpeg'):c=codificador();grava(codificador=c);print('codificador de video:',c,'' if c!='libx264' else '(sem placa compativel: a exportacao vai na CPU)')
if not le().get('python'):grava(python=py)
if '--earshot' in A and ears():grava(earshot=ears())
if ruim:print('\nNAO DEU:',*['\n - '+r for r in ruim]);sys.exit(1)
print('\nTUDO PRONTO. Use este Python nos scripts:',le()['python'])
