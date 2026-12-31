"""Desenhos do vídeo 2 (procrastinação) em HQ, elenco próprio. Uso: python lote_psico_procrastinacao.py > projetos/psico-procrastinacao/lote.json"""
import json
N=" No text, no lettering, no logos, no numbers."
B="Page art from a prestige modern American superhero comic: realistic adult anatomy and realistic face proportions, fine confident ink linework with hatching, digitally painted colors with smooth airbrushed gradients and glossy highlights, extreme chiaroscuro, large areas of pure black shadow, saturated hot red-orange and gold light against cold teal accents, cinematic movie lighting. Not a cartoon, no halftone dots. "
O="Prestige modern American comic book art of a single object: thick black ink outline, fine ink hatching, digitally painted glossy colors, hot orange light from one side and cold teal light from the other. The object is isolated and centered on a completely plain flat pure white background, no shadow on the ground, nothing else in the picture. "
C=B+"Character cutout: the figure is isolated on a completely plain flat pure white background, clean silhouette, nothing else in the picture. "
DOIS=" Exactly two arms and two hands."
L=[]
def a(n,p,w=1344,h=768,s=31,ref=None,e=.5):
    L.append(dict(saida=f"arte/{n}.png",w=w,h=h,seed=s,prompt=p+N,**({'refs':[f'arte/{ref}.png'] if '/' not in ref else [ref],'ref_escala':e} if ref else {})))
R=lambda n,p,s=31,ref=None,e=.5:a(n,C+p,896,1024,s,ref,e)
Ob=lambda n,p,s=31:a(n,O+p,768,768,s)
RAFA="a slightly chubby man in his mid twenties with shoulder-length wavy black hair, light brown skin and a short stubble, wearing a mustard yellow hoodie"
VELHO="a tired man in his seventies with long wavy grey hair, light brown skin and a grey stubble beard, wearing an old faded mustard yellow cardigan"
GRETA="a tall thin woman in her thirties with a tight platinum blonde bun, sharp cheekbones and a spotless white high-collar shirt"
NUR="a young woman wearing a dark teal hijab and a coral pink sweater"
PIP="a stocky man in his thirties with a red mohawk, a nose ring and a sleeveless denim vest"
NUVEM="a living dark storm cloud with small purple lightning bolts"
R('ava2',"Medium shot from the waist up, front view: the same woman as in the reference, auburn shoulder-length hair, now wearing an emerald green blazer over a cream top, warm calm smile, one open palm raised beside her."+DOIS,ref='../teste-hq/arte2/ava.png')
R('rafa',f"Medium shot from the waist up, front view: {RAFA}. He avoids something: guilty sideways glance, one hand scratching the back of his neck, the other arm at his side."+DOIS)
R('rafa_alivio',"Edit the reference image: the same man, same clothes, same light brown skin tone, same lighting and same framing, but now he is hugely relieved, eyes open, big relaxed smile, shoulders down.",ref='rafa',e=1)
R('rafa_medo',"Edit the reference image: the same man, same clothes, same light brown skin tone, same lighting and same framing, but now he is afraid, wide eyes, clenched teeth, sweat on the forehead.",ref='rafa',e=1)
a('rafa_mesa',B+f"Night room: {RAFA} sits on a chair pushed back from a desk, leaning away from a glowing plain unbranded laptop. Both of his hands grip the armrests of the chair, far from the keyboard, nobody touches the laptop. {NUVEM} floats right above the laptop and grows."+DOIS,s=47,ref='rafa')
a('rafa_limpa',B+f"{RAFA} on his knees scrubs a kitchen floor with manic energy at midnight, soap bubbles flying; far behind him in the dark doorway an abandoned laptop glows orange."+DOIS,ref='rafa')
a('rafa_foge',B+f"Full body side view of {RAFA} sprinting at full speed from left to right through a dark street, long running stride, both arms pumping, hair and hood blown back, panic on his face. Behind him on the left a gigantic dark storm cloud with purple lightning fills the whole sky and chases him. Far on the right a golden couch glows."+DOIS,s=47,ref='rafa',e=.35)
a('rafa_sofa',B+f"{RAFA} melts into a comfortable couch bathed in golden light, blissful face, phone in one hand; behind the couch in the dark, a huge pile of blank papers casts a shadow."+DOIS,ref='rafa')
R('velho',f"Medium shot from the waist up, front view: {VELHO}. He looks straight at the viewer with exhausted reproachful eyes, both arms wrapped around a huge heavy stack of blank papers."+DOIS)
R('velho_sorri',"Edit the reference image: the same old man, same clothes, same light brown skin tone, same lighting and same framing, but now he smiles with warm gratitude, and his hands rest open and empty, no papers at all."+DOIS,ref='velho',e=1)
a('estranho',B+"A foggy night street: under a street lamp in the far distance stands a dark faceless stranger with long hair, waiting; in the foreground, the blurred shoulder of a man in a mustard yellow hoodie looks at him from behind.")
a('entrega',B+f"{RAFA} without looking hands a gigantic stack of papers through a glowing doorway of time to {VELHO}, whose knees bend under the weight.",ref='rafa')
a('espelho_futuro',B+f"{RAFA} stands in front of a tall glowing mirror and touches the glass; the reflection in the mirror is his old self: {VELHO}, touching the glass from the other side at the same spot.",ref='rafa')
a('vr',B+f"{NUR} wears a big virtual reality headset in a dark laboratory, mouth open in amazement; in front of her floats a glowing teal hologram of the face of an old woman with wrinkles and the same teal hijab.")
a('scanner',B+"A dark hospital room with a huge white ring-shaped brain scanner machine. One single person in dark clothes lies on the sliding table with the head hidden inside the ring, and only one pair of feet, close to the viewer at the near end of the table. Teal light rings, and an orange glowing hologram of a human brain floats above.",s=47)
R('pip',f"Medium shot from the waist up, front view: {PIP}. He leans back relaxed with both hands behind his head, cocky grin."+DOIS)
a('formatura',B+f"A big university lecture hall at night with many students bent over desks under warm lamps, writing. In the middle {PIP}, fully dressed in his denim vest over a black t-shirt, normal natural skin tone, sits on a chair and leans back laughing with his boots up on the desk."+DOIS,s=47,ref='pip')
R('pip_mal',"Edit the reference image: the same man, same clothes, same skin tone, same lighting, but now he is sick and stressed, dark circles under his eyes, a thermometer in his mouth, one hand on his forehead, the other arm wrapped around himself."+DOIS,ref='pip',e=1)
R('nur',f"Medium shot from the waist up, front view: {NUR}. Confident gentle smile, a pencil in one raised hand, the other arm holds a notebook against her chest."+DOIS)
R('greta',f"Medium shot from the waist up, front view: {GRETA}. Proud perfectionist, chin up, holding one sculptor's chisel in one hand, the other hand on her hip."+DOIS)
R('greta_medo',"Edit the reference image: the same woman, same clothes, same skin tone, same lighting and same framing, but now she is terrified of being judged, biting her lip, eyes looking up, both arms pulled in tightly against her chest."+DOIS,ref='greta',e=1)
a('greta_julgada',B+f"{GRETA} seen from above, tiny in the middle of a dark arena, a small unfinished clay sculpture in front of her; giant dark faceless judges in the shadows point down at her with long fingers.",ref='greta')
a('greta_obra',B+f"{GRETA} works with total focus on a magnificent marble sculpture of a horse, stone dust glowing in golden light."+DOIS,ref='greta')
a('nuvem',"One big angry black storm cloud floating in the air, puffy round shapes, with three small purple lightning bolts below it and hot orange light on its edges, no face."+" Modern American comic book art, thick black ink outline, ink hatching, painted colors. Isolated and centered on a completely plain flat pure white background, nothing else in the picture, no glass, no container, no shadow on the ground.",768,768,47)
a('nuvem_peq',"One small soft fluffy light grey cloud floating in the air, puffy round shapes, with a bold black outline and a warm golden edge, no face."+" Modern American comic book art, thick black ink outline, ink hatching, painted colors. Isolated and centered on a completely plain flat pure white background, nothing else in the picture, no glass, no container, no shadow on the ground.",768,768,47)
Ob('bateria','One big old industrial battery cell, almost empty, with a small red glowing level at the bottom, cracked glass case, no labels.')
Ob('conta','One long paper receipt unrolling and curling, blank lines only, with a red wax seal at the end.')
Ob('calendario','One wall calendar with blank empty squares and one square circled in red.')
Ob('despertador','One classic red twin-bell alarm clock ringing, blank dial with two hands only.')
Ob('laptop','One open plain unbranded laptop with an empty glowing orange screen.')
Ob('telefone','One plain unbranded smartphone with an empty glowing teal screen and small vibration lines.')
a('moedas',"Two piles of shining gold coins side by side: on the left a tiny pile of three coins, on the right a huge mountain of hundreds of gold coins. Blank coins."+" Modern American comic book art, thick black ink outline, ink hatching, painted colors. Isolated and centered on a completely plain flat pure white background, nothing else in the picture, no glass, no container, no shadow on the ground.",768,768,47)
a('laboratorios',B+"A night view of the Earth from space with twenty glowing orange points of light spread over the dark continents, connected by thin teal light lines.")
a('bateria_quebra',B+"A gigantic glass battery the size of a building cracks and explodes in a dark city, red-orange energy pours out, tiny dark silhouettes of people look up.")
a('perdoa',B+f"{RAFA} stands in front of a foggy bathroom mirror and places one hand on his own chest, moist gentle eyes, warm golden light breaks through the dark; {NUVEM} dissolves above him."+DOIS,ref='rafa')
a('prova',B+f"{NUR} sits in a dark exam hall, writing calmly with a small smile, a golden light on her desk, all the other students around are dark silhouettes."+DOIS)
a('gatilho',B+"Extreme close view across a wooden desk at dawn: a long line of flat rectangular black domino tiles with white dots standing upright one after another; one finger pushes the first tile, which starts to fall. Golden sunlight.",s=47)
a('primeiro_passo',B+f"Low angle close view of one sneaker stepping on the first tiny glowing stone step of an enormous dark staircase that climbs into golden clouds; at the bottom, the mustard yellow hoodie of the person.")
a('manha',B+f"Bright golden morning by a window: {RAFA} sits at a desk and types on a plain unbranded laptop with a calm focused half smile, a steaming cup next to him, the sky is clear."+DOIS,ref='rafa')
if __name__=="__main__": print(json.dumps(L,indent=1))
