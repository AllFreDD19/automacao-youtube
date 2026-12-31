"""Desenhos do short em cartoon do vídeo 1 (5 minutos de lista antes de dormir; Scullin 2018). Imprime o lote.json"""
import json
S="Stylized 2D cartoon animation frame, bold tapered outlines, exaggerated expressive faces with big eyes, rubbery shapes, rich painted background, cinematic dark teal and orange lighting. "
N=" No text, no speech bubbles, no lettering, no logos."
Z="a young woman with big messy curly ginger hair, round freckled face, wearing a teal pajama with small yellow stars"
G="a chubby bald man with a big grey walrus moustache, wearing a striped burgundy pajama"
L=[]
def a(n,p,ref=None,e=.5):L.append(dict(saida=f"arte/{n}.png",w=1344,h=768,seed=31,prompt=p+N,**({'refs':[f'arte/{ref}.png'],'ref_escala':e} if ref else {})))
a('cama',S+f"{Z} lies in bed at night wide awake with huge tired eyes, holding the blanket under her chin with both hands; above her head a messy swirling cloud of flying paper sheets, envelopes and ringing phones. Blue moonlight, warm orange glow from the cloud.")
a('cama_2',"Same image, same framing, same woman, but now she has pulled the blanket up over her nose and her eyes look up at the swirling cloud in panic.",'cama',1)
a('lab',S+f"Wide shot of a funny dark sleep laboratory at night: a long row of identical beds with people in pajamas sitting in them, each one with colorful wires stuck to the head going into a big old machine with blinking lights; {Z} sits in the first bed looking around with one eyebrow raised.",'cama')
a('lista',S+f"{Z} sits in her bed in the sleep laboratory, a warm lamp beside her, writing very fast in a small notebook with a pencil, tongue sticking out in concentration; paper sheets fly down from above her head straight into the notebook. Exactly two arms.",'cama')
a('feito',S+f"In the next bed of the same dark sleep laboratory: {G} sits in bed writing proudly in a notebook, chin up, big satisfied smile, small golden trophies and green check marks floating around his head. Exactly two arms.")
a('dorme',S+f"{Z} sleeps deeply in her bed in the sleep laboratory with a big peaceful smile and mouth slightly open, hugging a closed notebook, calm teal light, tiny golden stars floating, the air above her head is completely empty.",'cama')
a('acordado',S+f"{G} lies in bed in the dark sleep laboratory still wide awake with red tired eyes, staring at a big round wall clock without numbers above him, arms on the blanket. Exactly two arms.",'feito')
if __name__=="__main__":print(json.dumps(L,indent=1))
