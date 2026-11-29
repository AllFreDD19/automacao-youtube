"""Troca cenas de foto por animação. Uso: virar_anim.py <pasta> '<json {id: [prompt, efeito]}>'"""
import json, sys
p=sys.argv[1]; d=json.loads(sys.argv[2]); r=json.load(open(p+'/roteiro.json'))
for c in r['cenas']:
    if str(c['id']) in d:
        pr,ef=d[str(c['id'])]
        for k in ('busca_wiki','busca_stock','busca_segura','visual_arquivo','visual_tipo','credito'): c.pop(k,None)
        c.update(visual='animacao',prompt_animacao=pr,efeito=ef)
json.dump(r,open(p+'/roteiro.json','w'),ensure_ascii=False,indent=1); print(p,'virou animação:',len(d))
