"""Desenhos do short em cartoon do vídeo 3 (estilos de aprendizagem; Pashler 2008). Imprime o lote.json"""
import json
S="Stylized 2D cartoon animation frame, bold tapered outlines, exaggerated expressive faces, rubbery shapes, rich painted background, cinematic dark teal and orange lighting. "
N=" No text, no speech bubbles, no lettering, no logos, no numbers."
T="a short round young woman with a huge pink curly afro-puff hairdo, freckles, light brown skin, a yellow raincoat and red rubber boots"
L=[]
def a(n,p,ref=None,e=.5):L.append(dict(saida=f"arte/{n}.png",w=1344,h=768,seed=31,prompt=p+N,**({'refs':[f'arte/{ref}.png'],'ref_escala':e} if ref else {})))
D=" One single person. Exactly two arms."
a('quiz',S+f"School classroom at dusk: {T} sits at a small desk between three glowing doors in the back wall, orange, teal and violet, she looks at the viewer with a hopeful grin and holds a pencil."+D)
a('olhos',S+f"Art gallery at night: {T}, her two eyes are gigantic like dinner plates and bulge out toward a wall of colorful abstract paintings, amazed open mouth."+D)
a('ouvidos',S+f"Small concert stage with a warm spotlight: {T}, her two ears are gigantic like satellite dishes and catch glowing teal sound waves coming from a golden trumpet that floats in the air, blissful closed eyes."+D)
a('maos',S+f"Messy pottery workshop with warm lamps: {T}, her two hands are gigantic like pillows and squeeze a big lump of wet clay on a spinning wheel, clay splashes everywhere, tongue sticking out."+D)
a('teste',S+"Dark laboratory: a very tall thin old scientist woman with a grey bun and a white lab coat pulls down a big lever on a strange sorting machine with three glass tubes, orange, teal and violet, suspicious raised eyebrow. One single person. Exactly two arms.")
a('igual',S+f"Dark game-show stage: three identical glass jars stand on three pedestals, orange, teal and violet, all three filled to exactly the same height with glowing golden marbles; {T} stands beside them and shrugs with both palms up, confused face, eyes of normal size."+D)
if __name__=="__main__":print(json.dumps(L,indent=1))
