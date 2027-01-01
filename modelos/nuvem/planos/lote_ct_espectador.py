"""Desenhos do short em cartoon do vídeo 6 (sala com fumaça, Latané & Darley 1968). Imprime o lote.json"""
import json
S="Stylized 2D cartoon animation frame, bold tapered outlines, exaggerated expressive faces, rubbery shapes, rich painted background, cinematic dark teal and orange lighting. "
N=" No text, no speech bubbles, no lettering, no logos, no numbers."
A="a tall thin penguin with a red necktie";B="a short round penguin with big round glasses";C="a tiny penguin with a yellow bow tie"
L=[]
def a(n,p,ref=None,e=.5):L.append(dict(saida=f"arte/{n}.png",w=1344,h=768,seed=31,prompt=p+N,**({'refs':[f'arte/{ref}.png'],'ref_escala':e} if ref else {})))
a('sala',S+f"A dull office waiting room: three penguins sit side by side at one long table and write on blank forms with pencils, bored: {A}, {B} and {C}. Thick grey smoke pours out of a vent in the wall behind them. Exactly three penguins.")
a('olha',S+f"Close-up in a smoky office: {A} sweats and looks sideways with huge suspicious eyes at {B}, who keeps writing calmly. Exactly two penguins.",ref='sala')
a('calmo',S+f"Close-up in a smoky office: {B} sits very calm with half-closed eyes and a tiny smile, and peeks sideways at {C} beside him. Exactly two penguins.",ref='sala')
a('grito',S+f"Surreal comedy: {C} sits perfectly calm at a desk with a pencil, and behind him rises his gigantic glowing orange inner self, the same tiny penguin screaming in total panic with its beak wide open, wings up, dark purple background.",ref='sala')
a('fumaca',S+f"The office is almost completely full of thick smoke: three penguins cough, teary red eyes, wave the smoke away with one wing and still write on their forms: {A}, {B} and {C}. Exactly three penguins.",ref='sala')
a('sozinho',S+f"{A}, alone, bursts through an office door and runs toward the viewer with flailing wings to get help, smoke behind him, papers fly. One single penguin.",ref='olha')
a('todos',S+f"Three penguins sit in a row in the dark and all stare straight at the viewer with huge nervous eyes and stiff fake smiles: {A}, {B} and {C}, orange light from below. Exactly three penguins.",ref='sala')
if __name__=="__main__":print(json.dumps(L,indent=1))
