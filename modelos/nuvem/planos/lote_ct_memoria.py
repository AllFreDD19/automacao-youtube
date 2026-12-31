"""Desenhos do short em cartoon do vídeo 5 (lista de Roediger & McDermott, 1995). Imprime o lote.json"""
import json
S="Stylized 2D cartoon animation frame, bold tapered outlines, exaggerated expressive faces, rubbery shapes, rich painted background, cinematic dark teal and orange lighting. "
N=" No text, no speech bubbles, no lettering, no logos, no numbers."
T="a fluffy white sheep with a grey face, huge round eyes, a blue striped nightcap and blue striped pajamas"
R="a tiny pink brain creature with thin arms and legs, a purple cape and a sneaky grin"
L=[]
def a(n,p,ref=None,e=.5):L.append(dict(saida=f"arte/{n}.png",w=1344,h=768,seed=31,prompt=p+N,**({'refs':[f'arte/{ref}.png'],'ref_escala':e} if ref else {})))
a('cama',S+f"Cozy dark bedroom at night with a big moon in the window: {T} sits wide awake in a big wooden bed and hugs an orange blanket, tired red eyes. One single sheep.")
a('escuta',S+f"Close-up of {T}, listens with total concentration, one ear stretched very long toward the viewer, orange light from the side. One single sheep.")
a('ladrao',S+f"Inside a dark cartoon library of glowing jars, {R} tiptoes on a ladder and secretly puts one extra glowing golden jar on a shelf full of teal jars. One single creature.")
a('choque',S+f"Extreme shock: {T}, jaw falls to the floor, eyes pop out, wool stands on end like lightning, dark purple background with orange flash. One single sheep.")
a('prova',S+f"Dark classroom: {T} sits at a small school desk and writes on blank paper with a pencil, tongue sticking out, very sure of itself. One single sheep.")
a('album',S+f"Dark attic: {T} opens a big old photo album with completely blank glowing pages, worried look, floating empty photos all around. One single sheep.")
if __name__=="__main__":print(json.dumps(L,indent=1))
