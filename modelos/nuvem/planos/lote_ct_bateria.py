"""Desenhos do short em cartoon do vídeo 2 (a bateria da força de vontade; Hagger 2016). Imprime o lote.json"""
import json
S="Stylized 2D cartoon animation frame, bold tapered outlines, exaggerated expressive faces with big eyes, rubbery shapes, rich painted background, cinematic dark teal and orange lighting. "
N=" No text, no speech bubbles, no lettering, no logos, no numbers."
T="a very tall skinny young man with a long nose, dark brown skin, a round lime green beanie and a purple striped sweater, carrying a big glass battery strapped on his back like a backpack"
L=[]
def a(n,p,ref=None,e=.5):L.append(dict(saida=f"arte/{n}.png",w=1344,h=768,seed=31,prompt=p+N,**({'refs':[f'arte/{ref}.png'],'ref_escala':e} if ref else {})))
B="One single glass battery, on his back only."
a('cheia',"Same image, same man, same clothes, same kitchen, same chocolate cake, same green battery on his back, but the tall glowing glass tube behind the cake is completely gone: only the dark kitchen wall and window are there. He looks proud, chest out.",'antigo_cheia',1)
a('gasta',S+f"Daytime office with big windows: {T}, filled halfway with orange energy. Seen from the side, full body, he pushes a huge round boulder made of crumpled paper up the office floor with both hands, leaning hard, sweating, teeth clenched. {B} Exactly two arms.")
a('vazia',S+f"Dark living room at night lit by a TV: {T}; the battery is empty and black with one tiny red spark at the bottom. He is slumped on a couch like melted jelly, cheeks stuffed with chocolate cake, holding a half-eaten chocolate cake on his lap, guilty eyes looking at the viewer. {B} Exactly two arms.")
a('cientistas',S+"Wide shot of a gigantic round dark laboratory hall seen from above: a big ring of many funny different scientists in white coats, women and men of all ages, each one at an identical small table with an identical glass battery, all leaning in with magnifying glasses at the same time, warm orange lamps.")
a('zero',S+"A funny old scientist with wild white hair and thick round glasses holds a huge magnifying glass over an empty laboratory table, one enormous eye visible through the lens, puzzled face, only a tiny puff of dust on the table. Dark laboratory. Exactly two arms.")
a('surpresa',S+f"City street in the morning: {T}, the glass battery is broken open, empty, transparent and hollow, and a small moth flies out of it. He twists around to look at it over his shoulder with huge shocked eyes and dropped jaw, hands on his cheeks. {B} Exactly two arms.")
if __name__=="__main__":print(json.dumps(L,indent=1))
