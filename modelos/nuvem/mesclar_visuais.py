"""Depois de realinhar (doc_voz alinhar), devolve às cenas os campos visuais guardados num roteiro anterior,
casando pelo id. Uso: mesclar_visuais.py <pasta> <roteiro_anterior.json>"""
import json, sys
P, ant = sys.argv[1], sys.argv[2]
r = json.load(open(f'{P}/roteiro.json')); a = {c['id']: c for c in json.load(open(ant))['cenas']}
manter = ('narracao', 'duracao', 'tempos', 'audio', 'id', 'secao', 'capitulo')
n = 0
for c in r['cenas']:
    v = a.get(c['id'])
    if not v: continue
    for k, val in v.items():
        if k not in manter: c[k] = val
    n += 1
json.dump(r, open(f'{P}/roteiro.json', 'w'), ensure_ascii=False, indent=1)
print(P, 'visuais devolvidos a', n, 'de', len(r['cenas']), 'cenas')
