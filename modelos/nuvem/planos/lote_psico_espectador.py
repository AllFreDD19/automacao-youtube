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
R('ed',f"Medium shot from the waist up, front view: {ED}. He looks up puzzled, one hand scratches the side of his head, his other arm hangs down at his side, empty hands."+D,s=52)
R('seth',f"Medium shot from the waist up, front view, face brightly lit: {SETH}. He looks straight at the viewer, stressed and in a hurry, eyebrows raised, clear open eyes, one hand tugs at his collar, his other arm hangs at his side."+D,s=63)
R('ava4',"Medium shot from the waist up, front view: the same woman as in the reference, auburn shoulder-length hair, now wearing a long midnight-blue wool coat over a white high-neck sweater, calm warm smile, one open palm raised beside her."+D,ref='../psico-holofote/arte/ava_rec0.png')
R('rico_age',f"Medium shot from the waist up, side view facing right: {RICO}. Shouting with an open mouth and determined eyes, he stretches one arm far out to the right, open palm, leaning forward with energy; the other arm is behind him."+D,s=58)
R('ed_medo',f"Medium shot from the waist up, front view: {ED}. Now he is frightened and torn: wide open eyes with clear irises, sweat drops on his forehead, both hands held together tightly in front of his chest."+D,ref='ed',e=.4,s=47)
# cenas
a('queda',B+"A crowded big city street at dusk: a man in a grey coat lies fallen on the sidewalk in the center under a shaft of orange light; around him a wide ring of dozens of dark standing silhouettes looks on and nobody moves. Seen from above.")
a('rua_vazia',B+f"An empty city street at dusk, seen from the side: on the left {RICO} runs to the right; on the right an old bald man with a white beard in a long grey coat lies flat on the sidewalk with closed eyes. Only these two people.",s=58,ref='rico',e=.3)
a('rico_cama',B+f"{RICO.split(', wearing')[0]} in a dark t-shirt sits on the edge of his bed at night in the dark, elbows on his knees, looking at the floor with regret, teal moonlight through the blinds.",ref='rico')
a('fumaca1',B+f"A 1960s university waiting room: a metal vent high on the left wall pours a thick stream of grey smoke into the room. On the far right side, away from the smoke, {ED} sits alone at a small table with a form and stares at the vent.",s=58,ref='ed_medo',e=.3)
a('fumaca3',B+f"A 1960s waiting room, the whole upper half is filled with a thick layer of grey smoke that flows from a vent in the back wall. Below it three people sit side by side at a long table, seen from the front: in the middle {ED} looks up at the smoke, scared; the man on the left and the man on the right, in dark suits, calmly look down at their papers. Nobody smokes, no cigarettes.",s=58,ref='ed_medo',e=.3)
a('fumaca_densa',B+f"Very thick grey smoke fills a small room: {ED} sits at a table with a sheet of paper lying on it, one hand waves in front of his face, the other hand rests flat on the paper, he coughs with eyes half closed."+D,s=58,ref='ed_medo',e=.3)
a('mascaras',B+"Five people sit side by side in the dark, each one holds a smooth calm white theater mask in front of the face, and behind the masks their wide frightened eyes are visible, cold teal light, one red light.")
a('cubiculo',B+f"{ED} sits in a tiny dark 1960s cubicle with big black headphones over his ears and a microphone on the desk, listening with alarm, one small lamp."+D,ref='ed')
a('intercom_cena',B+"Extreme close-up of an old 1960s intercom speaker on a wall in the dark, a violent jagged glowing red sound wave bursts out of it, dust and sparks.")
a('corre',B+f"{ED} bursts through a door into a long dark 1960s corridor and runs toward the viewer, headphones flying off, tie flying, warm light behind him.",ref='ed')
a('peso1',B+f"{RICO} alone holds up a gigantic heavy glowing orange rock above his head with both arms, knees bent, in the dark, straining."+D,ref='rico')
a('peso5',B+"Five ordinary office workers in long coats stand in a row in the dark, seen as black silhouettes with thin orange rim light, and every one of them holds one small glowing orange stone in front of the chest.",s=58)
a('semaforo',B+"A broken traffic light hangs crooked with sparks over a rainy city crossing at night; many people with umbrellas walk by without looking at it.")
a('indeciso',B+f"{ED} stands frozen in front of a half-open door in a dark room, one hand stretched toward the door knob, his long shadow on the floor pulls in the opposite direction, bright light through the gap.",ref='ed')
a('predio64',B+"A 1960s brick apartment building in Queens, New York, at night in winter, dark street with parked 1960s cars and one street lamp, only a few small windows glow orange, empty sidewalk, ominous mood."+V)
a('janelas',B+"A huge dark wall of dozens of apartment windows at night, in every glowing orange window stands one motionless black silhouette looking down."+S)
a('grito',B+"Inside a dark bedroom at night, seen from behind: an old man in striped pajamas stands on the floor at a window, both hands on the windowsill, his head out of the window as he shouts down into the street, teal moonlight. His feet are on the floor.",s=58)
a('escada',B+"Seen from behind and above: a small woman in a long winter coat hurries down the stairs of an old apartment building, back to the viewer, dark silhouette, face not visible, one hand on the rail, warm light at the bottom.",s=58)
a('abraco',B+"Exactly two women, nobody else, in a small dim apartment hallway, seen from behind and far away: one woman sits on the floor leaning on the wall and cradles the other woman, whose head rests on her lap, covered with a coat. Both are black silhouettes against soft golden light, respectful, sad and peaceful."+S,s=63)
a('porta',B+"An apartment door held by a safety chain is open only a few centimeters: through the narrow dark gap between the door and the door frame a frightened man peeks out, only a thin vertical strip of his face is visible, orange light from the hallway.",s=58)
a('documentos',B+"A desk at night seen from above covered with piles of old yellow legal folders and blank typed sheets, a green desk lamp, a magnifying glass, three pairs of hands of different people search through them.")
a('beco',B+f"A narrow alley on a 1970s university campus in winter: {SETH} hurries past with papers in his hand, and behind him a man in a shabby coat sits slumped in a dark doorway with his head down.",ref='seth')
a('passa',B+f"Dramatic ground-level view: the long legs of a hurrying man in grey trousers step over the legs of a man in a shabby coat who sits slumped in a dark doorway, papers fly through the air.")
a('monitores',B+"A dark surveillance control room with a wall of twelve glowing teal security monitors showing city streets from above with small figures, a researcher seen from behind sits in front of them.")
a('separa',B+f"Night street with neon light: {RICO} stands between two angry arguing men and keeps them apart with both arms stretched out and open palms, calm and firm; other people step closer to help."+D,ref='rico')
a('ombro',B+f"{HANA} kneels on a wet night sidewalk beside an old man who sits on the curb, her arm around his shoulder, she looks at him kindly, warm golden light on both.",ref='hana')
a('primeiro',B+f"A big crowd of dark motionless silhouettes in coats at night, and only one person, {HANA}, steps forward out of the crowd toward the viewer, full body, lit by warm golden light.",s=58,ref='hana',e=.3)
a('perigo',B+"A burning car on a dark street at night, huge orange flames, several people run toward it from all sides to help, strong silhouettes against the fire.")
a('aponta',B+f"Low angle from the ground: in the foreground one big outstretched arm with a pointing index finger points at {RICO}, who stands in the center of a crowd of dark silhouettes in coats; he is lit brightly, looks surprised, both his arms at his sides.",s=58,ref='rico',e=.3)
a('pergunta',B+f"{HANA} bends down with one hand on her knee and the other hand open toward a man who sits on the ground against a wall with his head down, subway station at night, other people walk past blurred.",ref='hana')
a('aula78',B+"A dark 1970s lecture hall: rows of students seen from behind watch a lecturer in a brown suit in front of a projected image of a crowd of silhouettes, projector beam, dust.")
a('calmos',B+f"{RICO} stands in the middle of a crowd of grey people who all wear grey suits and grey ties and have calm indifferent faces, everything about them is grey; he alone is in full warm color, alert and worried, arms at his sides."+D,s=58,ref='rico',e=.3)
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
