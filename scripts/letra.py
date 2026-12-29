"""Tempo de cada palavra, conferido na VOZ ISOLADA. uso: python scripts/letra.py   (precisa de saida/musica.wav e saida/voz.wav)
Transcreve a musica E a voz sozinha, compara palavra a palavra e mede o ataque na voz. A transcricao da musica inteira ja adiantou uma palavra em 2 s (grudou um improviso): por isso as duas.
Com chave ELEVENLABS_API_KEY usa o Scribe v2; sem ela, o Whisper local. Sai refs/letra.json. Palavrao sai mascarado na tela e no arquivo de trabalho."""
from peca import *;import difflib,unicodedata,urllib.request,uuid,numpy as np,scipy.signal as ss
RUINS='porra caralh put bucet fod merd piroc pica cu viad fdp pqp vagabund piranh cacet xota xerec rola boquet safad gostos tesao transa sentad bunda rabo cuzao arrombad desgrac nigga fuck shit bitch goz chupa'.split()
def base(w):return re.sub(r'[^a-z0-9]','',''.join(c for c in unicodedata.normalize('NFKD',w.lower()) if not unicodedata.combining(c)))
def mask(w):b=base(w);return w[0]+'***' if any(b==r or (len(r)>=4 and b.startswith(r)) for r in RUINS) else w
def scribe(wav,out,k):
    m=str(out)+'.mp3';mp3(wav,m);b=uuid.uuid4().hex;p=[f'--{b}\r\nContent-Disposition: form-data; name="{n}"\r\n\r\n{v}\r\n'.encode() for n,v in(('model_id','scribe_v2'),('tag_audio_events','false'),('timestamps_granularity','word'),*((('language_code',C['idioma']),) if C.get('idioma') else ()))]
    p+=[f'--{b}\r\nContent-Disposition: form-data; name="file"; filename="t.mp3"\r\nContent-Type: audio/mpeg\r\n\r\n'.encode()+pathlib.Path(m).read_bytes()+f'\r\n--{b}--\r\n'.encode()];pathlib.Path(m).unlink()
    r=urllib.request.Request('https://api.elevenlabs.io/v1/speech-to-text',method='POST',data=b''.join(p),headers={'xi-api-key':k,'content-type':f'multipart/form-data; boundary={b}'})
    return[dict(t=w['start'],f=w['end'],w=w['text']) for w in json.loads(urllib.request.urlopen(r,timeout=400).read())['words'] if w.get('type')=='word']
def whisper(wav,out,k):
    import whisper as wh,torch;d='cuda' if torch.cuda.is_available() else 'cpu';M=globals().setdefault('_M',wh.load_model(C.get('whisper','small'),device=d));return[dict(t=w['start'],f=w['end'],w=w['word'].strip()) for s in M.transcribe(str(wav),word_timestamps=True,language=(C.get('idioma') or 'pt')[:2])['segments'] for w in s['words']]
def pega(nome):
    f=RAIZ/f'refs/{nome}.json'
    if not f.exists():
        k=chave('ELEVENLABS_API_KEY')
        if not k and CFG.get('sons')=='elevenlabs':sys.exit('A pessoa escolheu ElevenLabs e a chave nao foi achada: ache o .env e grave o caminho em "env" no config.json. Nao trocar pelo Whisper calado.')
        L=(scribe if k else whisper)(f'saida/{nome}.wav',f,k);f.write_text(json.dumps([{**x,'w':mask(x['w'])} for x in L],ensure_ascii=False,indent=0),'utf-8')
    return json.loads(f.read_text('utf-8'))
M,V=pega('musica'),pega('voz');v=le('saida/voz.wav').mean(1);h=SR//100;e=20*np.log10(np.sqrt(np.convolve(v**2,np.ones(2*h)/(2*h),'same')[::h])+1e-9)
sub=np.array([e[k:k+4].mean()-e[max(0,k-9):max(1,k-3)].mean() for k in range(len(e))]);sub[e<np.percentile(e,95)-30]=0;pk,_=ss.find_peaks(sub,height=7,distance=12);sobe=[round(float(k)/100,2) for k in pk]   # ataques: a voz sobe 7 dB ou mais em 50 ms
par={i:j for a,b,n in difflib.SequenceMatcher(None,[base(x['w']) for x in V],[base(x['w']) for x in M],autojunk=False).get_matching_blocks() for i,j in((a+q,b+q) for q in range(n))};S=[];duv=0
for i,x in enumerate(V):
    j=par.get(i);d=M[j]['t']-x['t'] if j is not None else None;q=[]
    if d is None:q.append('so apareceu na voz')
    elif abs(d)>.12:q.append(f'na musica inteira saiu {d:+.2f} s')
    if x['f']-x['t']>.75:q.append(f'dura {x["f"]-x["t"]:.2f} s: improviso grudado ou nota longa')
    if q:q.append('ataques da voz perto: '+' '.join(f'{s:.2f}' for s in sobe if x['t']-2.5<s<x['f']+2.5))
    S.append(dict(t=round(x['t'],2),f=round(x['f'],2),w=mask(x['w']),duvida=q));duv+=bool(q)
usados=set(par.values());so=[(round(x['t'],2),mask(x['w'])) for j,x in enumerate(M) if j not in usados]
(RAIZ/'refs/letra.json').write_text(json.dumps(S,ensure_ascii=False,indent=0),'utf-8');l=[]
for i,x in enumerate(S):
    l.append(f"{x['w']}@{x['t']:.2f}"+(' (?)' if x['duvida'] else ''))
    if i+1==len(S) or S[i+1]['t']-x['f']>.45:print(' '.join(l));l=[]
print(f'\n{len(S)} palavras, {duv} para conferir no ouvido e na onda (saida/voz.wav):')
for x in S:
    if x['duvida']:print(f"  {x['t']:6.2f} {x['w']}: "+' | '.join(x['duvida']))
if so:print('  so na musica inteira:',so[:20])
print('Depois compare as palavras com a letra oficial num site de letras (a transcricao troca palavra; o site tambem erra: a voz decide).')
