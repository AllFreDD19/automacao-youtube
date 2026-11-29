"""Marca no roteiro.json as animações já geradas (visuais/cena_XXX.jpg). Uso: registrar.py <pasta>"""
import json, sys
from pathlib import Path
p=Path(sys.argv[1]); r=json.load(open(p/'roteiro.json')); n=0; falta=[]
for c in r['cenas']:
    if c.get('visual')!='animacao' or c.get('visual_arquivo'): continue
    f=p/'visuais'/f"cena_{c['id']:03d}.jpg"
    if f.exists(): c.update(visual_arquivo=str(f.relative_to(p)),visual_tipo='animacao',paleta=r.get('paleta_animacao')); n+=1
    else: falta.append(c['id'])
json.dump(r,open(p/'roteiro.json','w'),ensure_ascii=False,indent=1); print(p,'registradas',n,'faltam',falta)
