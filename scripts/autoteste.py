"""Teste de ponta a ponta da skill, sem musica de ninguem: cria uma peca numa pasta temporaria com uma batida feita em codigo, corta, mede, mixa, renderiza a cena de exemplo com som e confere. ~1 min.
uso: python scripts/autoteste.py [--fica]   (--fica nao apaga a pasta no fim)"""
import json,os,pathlib,shutil,subprocess,sys,tempfile;import numpy as np,soundfile as sf
sys.stdout.reconfigure(encoding='utf-8',line_buffering=True);S=pathlib.Path(__file__).resolve().parent;T=pathlib.Path(tempfile.mkdtemp(prefix='gianvtypo-'));SR=48000;R=np.random.default_rng(1);y=np.zeros((20*SR,2))
def bate(t,x):i=int(t*SR);n=min(len(x),len(y)-i);y[i:i+n]+=x[:n,None]
e=lambda d,q:np.exp(-np.arange(int(d*SR))/SR/q)
for k in range(38):   # 120 BPM: bumbo nos tempos, caixa no 2 e 4, chimbal nas colcheias
    t=.5+k*.5;x=np.arange(int(.4*SR))/SR;bate(t,.7*np.sin(2*np.pi*(55*x+4*(1-np.exp(-x*40))))*e(.4,.12));k%2 and bate(t,.3*R.standard_normal(int(.2*SR))*e(.2,.04));[bate(t+q,.12*np.diff(R.standard_normal(int(.05*SR)+1))*e(.05,.01)) for q in(0,.25)]
x=np.arange(len(y))/SR;y+=(.10*sum(np.sin(2*np.pi*f*x+i) for i,f in enumerate((110,220,277.2,329.6,440)))*(.75+.25*np.sin(2*np.pi*x/2)))[:,None]   # cama, pra nao ser so estalo
sf.write(T/'batida.wav',y*.6,SR);P=pathlib.Path(subprocess.run([sys.executable,str(S/'nova.py'),'Autoteste','Skill','--em',str(T),'--musica',str(T/'batida.wav')],capture_output=True,text=True,encoding='utf-8',check=True).stdout.strip())
for n,(q,d) in dict(pancada=(.25,1.2),laje=(.3,1.4),reverso=(-.25,1.),mergulho=(.12,.5),sobe=(-.3,1.),volta=(-.3,1.),bloco=(.02,.3),domino=(.008,.1)).items():   # efeitos de mentira, so pra testar a mix
    k=np.arange(int(d*SR))/SR;y_=(R.standard_normal(len(k))*np.exp(-(k if q>0 else d-k)/abs(q)))[:,None].repeat(2,1)*.2;[sf.write(P/f'sons/{n}_{v}.wav',y_,SR) for v in(1,2)]
def roda(*c):
    r=subprocess.run([sys.executable,*[f'scripts/{c[0]}'],*c[1:]],cwd=P,env={**os.environ,'SEM_JANELA':'1'},capture_output=True,text=True,encoding='utf-8',errors='replace');o=r.stdout+r.stderr;assert r.returncode==0,f'{c[0]} falhou:\n{o[-1500:]}';print('ok',*c);return o
roda('preparar.py');n=sf.info(P/'musica/musica.wav').frames;sf.write(P/'prep/voz.wav',np.zeros((n,2)),SR);o=roda('blocos.py','2','8','14');assert abs(json.loads((P/'peca.json').read_text('utf-8'))['bpm']-120)<.05,o
ini=float(o.split('inicio ')[1].split()[0]);o=roda('corte.py',f'{ini}','6','120');assert 'LACO OK' in o,o
roda('batidas.py');roda('mix.py');o=roda('render.py','previa','v1','4');print('   ',[l for l in o.splitlines() if 'placa' in l]);assert 'TUDO OK' in o,o
o=roda('critica.py','saida/v1.mp4');assert 'saltos fora de pancada (tempo, diferenca, normal ali): nenhum' in o and 'parados: nenhum' in o and 'isolados: nenhum' in o,o
print('TUDO CERTO:',P/'saida/v1.mp4' if '--fica' in sys.argv else 'motor, scripts, som e conferencia funcionando');'--fica' in sys.argv or shutil.rmtree(T,ignore_errors=True)
