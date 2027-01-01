"""Desenhos do vídeo 6 (efeito espectador) em HQ, elenco próprio e cenários vazios para os fundos. Uso: python lote_psico_espectador.py > projetos/psico-espectador/lote.json"""
import json
N=" No text, no lettering, no logos, no numbers."
B="Page art from a prestige modern American superhero comic: realistic adult anatomy and realistic face proportions, fine confident ink linework with hatching, digitally painted colors with smooth airbrushed gradients and glossy highlights, extreme chiaroscuro, large areas of pure black shadow, saturated hot red-orange and gold light against cold teal accents, cinematic movie lighting. Not a cartoon, no halftone dots. "
C=B+"Character cutout: the figure is isolated on a completely plain flat pure white background, clean silhouette, nothing else in the picture. "
Es=" Drawn as prestige modern American comic book art: thick black ink outline, fine ink hatching, digitally painted colors, warm orange light from one side and cold teal light from the other. Isolated and centered on a completely plain flat pure white background, no shadow on the ground, no hands, no table, nothing else in the picture."
D=" Exactly two arms and two hands."
V=" Completely empty place, no people at all."
L=[]
def a(n,p,w=1344,h=768,s=31,ref=None,e=.5):
    L.append(dict(saida=f"arte/{n}.png",w=w,h=h,seed=s,prompt=p+N,**({'refs':[f'arte/{ref}.png'] if '/' not in ref else [ref],'ref_escala':e} if ref else {})))
R=lambda n,p,s=31,ref=None,e=.5:a(n,C+p,896,1024,s,ref,e)
Ob=lambda n,p,s=31:a(n,p+Es,768,768,s)
RICO="a Latino man in his thirties with messy curly black hair and short stubble, wearing an olive-green parka jacket over a grey hoodie"
HANA="a Korean woman in her twenties with a long black ponytail, wearing a bright red raincoat"
ED="a thin young white man from the 1960s with neatly side-parted light brown hair and black horn-rimmed glasses, wearing a brown cardigan over a white shirt and a thin dark tie"
SETH="a young Black man from the 1970s with a short afro, wearing a grey tweed jacket over a cream turtleneck"
S=" All people are dark anonymous silhouettes without visible faces."
# personagens
R('rico',f"Medium shot from the waist up, front view: {RICO}. He hesitates: worried eyes looking to the side, lips pressed together, one hand half raised in front of his chest, the other arm at his side."+D)
R('hana',f"Medium shot from the waist up, front view: {HANA}. Calm, kind and determined, she looks straight at the viewer and reaches one open hand forward, the other arm at her side."+D)
R('ed',f"Medium shot from the waist up, front view: {ED}. He holds a pencil in one hand and a sheet of paper in the other, puzzled look upward."+D)
R('seth',f"Medium shot from the waist up, front view: {SETH}. In a hurry, he looks at the wristwatch on his raised left wrist, and holds a stack of blank papers under the other arm, tense."+D)
R('ava4',"Medium shot from the waist up, front view: the same woman as in the reference, auburn shoulder-length hair, now wearing a long midnight-blue wool coat over a white high-neck sweater, calm warm smile, one open palm raised beside her."+D,ref='../psico-holofote/arte/ava_rec0.png')
R('rico_age',f"Medium shot from the waist up, front view: {RICO}. Now he is determined: confident eyes, mouth open as he calls out, one arm stretched out to the side with an open hand, the other arm at his side."+D,ref='rico',e=.4,s=47)
R('ed_medo',f"Medium shot from the waist up, front view: {ED}. Now he is frightened and torn: wide open eyes with clear irises, sweat drops on his forehead, both hands held together tightly in front of his chest."+D,ref='ed',e=.4,s=47)
# cenas
a('queda',B+"A crowded big city street at dusk: a man in a grey coat lies fallen on the sidewalk in the center under a shaft of orange light; around him a wide ring of dozens of dark standing silhouettes looks on and nobody moves. Seen from above.")
a('rua_vazia',B+f"An empty city street at dusk: {RICO} runs fast toward a man in a grey coat who has fallen on the sidewalk, arms reaching out, dynamic low angle.",ref='rico')
a('rico_cama',B+f"{RICO.split(', wearing')[0]} in a dark t-shirt sits on the edge of his bed at night in the dark, elbows on his knees, looking at the floor with regret, teal moonlight through the blinds.",ref='rico')
a('fumaca1',B+f"A small 1960s university waiting room: {ED} sits alone at a table with a form, and looks up at grey smoke that pours out of a vent high in the wall. Empty chairs.",ref='ed')
a('fumaca3',B+f"A small 1960s university waiting room filling with smoke: {ED} sits at a table in the middle and looks up worried; on each side of him a calm man in a dark suit keeps writing on a form and ignores the smoke.",ref='ed')
a('fumaca_densa',B+f"Very thick grey smoke fills a small room: {ED} sits at a table, coughs and waves the smoke away from his paper with one hand while still writing with the other, eyes half closed."+D,ref='ed')
a('mascaras',B+"Five people sit side by side in the dark, each one holds a smooth calm white theater mask in front of the face, and behind the masks their wide frightened eyes are visible, cold teal light, one red light.")
a('cubiculo',B+f"{ED} sits in a tiny dark 1960s cubicle with big black headphones over his ears and a microphone on the desk, listening with alarm, one small lamp."+D,ref='ed')
a('intercom_cena',B+"Extreme close-up of an old 1960s intercom speaker on a wall in the dark, a violent jagged glowing red sound wave bursts out of it, dust and sparks.")
a('corre',B+f"{ED} bursts through a door into a long dark 1960s corridor and runs toward the viewer, headphones flying off, tie flying, warm light behind him.",ref='ed')
a('peso1',B+f"{RICO} alone holds up a gigantic heavy glowing orange rock above his head with both arms, knees bent, in the dark, straining."+D,ref='rico')
a('peso5',B+"Five dark human silhouettes stand in a row, each holds only a small glowing orange stone in one hand, one of them lets the stone fall, dark empty background.")
a('semaforo',B+"A broken traffic light hangs crooked with sparks over a rainy city crossing at night; many people with umbrellas walk by without looking at it.")
a('indeciso',B+f"{ED} stands frozen in front of a half-open door in a dark room, one hand stretched toward the door knob, his long shadow on the floor pulls in the opposite direction, bright light through the gap.",ref='ed')
a('predio64',B+"A 1960s brick apartment building in Queens, New York, at night in winter, dark street with parked 1960s cars and one street lamp, only a few small windows glow orange, empty sidewalk, ominous mood."+V)
a('janelas',B+"A huge dark wall of dozens of apartment windows at night, in every glowing orange window stands one motionless black silhouette looking down."+S)
a('grito',B+"Seen from behind inside a dark bedroom: the black silhouette of a man leans out of a wide open window and shouts down into the night street with one raised fist, teal moonlight, curtains flying.")
a('escada',B+"Seen from above: the dark silhouette of a small woman in a nightgown and a coat runs down a spiral stairwell of an old apartment building, one hand on the rail, warm light at the bottom.")
a('abraco',B+"Two dark silhouettes of women on the floor of a small hallway: one sits and gently holds the other in her arms, a soft golden light surrounds them, deep black shadow everywhere else, tender and respectful, peaceful."+S)
a('porta',B+"A dark apartment hallway: a door is open only a hand's width, one frightened eye looks out through the gap, a thin blade of orange light falls on the floor.")
a('documentos',B+"A desk at night seen from above covered with piles of old yellow legal folders and blank typed sheets, a green desk lamp, a magnifying glass, three pairs of hands of different people search through them.")
a('beco',B+f"A narrow alley on a 1970s university campus in winter: {SETH} hurries past with papers in his hand, and behind him a man in a shabby coat sits slumped in a dark doorway with his head down.",ref='seth')
a('passa',B+f"Dramatic ground-level view: the long legs of a hurrying man in grey trousers step over the legs of a man in a shabby coat who sits slumped in a dark doorway, papers fly through the air.")
a('monitores',B+"A dark surveillance control room with a wall of twelve glowing teal security monitors showing city streets from above with small figures, a researcher seen from behind sits in front of them.")
a('separa',B+f"Night street with neon light: {RICO} stands between two angry arguing men and keeps them apart with both arms stretched out and open palms, calm and firm; other people step closer to help."+D,ref='rico')
a('ombro',B+f"{HANA} kneels on a wet night sidewalk beside an old man who sits on the curb, her arm around his shoulder, she looks at him kindly, warm golden light on both.",ref='hana')
a('primeiro',B+"A big crowd of dark motionless silhouettes at night, and only one person glowing in warm golden light steps forward out of the crowd toward the viewer.")
a('perigo',B+"A burning car on a dark street at night, huge orange flames, several people run toward it from all sides to help, strong silhouettes against the fire.")
a('aponta',B+f"Point of view of a person lying on the ground: the person's own hand points up straight at {RICO}, who stands in the center of a crowd of dark silhouettes; he is lit brightly and looks back surprised.",ref='rico')
a('pergunta',B+f"{HANA} bends down with one hand on her knee and the other hand open toward a man who sits on the ground against a wall with his head down, subway station at night, other people walk past blurred.",ref='hana')
a('aula78',B+"A dark 1970s lecture hall: rows of students seen from behind watch a lecturer in a brown suit in front of a projected image of a crowd of silhouettes, projector beam, dust.")
a('calmos',B+f"{RICO} stands in the middle of a crowd of identical grey stone-like people with calm blank expressions; he alone is in full warm color and looks straight at the viewer, alert.",ref='rico')
a('ajuda78',B+"A university courtyard in the 1970s in autumn: a young woman with long brown hair and a corduroy jacket stops and bends down to help a man who sits slumped against a wall, other students walk by.")
# cenários vazios (fundos da mesa)
a('fundo_rua',B+"An empty big city street corner at night after the rain, neon reflections in orange and teal, steam from a manhole."+V)
a('fundo_sala60',B+"An empty small 1960s office room with a wooden table, three chairs and a vent in the wall with thin smoke, one hanging lamp."+V)
a('fundo_cubiculos',B+"An endless dark 1960s corridor with many closed doors on both sides and one small red light above every door."+V)
a('fundo_metro',B+"An empty old subway platform at night with tiled columns, one flickering orange lamp, teal tunnel light."+V)
a('fundo_escada',B+"An empty old apartment building stairwell at night, iron railing, tall window with teal moonlight, one warm bulb."+V)
a('fundo_campus',B+"An empty old stone university courtyard with arches in winter at dusk, thin snow, one warm lantern."+V)
# coisas
Ob('grade','One square metal wall ventilation grille with thick grey smoke pouring out of it.')
Ob('prancheta','One brown clipboard with a completely blank sheet of paper and a yellow pencil.')
Ob('interfone','One old 1960s beige intercom box with a round speaker grille and one red button.')
Ob('fones','One pair of big old black 1960s headphones with a coiled cable.')
Ob('jornal','One folded old newspaper, its page shows only grey unreadable lines and a dark blank picture area.')
Ob('telefone','One black 1960s rotary dial telephone with the handset lifted off the hook.')
Ob('relogio','One big round golden pocket watch with a chain, the glass is cracked.')
Ob('camseg','One modern white security camera on a metal wall bracket with a glowing red lens.')
Ob('mascara','One smooth calm white theater mask with empty eye holes.')
Ob('sirene','One red emergency siren light, glowing strongly.')
Ob('pedra','One heavy glowing orange rock with cracks of light.')
if __name__=="__main__": print(json.dumps(L,indent=1))
