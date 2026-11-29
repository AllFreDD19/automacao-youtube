"""Junta cenas curtas do Disciple (<150 car., mesma seção, total <300). Uso: juntar_dis.py <pasta>"""
import json, sys
P=sys.argv[1]+'/roteiro.json'; r=json.load(open(P)); out=[]
for c in r['cenas']:
    if out and out[-1]['secao']==c['secao'] and len(out[-1]['narracao'])<150 and len(out[-1]['narracao'])+len(c['narracao'])<300:
        out[-1]['narracao']+=' '+c['narracao']
    else: out.append(dict(c))
for i,c in enumerate(out,1): c['id']=i
r['cenas']=out; json.dump(r,open(P,'w'),ensure_ascii=False,indent=1); print(len(out),'cenas')
