import json, os, sys
p=sys.argv[1]; r=json.load(open(f'{p}/roteiro.json')); m=json.load(open(f'{p}/meta.json'))
# Impérios: as fontes ficam em fontes.json (CLAUDE.md); sem copiar, a descrição saía sem "Fuentes" (Cleopatra, 2026-12-20)
if not m.get('fontes') and os.path.exists(f'{p}/fontes.json'):
    m['fontes']=json.load(open(f'{p}/fontes.json'))
r.update(m); json.dump(r,open(f'{p}/roteiro.json','w'),ensure_ascii=False,indent=1); print('meta ok',p, '(fontes: %d)' % len(r.get('fontes') or []))
