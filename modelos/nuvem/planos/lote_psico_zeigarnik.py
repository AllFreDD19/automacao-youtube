"""Desenhos do vídeo 1 (Zeigarnik) em HQ, elenco próprio. Uso: python lote_psico_zeigarnik.py > projetos/psico-zeigarnik/lote.json"""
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
BRIAN="a man in his late thirties with short dark brown hair, a trimmed beard and kind eyes, wearing a navy blue blazer over a heather grey T-shirt"
WALT="a slim waiter in 1920s Berlin with slicked-back black hair and a thin moustache, white waiter jacket, black bow tie and a long white apron"
TESS="a Latina woman in her early thirties with a long dark side braid, wearing an olive green bomber jacket over a black T-shirt"
OMAR="a tired Middle Eastern man in his forties with short grey-black hair and a short beard, wearing a charcoal suit with a loosened wine-red tie"
INGE="a young blonde woman in 1920s clothes with finger-waved hair, a rust-colored dress and a pearl necklace"
KURTZ="a stout man in 1920s clothes with round spectacles, a bow tie and a mustard waistcoat"
SOL="a teenage boy with a big afro and a red hoodie"
R('brian',f"Medium shot from the waist up, front view: {BRIAN}. He smiles calmly at the viewer, one open palm raised beside him."+DOIS)
R('brian_pensa',"Edit the reference image: the same man, same clothes, same lighting and same framing, but now he thinks with one hand on his chin and one eyebrow raised, the other arm folded."+DOIS,ref='brian',e=1)
R('walt',f"Medium shot from the thighs up, front view: {WALT}. He balances a round silver tray with coffee cups on one raised hand, proud smile, the other arm behind his back.")
R('walt_vazio',"Edit the reference image: the same waiter, same clothes, same lighting and same framing, but now he looks lost and puzzled: both eyes wide open with clearly drawn irises and pupils looking up to one side, both eyebrows raised high, mouth slightly open, forehead wrinkled. Same thin moustache. He is trying to remember something and cannot.",ref='walt',e=1)
a('cafe20',B+f"A crowded smoky Berlin cafe in the 1920s at night: {WALT} listens to a big table of six young students in period clothes who all order at the same time, hands in the air. No notepad.",ref='walt')
a('cafe_vazio',B+"The same kind of 1920s Berlin cafe after closing time: one abandoned table with empty coffee cups, coins and a paid blank bill, chairs up on the other tables, moonlight through the window, no people.")
a('berlim',B+"Wide night view of Berlin in the 1920s: tram with lit windows, wet cobblestones, gas lamps, old stone buildings, people with hats and umbrellas as dark silhouettes, orange windows against a teal sky.")
a('lewin',B+"A 1920s cafe seen from outside through a rainy window: the dark anonymous silhouettes of a professor with a hat and five students leaning in around one table with a glowing lamp; no faces visible.")
a('cientista',B+"A young woman scientist of the 1920s seen strictly from behind, hair in a low bun, dark dress, writing in a notebook at a wooden desk beside a plain wall with tall wooden bookshelves and one green banker lamp glowing warm, no window, her face is not visible.")
a('tarefas',B+"Top view of a wooden laboratory table in the 1920s covered with small tasks: a half-finished puzzle, a small clay figure, a string of colored beads, a pencil and blank paper; four hands of two people work on them.")
a('interrompe',B+f"A 1920s laboratory: {INGE} sits at a table stringing beads and looks up startled, because a dark silhouetted arm of the experimenter pulls the tray of beads away from her."+" The woman has exactly two hands.")
R('inge',f"Medium shot from the waist up, front view: {INGE}. She searches her memory, looking up to the side, one finger on her lips, the other arm folded."+DOIS)
R('kurtz',f"Medium shot from the waist up, front view: {KURTZ}. He is offended and sweaty, a frustrated failed student in front of a test, both fists clenched at chest height."+DOIS)
a('moscou',B+"A lonely woman in a long dark winter coat walks away from the viewer along a snowy avenue in 1930s Moscow at night, seen from behind, dim yellow street lamps, heavy snow, imposing dark buildings, no flags.")
a('volta',B+f"A dim 1920s laboratory room, nobody else around: {INGE} sneaks back to the table and leans over the unfinished puzzle to place the last piece, a guilty little smile."+DOIS,ref='inge')
Ob('puzzle','One wooden jigsaw puzzle with one single piece missing in the middle, the missing piece floats right above the hole, glowing orange at the edges. Blank pieces.')
Ob('mola','One heavy steel coil spring compressed to the limit inside a metal clamp, glowing orange with tension.')
Ob('contas','One string of red, teal and gold wooden beads with the end of the string loose.')
Ob('envelope','One half-open paper envelope with a blank letter sticking out, glowing orange from the inside.')
Ob('bandeja','One round silver tray with three steaming coffee cups.')
Ob('lista','One small spiral notebook with four empty checkboxes and blank scribble lines, and a pencil leaning on it.')
Ob('cadeado','One old brass padlock, closed, with a small key in it.')
R('tess',f"Medium shot from the waist up, front view: {TESS}. She is haunted by unfinished things: wide tired eyes, both hands grabbing her own head."+DOIS)
R('tess_calma',"Edit the reference image: the same woman, same clothes, same skin tone, same lighting and same framing, but now she is relieved and relaxed, eyes open, a gentle smile, and both hands are lowered out of the picture.",ref='tess',e=1)
a('tess_persegue',B+f"{TESS} walks fast through a dark night street looking over her shoulder; behind her a swarm of glowing blank paper sheets, envelopes and phone screens chases her like a flock of birds.",ref='tess')
a('penhasco',B+f"Cliffhanger: {SOL} hangs from the edge of a high cliff by one hand at night, rocks falling, stormy orange and teal sky, extreme low angle, terrified face.")
a('sofa',B+f"{SOL} sits on a couch at three in the morning in a dark living room, his face lit teal by the TV, eyes wide open, hypnotized, popcorn bowl on his lap, the reflection of the screen in his eyes. The TV is not visible.")
a('omar_casa',B+f"Evening family kitchen in warm light: {OMAR} sits at the dinner table with his empty stare lost far away, his dinner untouched; behind him a huge dark cloudy shadow in the shape of stacks of office papers grows on the wall."+DOIS)
R('omar',f"Medium shot from the waist up, front view: {OMAR}. He carries an enormous stack of blank papers with both arms, exhausted, papers falling from the top."+DOIS)
a('omar_cama',B+f"{OMAR.replace('wearing a charcoal suit with a loosened wine-red tie','wearing a white undershirt')} lies in bed at two in the morning, wide awake, staring at the ceiling, teal moonlight stripes; above him a glowing orange spiral of papers rotates.",ref='omar')
a('roda',B+f"{OMAR} runs inside a giant dark metal hamster wheel, tie flying, sparks from the axle, he gets nowhere, night background.",ref='omar')
a('acervo',B+"A huge dark archive hall with thousands of shelves of old folders; two tiny anonymous researchers with flashlights stand in the middle, and glowing orange papers fly from all the shelves towards one single glowing point above them.")
a('ima',B+f"{TESS} seen from the side is pulled backwards through the dark by a glowing orange rope of light tied around her waist, coming from an unfinished puzzle far behind her; she resists and stretches her arms forward.",ref='tess_calma')
a('escreve',B+f"Night, warm lamp: {TESS} sits on her bed and writes calmly in a small notebook; from her head, glowing orange threads flow down through the pencil into the notebook."+DOIS,ref='tess_calma')
a('dorme',B+"A sleep laboratory at night: a young man in his twenties with short dark hair and a plain grey T-shirt sleeps peacefully on his back in a bed with small round electrodes on his forehead, eyes closed, calm face, exactly two arms resting on the blanket, soft teal light, warm orange lamp, a small notebook on the night table.")
a('comeca',B+f"{SOL} sits at a wooden desk with one large blank sheet of paper in front of him and draws the very first line with a pencil; sparks of golden light burst from the pencil tip and light up his excited face. Only a desk, paper and pencil, no food, no bowl, no sofa."+DOIS)
a('porta_aberta',B+"A long dark corridor with many closed doors and one single door left slightly open, hot orange light pouring out through the gap across the floor; tiny silhouette of a person standing in front of it.")
if __name__=="__main__": print(json.dumps(L,indent=1))
