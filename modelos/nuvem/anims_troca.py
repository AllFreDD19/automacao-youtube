"""Gera animações de troca (cena_XXX_c.jpg). Uso: anims_troca.py <pasta> '<json {cena: [prompt, efeito]}>' <saida.json>"""
import json, sys
sys.path.insert(0,'/home/user/automacao-youtube')
from pathlib import Path
from automacao import animacao
p=Path(sys.argv[1]); N=json.loads(sys.argv[2]); r=json.load(open(p/'roteiro.json')); res={}
for i,(pr,ef) in N.items():
    d=p/'visuais'/f'cena_{int(i):03d}_c.jpg'
    if animacao.gerar_imagem(pr,d,semente=800+int(i),paleta=r.get('paleta_animacao')): res[i]=[pr,ef,str(d.relative_to(p))]; print(i,flush=True)
json.dump(res,open(sys.argv[3],'w'))
print('FIM')
