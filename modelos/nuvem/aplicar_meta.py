import json, sys
p=sys.argv[1]; r=json.load(open(f'{p}/roteiro.json')); m=json.load(open(f'{p}/meta.json'))
r.update(m); json.dump(r,open(f'{p}/roteiro.json','w'),ensure_ascii=False,indent=1); print('meta ok',p)
