"""Voz isolada da musica inteira -> prep/voz.wav (so pra MEDIR: a musica do Reel e a original). Usa a placa de video quando tem."""
from peca import *;import soundfile as sf,torch
d='cuda' if torch.cuda.is_available() else 'mps' if getattr(torch.backends,'mps',None) and torch.backends.mps.is_available() else 'cpu';print('separando em',d)
subprocess.run([sys.executable,'-m','demucs','-n','htdemucs','-d',d,'--segment','7','--two-stems','vocals','-o','prep/st','musica/musica.wav'],check=True,stderr=subprocess.DEVNULL,stdout=subprocess.DEVNULL)
v=le('prep/st/htdemucs/musica/vocals.wav');n=sf.info('musica/musica.wav').frames;sf.write('prep/voz.wav',v[:n],SR,subtype='PCM_24');print('prep/voz.wav',round(len(v)/SR,2),'s')
