'''Folha da PISCADA de cada rosto (aberto, meio, fechado): olhar antes do render (2027-01-01). Pálpebra fora do olho = corrigir
<imagem>_vida.json (olhos [x,y,meia-largura]) ou esvaziar "olhos" (perfil, bicho, óculos). Uso: conferir_piscada.py projetos/<pasta> folha.jpg'''
import sys,io;from pathlib import Path
sys.path.insert(0,'.')
from automacao.motion import render as r
from playwright.sync_api import sync_playwright
from PIL import Image
pa=Path(sys.argv[1]);d,sb,tot=r.montar_dados(pa);r.golpes(d['cenas']);vis={}
for i,c in enumerate(d['cenas']):
    for q in (c['params'].get('camadas') or [])+(c['params'].get('quadros') or []):
        for k,v in (('img','vida'),('img2','vida2')):
            if q.get(v) and q[v].get('olhos'): vis.setdefault((Path(q[k]).stem),(i,c['t0']+(c['t1']-c['t0'])*(.35 if k=='img' else .9)))
print(vis);O=[]
with sync_playwright() as p:
    nav,pg=r._abrir(p,d);pg.on('console',lambda m:'ERROR' in m.text and print(m.text[:300]))
    for n,(i,t) in vis.items():
        for w in(0,.55,1):
            pg.evaluate(f'window.PISCA={w};quadro({t})');O.append(Image.open(io.BytesIO(pg.screenshot(type='jpeg',quality=92))))
W=Image.new('RGB',(1920,360*((len(O)+2)//3)))
for j,im in enumerate(O): W.paste(im.resize((640,360),3),(j%3*640,j//3*360))
W.save(''+sys.argv[2]+'',quality=92)
