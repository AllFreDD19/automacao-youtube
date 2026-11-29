"""Gera só os arquivos das animações (não grava roteiro.json). Uso: so_imagens.py <pasta> [rev]"""
import json, sys, os
from pathlib import Path
sys.path.insert(0, '/home/user/automacao-youtube'); os.chdir('/home/user/automacao-youtube')
from automacao import animacao
p = Path(sys.argv[1]); r = json.load(open(p / 'roteiro.json'))
cenas = [c for c in r['cenas'] if c.get('visual') == 'animacao']
if len(sys.argv) > 2: cenas = cenas[::-1]
for c in cenas:
    d = p / 'visuais' / f"cena_{c['id']:03d}.jpg"
    if d.exists(): continue
    d.parent.mkdir(exist_ok=True)
    print(c['id'], bool(animacao.gerar_imagem(c['prompt_animacao'], d, semente=c['id'], paleta=r.get('paleta_animacao'))), flush=True)
