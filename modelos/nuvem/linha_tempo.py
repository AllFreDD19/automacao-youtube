"""Mostra o início (s) de cada cena e o começo da fala, para escolher trechos de shorts."""
import json, sys
r = json.load(open(sys.argv[1] + '/roteiro.json'))
t = 0.0
for i, c in enumerate(r['cenas'], 1):
    print(f"{i:3d} {t:7.1f} {c['narracao'][:int(sys.argv[2]) if len(sys.argv) > 2 else 80]}")
    t += float(c.get('duracao') or 0)
print('fim', round(t, 1))
