"""Desenhos do short em cartoon do vídeo 2 (a bateria da força de vontade; Hagger 2016). Imprime o lote.json"""
import json
S="Stylized 2D cartoon animation frame, bold tapered outlines, exaggerated expressive faces with big eyes, rubbery shapes, rich painted background, cinematic dark teal and orange lighting. "
N=" No text, no speech bubbles, no lettering, no logos, no numbers."
T="a very tall skinny young man with a long nose, dark brown skin, a round lime green beanie and a purple striped sweater, carrying a big glass battery strapped on his back like a backpack"
L=[]
def a(n,p,ref=None,e=.5):L.append(dict(saida=f"arte/{n}.png",w=1344,h=768,seed=31,prompt=p+N,**({'refs':[f'arte/{ref}.png'],'ref_escala':e} if ref else {})))
a('cheia',S+f"{T}; the battery is full of bright green glowing energy. He stands proudly in a kitchen at night, chest out, one palm raised to refuse a gigantic delicious chocolate cake on the table. Exactly two arms.")
a('gasta',S+f"{T}; the battery is now half empty with orange energy. He sits at an office desk sweating, pushing a huge boulder-sized pile of paper with both hands, teeth clenched. Exactly two arms.",'cheia')
a('vazia',S+f"{T}; the battery is empty and dark, with one tiny red spark at the bottom. He lies melted over the kitchen table like jelly, stuffing the giant chocolate cake into his mouth, cheeks full, guilty eyes. Exactly two arms.",'cheia')
a('cientistas',S+"Wide shot of a gigantic round dark laboratory hall seen from above: a big ring of many funny different scientists in white coats, women and men of all ages, each one at an identical small table with an identical glass battery, all leaning in with magnifying glasses at the same time, warm orange lamps.")
a('zero',S+"A funny old scientist with wild white hair and thick round glasses holds a huge magnifying glass over an empty laboratory table, one enormous eye visible through the lens, puzzled face, only a tiny puff of dust on the table. Dark laboratory. Exactly two arms.")
a('surpresa',S+f"{T}; the glass battery on his back is cracked open and completely hollow, a small moth flies out of it. He looks over his shoulder at it with huge shocked eyes and dropped jaw. Exactly two arms.",'cheia')
if __name__=="__main__":print(json.dumps(L,indent=1))
