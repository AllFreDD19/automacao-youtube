"""Desenhos do vídeo 4 em HQ (elenco variado). Uso: python lote_psico_holofote.py > projetos/psico-holofote/lote.json"""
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
THEO="a lanky young man of twenty with messy curly ginger hair, freckles and big round glasses, wearing an oversized white T-shirt printed with one large plain black silhouette of a man's head (a faceless solid black shape), and blue jeans"
NIA="a South Asian woman in her forties with a short dark bob, glasses and a mustard yellow blazer over a black turtleneck"
DRE="a young Black man with short dreadlocks and a cream knitted sweater"
BIA="a blonde woman in her twenties with a ponytail, wearing a white shirt and a light blue denim apron"
MIN="a young Korean man wearing a lilac hoodie"
ZOE="a sixteen-year-old girl with a short pink bob, wearing a denim jacket over a black sweater"
VERA="an athletic woman in her fifties with short silver hair, wearing a bright red pantsuit"
SAM="an old bald man with a white beard and a brown tweed jacket"
KIM="a young woman with long electric blue hair, nose ring and an orange raincoat"
MAYA="a Black woman in her early thirties with voluminous curly hair and gold hoop earrings, burgundy red suit jacket over a cream blouse"
IVO="a thin man in his thirties with short brown hair and a light teal shirt with dark sweat stains"
R('theo',f"Medium shot from the thighs up, front view: {THEO}. He is deeply embarrassed, shoulders raised, blushing, eyes looking sideways, both arms hanging stiffly at his sides."+DOIS)
R('ava_rec0',"Medium shot from the waist up, front view: the same woman as in the reference, auburn shoulder-length hair, violet blazer over a black top, warm confident smile, one open palm raised beside her."+DOIS,ref='../teste-hq/arte2/ava.png')
R('bia',f"Medium shot from the waist up: {BIA}. She looks down in horror at a huge dark brown coffee splash exploding over her white shirt, mouth open, one hand holding a tipped coffee cup, the other hand open in the air."+DOIS)
a('nia',B+f"A night boardroom with city windows: {NIA} stands at the head of the table and has just said something wrong, eyes wide, one hand over her mouth; the dark silhouettes of colleagues turn their heads towards her."+DOIS)
a('dre',B+f"A candlelit dinner table: {DRE} covers his whole face with both hands in shame, both elbows on the table, exactly two hands in the picture and both of them are on his face; two dark silhouettes of friends in the foreground stay silent. One candle.")
a('theo_sala',B+f"A university classroom seen from the side: six students sit at a long table bent over paper questionnaires, writing; in the bright doorway stands {THEO}, embarrassed, hugging nothing, arms at his sides.",ref='theo')
a('theo_luz',B+f"A blinding theatrical spotlight falls from the sky on {THEO}, who shields his eyes with one hand in the middle of a crowded dark night street; every passer-by around him is a dark silhouette."+DOIS,ref='theo')
a('theo_apaga',B+f"Same crowded street at dusk with soft light: {THEO} stands relaxed and surprised in the middle; all the people around him look down at their own shirts, checking their own clothes and phones, nobody looks at him.",ref='theo')
Ob('camiseta','One white T-shirt laid flat, printed with one large plain black silhouette of a man\'s head, a faceless solid black shape.')
Ob('relogio','One vintage chrome stopwatch with a blank dial and a single red hand.')
Ob('rolo','One old movie film reel with a long strip of film unrolling from it, blank frames.')
Ob('ancora','One heavy rusty iron ship anchor with a thick broken chain.')
R('min_ruim',f"Head and shoulders, front view: {MIN}. A terrible bad hair day: his black hair sticks up in every direction like an explosion, he looks horrified, no hands visible.")
R('min_bom',"Head and shoulders, front view: the same young Korean man as in the reference with the same lilac hoodie, but with a completely different hairstyle: short, neat, smooth side-parted black hair combed perfectly flat and shiny, not a single hair out of place, no spikes. Confident charming smile, one eyebrow raised.",ref='min_ruim',e=.5,s=57)
a('dentro',B+"Surreal view from inside a dark human skull looking out through the two round eye sockets: outside, a bright orange city street with people walking by, inside, a small man in a lilac hoodie sits in an armchair in the dark, seen from behind, watching the outside through the eye sockets like two cinema screens.")
a('zoe',B+f"{ZOE} stands alone on a theater stage, shoulders tense, under a red-orange spotlight, seen from the audience; the seats are filled with ghostly transparent teal figures wearing identical blank white masks, all staring at her.")
a('insonia',B+"Top view of a bed at night: a blonde woman in her twenties with loose hair and a grey T-shirt lies awake with wide open eyes under a dark blanket, teal moonlight stripes, and above the pillow a glowing orange swirl of memory with a coffee cup falling inside it.")
R('ivo',f"Medium shot from the waist up: {IVO}. He is a terrified public speaker, jaw clenched, sweating, holding one sheet of blank paper with both hands."+DOIS)
R('maya_fala',f"Medium shot from the waist up: {MAYA}. She speaks to an audience with calm natural confidence, mouth open mid-sentence, one open hand raised in front of her, the other arm at her side."+DOIS,ref='maya')
Ob('lampada','One glowing old light bulb with a bright golden filament, radiating warm light.')
R('vera',f"Medium shot cropped at the waist, front view, large in the frame: {VERA}. An ordinary office businesswoman in a buttoned red blazer over a white shirt, NOT a superhero, no cape. She stands tall with both fists planted on her hips, chin up, proud."+DOIS)
R('vera_murcha',"Edit the reference image: one single woman, the same woman, same red blazer, same white shirt, same framing, but now she is deflated and disappointed: head lowered, sad eyes looking down, shoulders slumped, both arms hanging straight down at her sides. Only one person in the picture."+DOIS,ref='vera',e=1)
a('palco',B+f"A gigantic conference stage: {VERA} stands on a round red carpet with fists on her hips, seen from behind the crowd, and thousands of raised phones glow in the dark, her giant shadow towers on the wall behind her with the same pose.",ref='vera')
a('estatua',B+"A colossal marble statue of an anonymous hero with fists on hips cracks and collapses: large fractures glow orange, chunks of marble fall, dust, dramatic low angle.")
a('lab',B+"Three anonymous scientists in white lab coats around a table in a dark laboratory: a tall woman with a grey braid, a young man with a turban and beard, and a woman with a hijab; they stare at one glowing test tube with sceptical faces.")
Ob('frasco','One small glass laboratory vial filled with glowing orange liquid, blank label.')
Ob('dados','Two red dice tumbling in the air, with white pips.')
a('conversa',B+f"Two strangers talk across a small cafe table by a rainy window: on the left {SAM} listening warmly, on the right {KIM} talking and laughing nervously. Two cups of tea on the table.")
a('ela',B+f"{KIM} sits on the edge of her bed at night, head in both hands, cringing with embarrassment, cold teal light, empty room."+DOIS,ref='conversa')
a('ele',B+f"{SAM} sits on a night bus next to the window, smiling softly to himself, warm orange street lights on his face, no hands visible.",ref='conversa')
a('quarto',B+"A college dorm room at night split in the middle: two young male roommates lie on two separate beds back to back, each one staring worried at the ceiling, one lit teal, the other lit orange.")
Ob('vaso','One broken dark blue ceramic vase, cracked into several pieces that barely hold together, shards around it.')
Ob('vaso_ouro','One dark blue ceramic vase repaired with thick shining gold seams (kintsugi), beautiful and glowing.')
a('confessa',B+"A heavy man with a red beard, round glasses and an orange plaid shirt puts one hand on his chest and admits a mistake with moist honest eyes, warm light on his face; in the foreground, the dark silhouette of the friend who listens."+DOIS)
a('ajuda',B+f"Rainy night: a young Black man with short dreadlocks and a soaked cream sweater stands at a front door asking for help, and an elderly lady with white hair in a green cardigan opens the door, flooding him with golden light.")
a('amigos',B+"Two friends walk away side by side under one umbrella in an orange sunset street after the rain, one arm around the other's shoulder, seen from behind, wet reflections.")
a('voz',B+"A woman in her thirties with a black pixie cut and a green coat faces a bathroom mirror: she looks sad and tired, but her reflection in the mirror smiles at her with kindness, warm golden light coming from inside the mirror.")
a('multidao',B+"High view of a busy night crosswalk: dozens of people of all ages walk in different directions, and each one is inside their own small individual circle of golden spotlight, each looking down at their own clothes.")
a('garcom',B+"A waiter in a white shirt and black vest carries a tray through a dark Viennese cafe while dozens of glowing blank paper order slips swirl around his head like a storm."+DOIS)
if __name__=="__main__": print(json.dumps(L,indent=1))
