"""Cria a pasta de uma peca nova, com motor, scripts e modelos. Roda de dentro da skill.
uso: python nova.py "Nome da musica" "Artista" [--em pasta] [--musica arquivo] [--tags "#a #b"]"""
import argparse,datetime,json,pathlib,re,shutil,sys,unicodedata
sys.stdout.reconfigure(encoding='utf-8');S=pathlib.Path(__file__).resolve().parent.parent;a=argparse.ArgumentParser();a.add_argument('titulo');a.add_argument('artista');a.add_argument('--em');a.add_argument('--musica');a.add_argument('--tags',default='');a=a.parse_args()
slug=re.sub(r'[^a-z0-9]+','-',unicodedata.normalize('NFKD',a.titulo.lower()).encode('ascii','ignore').decode()).strip('-') or 'peca'
base=pathlib.Path(a.em) if a.em else pathlib.Path('conteudo') if pathlib.Path('conteudo').is_dir() else pathlib.Path('.')
P=(base/f'{datetime.date.today():%Y-%m-%d}-{slug}').resolve()
if P.exists():sys.exit(f'Ja existe: {P}. Escolha outro nome ou trabalhe nela.')
shutil.copytree(S/'motor',P/'motor',ignore=shutil.ignore_patterns('saida*','app-*'))
shutil.copytree(S/'scripts',P/'scripts',ignore=shutil.ignore_patterns('nova.py','instalar.py','autoteste.py','__pycache__'))
for d in('musica','prep','refs','saida','sons','storyboard/quadros','critica','out'):(P/d).mkdir(parents=True,exist_ok=True)
shutil.copy(S/'modelos/plano.md',P/'plano.md');shutil.copy(S/'modelos/BRIEF.md',P/'motor/BRIEF.md');shutil.copy(S/'modelos/BRIEF-correcao.md',P/'motor/BRIEF-correcao.md');shutil.copy(S/'modelos/quadros.json',P/'storyboard/quadros.json');shutil.copy(S/'modelos/pedidos.json',P/'sons/pedidos.json')
for f in(P/'plano.md',P/'motor/BRIEF.md'):f.write_text(f.read_text('utf-8').replace('{{TITULO}}',a.titulo).replace('{{ARTISTA}}',a.artista),'utf-8')
try:cfg=json.loads((pathlib.Path.home()/'.gianvtypo/config.json').read_text('utf-8'))
except Exception:cfg={}
(P/'peca.json').write_text(json.dumps({'slug':slug,'titulo':a.titulo,'artista':a.artista,'arroba':cfg.get('arroba',''),'tags':a.tags,'quadros':332},ensure_ascii=False,indent=1),'utf-8')
if a.musica:shutil.copy(a.musica,P/'musica'/('original'+pathlib.Path(a.musica).suffix))
print(P)
