import json, sys
from PIL import Image, ImageDraw
P=sys.argv[1]; r=json.load(open(f'{P}/roteiro.json')); cs=[c for c in r['cenas'] if int(sys.argv[3]) <= int(c['id']) <= int(sys.argv[4])]  # ids de/até, inclusive (antes pulava a 1a cena de cada folha)
W=Image.new('RGB',(10*240,((len(cs)+9)//10)*150),'black'); d=ImageDraw.Draw(W)
for i,c in enumerate(cs):
    f=f"{P}/{c.get('visual_arquivo','')}"
    try: im=Image.open(f).convert('RGB').resize((236,133))
    except Exception: im=Image.new('RGB',(236,133),'red')
    x,y=(i%10)*240,(i//10)*150; W.paste(im,(x,y)); d.text((x+3,y+135),str(c['id']),fill='yellow')
W.save(sys.argv[2])
