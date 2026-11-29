"""Aplica trocas: aplicar_trocas.py <pasta> [anims.json] [wiki.json]  (+ COPIAR='destino:origem,...')"""
import json, sys, os
p=sys.argv[1]; r=json.load(open(f'{p}/roteiro.json')); C={c['id']:c for c in r['cenas']}
def limpa(c):
    for k in ('credito','nota','chave','visual_reaproveitado','visual_extra','visual_extra_tipo','credito_extra','nota_extra','chave_extra','prompt_animacao','efeito','paleta'): c.pop(k,None)
for arq in sys.argv[2:]:
    d=json.load(open(arq))
    for i,v in d.items():
        c=C[int(i)]; limpa(c)
        if isinstance(v,list):
            c.update(visual='animacao',prompt_animacao=v[0],efeito=v[1],visual_arquivo=v[2],visual_tipo='animacao',paleta=r.get('paleta_animacao'))
        else:
            c.update(visual='stock',visual_arquivo=f"visuais/cena_{int(i):03d}_w.jpg",visual_tipo='imagem',credito=v)
for par in filter(None, os.environ.get('COPIAR','').split(',')):
    a,b=map(int,par.split(':')); c=C[a]; o=C[b]; limpa(c)
    for k in ('visual','visual_arquivo','visual_tipo','credito','prompt_animacao','efeito','paleta'):
        if k in o: c[k]=o[k]
    c['visual_reaproveitado']=True
json.dump(r,open(f'{p}/roteiro.json','w'),ensure_ascii=False,indent=1); print('ok', p)
