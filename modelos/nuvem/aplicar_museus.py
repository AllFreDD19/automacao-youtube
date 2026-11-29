"""aplicar_museus.py <pasta> <museus.json> <ids separados por vírgula>"""
import json, sys
p, mj, ids = sys.argv[1], json.load(open(sys.argv[2])), sys.argv[3].split(',')
r = json.load(open(p + '/roteiro.json'))
for c in r['cenas']:
    if str(c['id']) in ids:
        for k in ('prompt_animacao','efeito','paleta','busca_wiki','busca_stock','busca_segura'): c.pop(k, None)
        c.update(visual='stock', visual_arquivo=f"visuais/cena_{c['id']:03d}_m.jpg", visual_tipo='imagem', credito=mj[str(c['id'])])
json.dump(r, open(p + '/roteiro.json', 'w'), ensure_ascii=False, indent=1); print('ok', p, ids)
