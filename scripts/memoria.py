"""Memoria da pessoa: procura antes de comecar, guarda o que ela decidir. Tudo em Markdown (abre no Obsidian como um cofre comum).
  python memoria.py procura [palavras]     onde ela ja guarda coisas (claude-mem, Obsidian, memorias do Claude) e o que ha ali sobre tipografia, video, som, marca e gosto
  python memoria.py cria                   cria ~/.gianvtypo/memoria (gosto, correcoes, pecas) quando ela nao tem nenhuma
  python memoria.py anota gosto|correcao|peca "texto"     acrescenta uma linha com a data
  python memoria.py escolha storyboard=local sons=earshot arroba=@perfil     guarda as escolhas dela para a proxima peca (config.json)"""
import datetime,json,os,pathlib,re,subprocess,sys,unicodedata
sys.stdout.reconfigure(encoding='utf-8');H=pathlib.Path.home();CASA=pathlib.Path(os.environ.get('GIANVTYPO_CASA') or H/'.gianvtypo');M=CASA/'memoria';modo,*a=sys.argv[1:] or['ajuda']
ARQ={'gosto':('gosto.md','Gosto e preferências','Estilo, perfil (@), cores, fontes, assinaturas que usa, para onde entrega.'),'correcao':('correcoes.md','Correções','O que ela mandou mudar, nas palavras dela, e a regra que saiu disso.'),'peca':('pecas.md','Peças feitas','Música, artista, dispositivo (o herói e o que ele faz com a letra), paleta, o que ela achou. A próxima não repete.')}
def cria():
    M.mkdir(parents=True,exist_ok=True)
    for f,t,d in ARQ.values():
        if not (M/f).exists():(M/f).write_text(f'# {t}\n\n{d}\n','utf-8')
    if not (M/'MEMORIA.md').exists():(M/'MEMORIA.md').write_text('# Memória da tipografia 3D\n\nLida no começo de toda peça. Uma linha por fato, com data.\n\n'+'\n'.join(f'- [[{f[:-3]}]]: {t}' for f,t,_ in ARQ.values())+'\n','utf-8')
    return M
def cofres():
    b=pathlib.Path(os.environ.get('APPDATA','')) if sys.platform=='win32' else H/'Library/Application Support' if sys.platform=='darwin' else H/'.config'
    try:L=[pathlib.Path(v['path']) for v in json.loads((b/'obsidian/obsidian.json').read_text('utf-8'))['vaults'].values()]
    except Exception:L=[]
    return[p for p in L if p.is_dir()]
if modo=='procura':
    sem=lambda s:unicodedata.normalize('NFKD',s.lower()).encode('ascii','ignore').decode();K=[sem(x) for x in(a or 'tipografia|lyric|reel|letra de musica|storyboard|higgsfield|elevenlabs|earshot|efeito sonoro|paleta|fonte preferida|legenda do post|motion'.split('|'))]
    L=[('memória desta skill',M,sorted(M.glob('*.md')) if M.exists() else[]),('memórias do Claude',H/'.claude/projects',sorted((H/'.claude/projects').glob('*/memory/*.md'))),('instruções do Claude',H/'.claude/CLAUDE.md',[p for p in[H/'.claude/CLAUDE.md',pathlib.Path('CLAUDE.md')] if p.exists()])]
    for c in cofres():
        f=[]
        for r,ds,fs in os.walk(c):   # cofre pode ser enorme: so .md, sem pastas de sistema, ate 6 mil arquivos
            ds[:]=[d for d in ds if not d.startswith('.') and d not in('node_modules','_attachments')];f+=[pathlib.Path(r)/x for x in fs if x.endswith('.md')]
            if len(f)>6000:break
        L.append((f'Obsidian ({c.name})',c,f))
    cm=(H/'.claude-mem').exists();print('claude-mem:',"instalado. Procure com a ferramenta de busca dele (search, depois timeline e get_observations)" if cm else 'não tem');tem=cm
    for nome,onde,fs in L:
        if not fs:print(f'{nome}: não tem');continue
        r=[]
        for p in fs:
            try:x=sem(p.read_text('utf-8',errors='ignore')[:60000])
            except OSError:continue
            n=sum(k in x for k in K);tit=sum(k in sem(p.stem.replace('-',' ')) for k in K)
            if n:r.append((tit*4+n,p))
        r.sort(key=lambda q:-q[0]);tem|=nome!='instruções do Claude';print(f'\n{nome}: {len(fs)} notas em {onde}, {len(r)} falam do assunto. Leia primeiro:')
        for n,p in r[:12]:print('  ',p)
    if not tem:print('\nNENHUMA MEMÓRIA. Crie com: python memoria.py cria  (e ofereça o claude-mem: instalar.py --claude-mem --instalar)')
elif modo=='cria':print(cria())
elif modo=='anota' and len(a)>1 and a[0] in ARQ:
    f=cria()/ARQ[a[0]][0]
    with f.open('a',encoding='utf-8') as h:h.write(f"- {datetime.date.today():%d/%m/%Y}: {' '.join(a[1:]).strip()}\n")
    print('anotado em',f)
elif modo=='escolha' and a and all('=' in x for x in a):
    CASA.mkdir(parents=True,exist_ok=True);f=CASA/'config.json';c=json.loads(f.read_text('utf-8')) if f.exists() else {};c.update(x.split('=',1) for x in a);f.write_text(json.dumps(c,ensure_ascii=False,indent=1),'utf-8');print('guardado:',' '.join(a))
else:print(__doc__)
