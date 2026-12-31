"""Desenhos do vídeo 5 (memórias falsas) em HQ, elenco próprio e cenários vazios para os fundos. Uso: python lote_psico_memoria.py > projetos/psico-memoria/lote.json"""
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
LEO="a freckled red-haired man in his forties with a short red beard, wearing a blue denim jacket over a white t-shirt"
INES="an Indian woman in her thirties with a short black bob haircut, brown skin, wearing a long mustard-yellow trench coat over a black turtleneck"
OMAR="a young Black man with short dreadlocks and thin golden glasses, wearing a burgundy varsity jacket with plain cream sleeves"
# personagens
R('leo',f"Medium shot from the waist up, front view: {LEO}. Totally convinced, he tells a story with one hand flat on his heart, warm confident smile, the other arm relaxed at his side."+D)
R('ines',f"Medium shot from the waist up, front view: {INES}. A sharp detective, she holds a small magnifying glass at chest height, one eyebrow raised, the other hand in her coat pocket."+D)
R('omar',f"Medium shot from the waist up, front view: {OMAR}. He listens carefully with his eyes looking to the side, one finger on his temple, the other arm relaxed at his side."+D)
R('brian3',"Medium shot from the waist up, front view: the same man as in the reference, short dark brown hair and trimmed beard, now wearing a black leather jacket over a dark green t-shirt, warm mysterious smile, one open palm raised beside him."+D,ref='../psico-zeigarnik/arte/brian.png')
R('leo_duvida',f"Medium shot from the waist up, front view: {LEO}. Now he is shaken and doubtful: eyes wide open with clear irises, mouth slightly open, one hand slowly touching his forehead, the other arm at his side."+D,ref='leo',e=.4,s=47)
R('omar_choque',f"Medium shot from the waist up, front view: {OMAR}. Shocked: jaw dropped, eyes wide open with clear irises behind the glasses, both open palms raised in front of his chest."+D,ref='omar',e=.4,s=47)
# cenas
a('espelho',B+f"{LEO} looks into a big old mirror in a dark room; his reflection smiles back slyly while he himself looks serious. Dramatic light, uneasy mood.",ref='leo')
a('semente',B+"A gigantic dark human head in profile made of black stone; on top of it, an opening like a garden; a small gloved hand plants one glowing golden seed inside, thin luminous roots spread down into the head.")
a('cinema',B+"A dark 1970s university classroom: rows of students seen from behind watch a film projected on a big screen; on the screen two old 1970s cars crash into each other; the projector beam cuts through dust.")
a('batida',B+"Two 1970s American cars collide head-on on a country road at dusk, crushed hoods, dust and sparks, dramatic low angle, windows still intact.")
a('batida_vidro',"Edit the reference image: the same two cars, same road, same angle, but now thousands of glowing teal shards of broken glass explode through the air all over the scene.",ref='batida',e=1)
a('quarto',B+"A cozy dark bedroom at night: an empty bed with a thick blanket and pillows, moonlight through the window, a small warm lamp, floating golden dust."+V)
a('diretor',B+"Inside a giant dark head there is a tiny film studio: small stagehands in dark overalls repaint a street scene, hang a cardboard moon and carry a fake lamp post, golden spotlights.")
a('conto',B+"A foggy river at night with two old wooden canoes and ghostly pale warrior silhouettes made of mist, dark forest, one small orange fire on the shore.")
a('quadro_ines',B+f"{INES} stands in front of a huge wall board full of blank photos connected with red strings; many photos are missing and she paints a missing one herself with a brush."+D,ref='ines')
a('shopping_crianca',B+"A huge 1980s shopping mall seen from far above: one small child in a red raincoat stands alone and lost on the shiny floor among tall hurried adult silhouettes, long shadows.")
a('balao_ceu',B+"A colorful hot air balloon with orange and teal stripes floats over golden hills at sunrise; in the basket an adult and a small child wave, seen from far away.")
a('interroga',B+f"{LEO} sits alone at a metal table in a dark interrogation room under one hanging lamp, hands on the table, sweating, looking unsure; two detective silhouettes in the shadow behind him."+D,ref='leo')
a('recontagem',B+f"{INES} at a desk late at night sorts piles of blank paper sheets into two separate stacks, one stack glows orange and the other teal, green desk lamp, very focused."+D,ref='ines')
a('sala_tv',B+"A dark 1980s living room: a family seen from behind sits frozen in front of an old television that glows with a blinding white light, long shadows on the walls.")
a('diario',B+f"{OMAR} sits at a dorm room desk at dawn and writes in a notebook with great urgency, cold teal light from the window, warm lamp."+D,ref='omar')
a('testemunha',B+f"In a dark courtroom {LEO} on the witness stand points firmly at someone outside of the frame with one arm stretched toward the viewer's right, absolutely certain, dramatic light from above."+D,ref='leo')
a('fila',B+"A police lineup behind glass: five anonymous dark male silhouettes of similar height stand against a pale wall with horizontal lines, seen from a dark observation room.")
a('cavalo_marinho',B+"A glowing golden seahorse made of light floats inside a dark translucent human brain, thin luminous threads connect it to hundreds of tiny floating pictures.")
a('vazio',B+"A person in a grey hospital robe seen from behind stands in a completely black empty void; only a few torn floating pieces of a beach are visible: a scrap of blue sky, a seashell, a patch of sand.")
a('praia',B+"A white sandy tropical beach at golden hour full of life: glittering turquoise water, palm trees, children far away running with a kite, seagulls, long warm shadows.")
a('futuro',B+f"{INES} walks forward on a bridge that builds itself in front of her out of hundreds of old glowing photographs, at the far end a city of golden light under a dark sky, seen from behind.",ref='ines')
a('casal',B+f"{LEO} and {INES} sit face to face at a small kitchen table; above his head floats a glowing orange scene of a rainy street, above her head floats the same street in teal with sunshine; both look calm and surprised.",ref='leo')
a('caderno_mao',B+"Extreme close-up of one hand writing with a fountain pen in an open notebook, the fresh ink glows golden and hardens like metal on the page, dark background.")
# cenários vazios (fundos da mesa)
a('fundo_interroga',B+"An empty dark interrogation room with a metal table, one hanging lamp and a big one-way mirror, thin smoke."+V)
a('fundo_estrada',B+"An empty country road at night in the rain with skid marks, one leaning traffic light glowing orange, distant hills."+V)
a('fundo_shopping',B+"An empty abandoned 1980s shopping mall at night, escalators, dead fountain, teal skylight, a few warm lamps."+V)
a('fundo_arquivo',B+"An endless dark archive corridor with tall shelves of film reels and boxes, one warm lamp far away, deep perspective."+V)
a('fundo_tribunal',B+"An empty dark wooden courtroom at night, tall windows with teal moonlight, one beam of golden light on the witness stand."+V)
a('fundo_estudio',B+"An empty film studio with half-built street sets made of painted cardboard, ladders and big spotlights in the dark."+V)
# coisas
Ob('camera','One vintage 1970s film movie camera with two round film reels on top.')
Ob('vidro','A few sharp pieces of broken teal glass floating close together.')
Ob('balao','One hot air balloon with orange and teal stripes and a small wicker basket.')
Ob('foto','One old instant photograph with a white border, the picture area is a plain dark teal color, slightly bent corner.')
Ob('tesoura2','One pair of open steel scissors with black handles cutting the corner of a small blank photo.')
Ob('martelo','One wooden judge gavel, dark brown with a golden ring.')
Ob('tv','One old 1980s television set with a wooden case and two antennas, its screen glows blank white.')
Ob('caderno','One open notebook with completely blank pages and a black fountain pen lying on it.')
Ob('travesseiro','One big soft white and teal pillow with a crescent moon shape stitched on it.')
Ob('megafone','One golden brass megaphone.')
if __name__=="__main__": print(json.dumps(L,indent=1))
