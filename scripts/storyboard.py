"""Storyboard, no lugar que a PESSOA escolheu (a skill pergunta antes; ver SKILL.md). Pedidos em storyboard/quadros.json: {"estilo": "...", "referencias": ["img.png"], "quadros": {"01": "..."}}.
  python scripts/storyboard.py local 0.5 2.6 5.1      quadros parados do proprio motor, no auge de cada cena (sem custo)
  python scripts/storyboard.py higgsfield --custo     quanto custa, sem gerar nada
  python scripts/storyboard.py higgsfield [01 02]     gera na conta da pessoa (precisa do CLI logado) e anota os ids em storyboard/jobs.json pra apagar depois
  python scripts/storyboard.py prompts                escreve storyboard/prompts.md pra outra assinatura (Magnific, ChatGPT, Gemini, Midjourney...): gere la e salve em storyboard/quadros/01.png
  python scripts/storyboard.py folha                  so remonta a folha storyboard/storyboard.jpg"""
from peca import *;import shutil,threading,urllib.request;from concurrent.futures import ThreadPoolExecutor
S=RAIZ/'storyboard';modo,*a=sys.argv[1:] or['ajuda'];Q=json.loads((S/'quadros.json').read_text('utf-8'));pede=lambda k:' '.join((Q['estilo']+' '+Q['quadros'][k]).split())
def folha():
    from PIL import Image,ImageDraw,ImageFont
    f=sorted((S/'quadros').glob('*.png'))+sorted((S/'quadros').glob('*.jpg'));assert f,'nenhum quadro em storyboard/quadros';c=min(6,len(f));w,h=320,569;s=Image.new('RGB',(w*c,h*-(-len(f)//c)));F=ImageFont.load_default(20)
    for i,p in enumerate(f):s.paste(Image.open(p).convert('RGB').resize((w,h),Image.LANCZOS),(i%c*w,i//c*h));ImageDraw.Draw(s).text((i%c*w+8,i//c*h+6),p.stem,font=F,fill='#ff4',stroke_width=2,stroke_fill='#000')
    s.save(S/'storyboard.jpg',quality=92);print('storyboard/storyboard.jpg,',len(f),'quadros')
if modo=='local':
    assert a,'diga os instantes';env={**os.environ,'SAIDA':'saida-story','LIM':'90'};r=subprocess.run(['node','servidor.mjs','stills',','.join(a),'1','8'],cwd='motor',env=env,capture_output=True,text=True,encoding='utf-8');print(r.stdout[-400:]);assert r.returncode==0
    for i,t in enumerate(a):shutil.copy(f'motor/saida-story/q{float(t):06.3f}.png',S/'quadros'/f'{i+1:02d}-{float(t):05.2f}s.png')
    folha()
elif modo=='higgsfield':
    HF=shutil.which('higgsfield');assert HF,'Falta o CLI: python instalar.py --higgsfield --instalar, e depois a pessoa roda: higgsfield auth login';MOD=Q.get('modelo','nano_banana_3');L=threading.Lock();J=S/'jobs.json'
    def cmd(k,v):
        c=[HF,'generate',v,MOD,'--prompt',pede(k),'--aspect_ratio','9:16','--resolution',Q.get('resolucao','2k')]
        for r in Q.get('refs',{}).get(k,Q.get('referencias',[])):c+=['--image',str(S/r)]
        return c
    n=[x for x in a if x!='--custo'] or list(Q['quadros'])
    if '--custo' in a:r=subprocess.run(cmd(n[0],'cost'),capture_output=True,text=True,encoding='utf-8');print(f'{len(n)} quadros, cada um:',(r.stdout+r.stderr).strip()[:300]);sys.exit()
    def gera(k):
        r=subprocess.run(cmd(k,'create')+['--wait','--wait-timeout','6m','--json'],capture_output=True,text=True,encoding='utf-8')
        try:d=json.loads(r.stdout)
        except Exception:return print(k,'FALHOU',(r.stdout+r.stderr)[-300:])
        for j in d if isinstance(d,list) else[d]:
            with L:g=json.loads(J.read_text()) if J.exists() else[];g.append({'nome':k,'id':j.get('id'),'status':j.get('status')});J.write_text(json.dumps(g,indent=1))
            u=j.get('result_url') or j.get('min_result_url')
            if u:(S/'quadros'/f'{k}.png').write_bytes(urllib.request.urlopen(urllib.request.Request(u,headers={'User-Agent':'Mozilla/5.0'}),timeout=90).read());print(k,'ok')
            else:print(k,'sem imagem',j.get('status'))
    with ThreadPoolExecutor(8) as ex:list(ex.map(gera,n))
    folha()
elif modo=='prompts':(S/'prompts.md').write_text('# Pedidos do storyboard (9:16). Salve cada imagem em storyboard/quadros/<numero>.png\n\n'+'\n\n'.join(f'## {k}\n{pede(k)}' for k in Q['quadros'])+'\n','utf-8');print('storyboard/prompts.md,',len(Q['quadros']),'pedidos')
elif modo=='folha':folha()
else:print(__doc__)
