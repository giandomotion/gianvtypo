"""Efeitos sonoros, no lugar que a PESSOA escolheu (a skill pergunta antes). Pedidos em sons/pedidos.json: {"nome": ["descricao em ingles do objeto e do gesto, single, close, no music", segundos]}.
  No earshot, um terceiro item opcional manda na escolha: a familia ("impact", "whoosh", "riser", "metal", "brilho", "tecido", "queda", "digital", "gota") ou o som exato do banco ("impact/deep").
  python scripts/sons.py elevenlabs [nome ...]   gera na assinatura dela (precisa de ELEVENLABS_API_KEY; gasta credito: diga antes quantos sons sao)
  python scripts/sons.py earshot [nome ...]      sem assinatura e sem internet: banco do Earshot (sons feitos em codigo), escolhido por escuta: compara cada pedido com o banco inteiro e pega os 2 mais parecidos
  python scripts/sons.py ouvir                   confere com o Earshot se cada som em sons/ parece com o que foi pedido
Sai sons/<nome>_1.wav e sons/<nome>_2.wav. A nota z do Earshot: 3 ou mais = parecido; menos = conferir ou trocar (ver referencias/som.md da skill)."""
from peca import *;import concurrent.futures as cf,shutil,urllib.request
modo,*a=sys.argv[1:] or['ajuda'];J=RAIZ/'sons/pedidos.json';S=json.loads(J.read_text('utf-8')) if J.exists() else {};nomes=a or list(S)
def ears():   # o Python que tem o Earshot
    p=CFG.get('earshot')
    if p and pathlib.Path(p).exists():return p
    sys.exit('Falta o Earshot. Rode: python instalar.py --earshot --instalar')
# roda dentro do Python do Earshot: monta o banco uma vez (~/.gianvtypo/banco-earshot) e escolhe por escuta. Os modelos carregam 1 vez so
DENTRO=r'''
import json,sys,pathlib,soundfile as sf
sys.stdout.reconfigure(encoding='utf-8',line_buffering=True)
from earshot import api;from earshot.forge import bank
B=pathlib.Path(sys.argv[1]);O=pathlib.Path(sys.argv[2]);Q=json.loads(sys.argv[3]);modo=sys.argv[4]
if modo=='ouvir':
    for n,q in Q.items():
        d=q[0]
        for f in sorted(O.glob(n+'_?.wav')):r=api.match(str(f),d);r=r[0] if isinstance(r,list) else r;z=r.get('z');z=r.get('match',{}).get('z') if z is None else z;print(f'{f.stem:18s} z {z:+.1f}',r.get('verdict',''))
    sys.exit()
FORA=('click','pro_click','hover_tick','pro_hover_tick','notify','pro_notify','typing_key','typing_run','pro_typing_key','pro_typing_run','ui_pop','pro_pop','pro_pop_in','pop')   # som de interface: nao serve pra objeto grande
ids=[i for i in bank.ids() if i.split('/')[0] not in FORA];B.mkdir(parents=True,exist_ok=True);novo=[i for i in ids if not (B/(i.replace('/','__')+'.wav')).exists()]
if novo:print('montando o banco local:',len(novo),'sons (uma vez so)')
for i in novo:
    y,_=bank.render(i,checks=False);sf.write(B/(i.replace('/','__')+'.wav'),y,48000,subtype='PCM_24')
# a escuta sozinha erra o gesto (deu sopro de veludo pra bloco de concreto): primeiro a familia, depois a semelhanca dentro dela
FAM={'riser':('riser|swell|reversed|rising|build','riser pro_riser reverse_swell'),'impact':('slam|impact|boom|thud|punch|crash|stomp|heavy hit|explo','impact pro_impact cut_hit sub_drop pro_sub_drop'),'queda':('falling|descending|power down|sinking','downlifter'),'whoosh':('whoosh|swish|passing|pass by|gust|wind|flying','whoosh_fast whoosh_big pro_whoosh_big swish swipe pro_zip'),'tecido':('cloth|fabric|satin|silk|paper|curtain|flag','swipe swish whoosh_fast'),'metal':('metal|latch|clank|lock|switch|click|clack|mechan|wood|knock|tap','toggle shutter knock tap pro_tap fit/snap fit/tick fit/hit fit/click fit/land.light'),'brilho':('shimmer|sparkle|bell|chime|glass|crystal|bright','shimmer pro_shimmer mallet logo_sting pro_logo_sting fit/bell pluck'),'digital':('glitch|digital|electric|buzz|static|data','glitch pro_glitch'),'gota':('drip|drop of|water|liquid|bubble','drip')}
import re
def familia(q):
    if len(q)>2:return q[2],(FAM[q[2]][1].split() if q[2] in FAM else [q[2]])
    c=[(m.start(),k) for k,(p,_) in FAM.items() for m in[re.search(r'\b(?:'+p+')',q[0].lower())] if m]
    return (min(c)[1],FAM[min(c)[1]][1].split()) if c else ('banco todo',[''])
fraco=[]
for n,q in Q.items():
    d,s=q[0],q[1];fa,cat=familia(q);F=[str(B/(i.replace('/','__')+'.wav')) for i in ids if any(i==k or i.startswith(k+'/') or not k for k in cat)]
    if not F:print(n,'familia ou som desconhecido:',fa);fraco.append(n);continue
    r=api.rank(F,d,top=6);L=r if isinstance(r,list) else r.get('results') or r.get('files') or r.get('ranked');k=0;txt=[]
    for x in L:
        if k==2:break
        f=pathlib.Path(x.get('path') or x.get('file'));i=f.stem.replace('__','/');z=x.get('z') if x.get('z') is not None else x.get('match',{}).get('z');dur=sf.info(str(f)).duration
        try:y=bank.render(i,dur=float(s),checks=False)[0] if any(w in i for w in('whoosh','riser','swell','fall','sink','tape')) and abs(dur-s)>.15 else sf.read(str(f))[0]
        except Exception:y=sf.read(str(f))[0]
        k+=1;sf.write(O/f'{n}_{k}.wav',y,48000,subtype='PCM_24');txt.append(f'{i} (z {z:+.1f})');k==1 and (z<3 or not cat[0]) and fraco.append(n)
    if k==1:   # um som so (id exato): a segunda versao e outra tomada do mesmo som
        try:sf.write(O/f'{n}_2.wav',bank.render(i,seed=int(bank.get(i)['seed'])+7,checks=False)[0],48000,subtype='PCM_24')
        except Exception:sf.write(O/f'{n}_2.wav',sf.read(str(O/f'{n}_1.wav'))[0],48000,subtype='PCM_24')
    print(f'{n:14s}',f'[{fa}]',' | '.join(txt))
if fraco:print('\nCONFERIR (nota baixa ou gesto que o banco nao tem):',' '.join(fraco))
'''
def chama(m,Q):return subprocess.run([ears(),'-c',DENTRO,str(CASA/'banco-earshot'),str(RAIZ/'sons'),json.dumps(Q),m],env={**os.environ,'EARSHOT_THREADS':os.environ.get('EARSHOT_THREADS','3')}).returncode
def eleven(n,v,k):
    txt,d=S[n][:2];r=urllib.request.Request('https://api.elevenlabs.io/v1/sound-generation',method='POST',data=json.dumps({'text':txt,'duration_seconds':d,'prompt_influence':.55}).encode(),headers={'xi-api-key':k,'Content-Type':'application/json'})
    try:b=urllib.request.urlopen(r,timeout=180).read()
    except Exception as e:return f'ERRO {n}_{v} {e}'
    m=RAIZ/f'sons/{n}_{v}.mp3';m.write_bytes(b);subprocess.run(['ffmpeg','-v','error','-y','-i',str(m),'-af',('' if d>=4 else 'silenceremove=start_periods=1:start_threshold=-50dB,')+'aresample=48000','-ac','2',str(m.with_suffix('.wav'))],check=True);m.unlink();return f'ok {n}_{v}'
if modo=='elevenlabs':
    k=chave('ELEVENLABS_API_KEY');assert k,'Falta ELEVENLABS_API_KEY no ambiente ou num .env. Se a pessoa nao tem assinatura: python scripts/sons.py earshot'
    with cf.ThreadPoolExecutor(4) as ex:
        for r in ex.map(lambda q:eleven(*q,k),[(n,v) for n in nomes for v in(1,2)]):print(r)
elif modo in('earshot','ouvir'):assert S,'escreva sons/pedidos.json';sys.exit(chama(modo,{n:S[n] for n in nomes}))
else:print(__doc__)
