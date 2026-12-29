"""O que todo script da peca usa: a pasta dela, o peca.json, a configuracao da pessoa (~/.gianvtypo/config.json) e as chaves."""
import json,os,pathlib,re,subprocess,sys
RAIZ=pathlib.Path(__file__).resolve().parent.parent;os.chdir(RAIZ);sys.stdout.reconfigure(encoding='utf-8',line_buffering=True)
CASA=pathlib.Path(os.environ.get('GIANVTYPO_CASA') or pathlib.Path.home()/'.gianvtypo')
_l=lambda p:json.loads(p.read_text('utf-8')) if p.exists() else {}
C=_l(RAIZ/'peca.json');CFG=_l(CASA/'config.json');SR=48000
def grava(**k):C.update(k);(RAIZ/'peca.json').write_text(json.dumps(C,ensure_ascii=False,indent=1),'utf-8')
def chave(nome):
    """variavel de ambiente ou linha NOME=... de um .env (na peca, nas pastas acima, em ~/.gianvtypo ou no caminho "env" do config.json). Nunca imprime."""
    if os.environ.get(nome):return os.environ[nome]
    for p in[RAIZ,*RAIZ.parents,CASA,*([pathlib.Path(CFG["env"]).expanduser().parent] if CFG.get("env") else [])]:
        try:m=re.search(rf'^\s*(?:export\s+)?{nome}\s*=\s*["\']?([^"\'\s]+)',(p/'.env').read_text('utf-8'),re.M)
        except OSError:continue
        if m:return m.group(1)
def lufs(f):
    s=subprocess.run(['ffmpeg','-hide_banner','-i',str(f),'-af','ebur128=peak=true','-f','null','-'],capture_output=True,text=True,errors='ignore').stderr
    return float(re.findall(r'I:\s+(-?[\d.]+) LUFS',s)[-1]),float(re.findall(r'Peak:\s+(-?[\d.]+)',s)[-1])
def mp3(a,b,k='192k'):subprocess.run(['ffmpeg','-v','error','-y','-i',str(a),'-b:a',k,str(b)],check=True)
def le(f,sr=SR):   # audio estereo em sr
    import soundfile as sf,librosa,numpy as np
    y,r=sf.read(f);y=y if y.ndim>1 else np.stack([y,y],1);return y if r==sr else librosa.resample(y.T,orig_sr=r,target_sr=sr).T
