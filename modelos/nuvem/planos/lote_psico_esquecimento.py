"""Desenhos do vídeo 3 (esquecimento) em HQ, elenco próprio. Uso: python lote_psico_esquecimento.py > projetos/psico-esquecimento/lote.json"""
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
YARA="a young Brazilian woman with a big curly brown ponytail, brown skin and round gold earrings, wearing a turquoise knitted sweater"
KAI="a Japanese teenage boy with messy bleached hair and a navy blue school blazer with an open collar"
MARGE="an elderly woman with short curly white hair, red cat-eye glasses and a purple cardigan"
BO="a big muscular man in his thirties with a shaved head and a thick black beard, wearing a forest green flannel shirt"
HOMEM="an anonymous 1880s scholar seen strictly from behind, dark frock coat, his face is not visible"
R('brian2',"Medium shot from the waist up, front view: the same man as in the reference, short dark brown hair and trimmed beard, now wearing a wine-red knitted sweater, warm smile, one open palm raised beside him."+DOIS,ref='../psico-zeigarnik/arte/brian.png')
R('yara',f"Medium shot from the waist up, front view: {YARA}. She proudly hugs a thick closed blank book against her chest with both arms, confident smile."+DOIS)
R('yara_vazia',"Edit the reference image: the same woman, same clothes, same brown skin tone, same lighting and same framing, still hugging the book, but now she looks lost and puzzled: both eyes wide open with clearly drawn irises and pupils looking up to one side, eyebrows raised high, mouth slightly open, trying to remember something and failing.",ref='yara',e=1)
R('yara_forca',f"Medium shot from the waist up, front view: {YARA}. Eyes closed tight in enormous mental effort, both index fingers pressed on her temples, teeth clenched."+DOIS,ref='yara')
a('yara_some',B+f"{YARA} sits at a desk with an open book at night; from the back of her head hundreds of glowing orange paper fragments break off and fly away into the dark like burning leaves."+DOIS,ref='yara')
a('yara_rele',B+f"{YARA} lies on a bed and lazily reads a book with a satisfied smile, warm lamp, highlighter pen in one hand, the pages are glowing pleasantly yellow."+DOIS,ref='yara')
a('yara_fecha',B+f"{YARA} at a desk with a CLOSED book pushed away, writes by hand on a blank sheet with fierce concentration, golden sparks flying from the pen."+DOIS,ref='yara')
a('yara_corda',B+f"{YARA} pulls a heavy glowing golden chest out of a deep dark well with a rope, straining with all her strength, feet against the stone edge."+DOIS,ref='yara')
a('ebb',B+f"A small German study room in the 1880s at night, oil lamp, tall window: {HOMEM}, sits at a desk covered with hundreds of small blank paper cards, a pocket watch next to them.")
a('ebb_anda',B+f"{HOMEM}, walks alone back and forth in a dark room while hundreds of glowing blank paper cards circle around him like a storm.")
a('alemanha',B+"Wide night view of a German university town in the 1870s: half-timbered houses, church tower, horse carriage, gas lamps, orange windows, teal sky, light fog.")
a('penhasco_mem',B+"A gigantic steep cliff of dark rock drops into the sea at dusk and then continues as a long flat coastline; glowing orange paper sheets fall over the edge like a waterfall, very wide view.")
a('mar_calmo',B+"One small glowing golden lantern floats safely on a calm dark teal sea at dawn, long flat horizon, warm reflection.")
a('amsterda',B+"Night canal in modern Amsterdam: narrow gabled houses with warm windows, bridge with bicycles, reflections, one small lit laboratory window high up.")
a('dormindo',B+"A sleeping man with a shaved head and a thick black beard in a dark bedroom, moonlight; above him glowing golden threads weave loose papers together into a solid book.")
a('biblioteca',B+f"A crowded university library at night: rows of students highlight their books with glowing yellow pens; {KAI} in the front yawns with a proud smile, a mountain of highlighted books next to him.")
a('armadilha',B+"A huge rusty bear trap wide open on a dark floor, and in its center, as bait, one open book glowing with cozy golden light.")
a('prova_kai',B+f"{KAI} in a dark exam hall stares at one blank sheet of paper in panic, sweat drops, a giant closed book with chains floats in the dark above him."+DOIS)
R('kai',f"Medium shot from the waist up, front view: {KAI}. Panic: both hands grabbing his bleached hair, wide eyes, teeth clenched."+DOIS)
R('kai_bem',f"Medium shot from the waist up, front view: {KAI}. He is calm and proud, a confident closed-mouth smile, his left arm hangs relaxed at his side, his right hand gives a thumbs up in front of his chest, nothing touches his hair."+DOIS,ref='kai',e=.4,s=47)
R('marge',f"Medium shot from the waist up, front view: {MARGE}. A strict but kind teacher, she raises one index finger, the other hand on her hip."+DOIS)
R('bo',f"Medium shot from the waist up, front view: {BO}. He wears big headphones, eyes closed, enjoying the sound, one hand on the headphones, the other arm at his side."+DOIS)
a('estilos',B+"Three anonymous students in three separate glowing booths side by side in a dark hall: one looks at floating pictures, one listens to sound waves, one touches a clay model; each booth has a different light color: orange, teal, violet.")
a('desaba',B+"A tall elegant tower built only of colored books and cardboard collapses in a dark city, dust, dramatic low angle, tiny silhouettes run away.")
a('caminho',B+"A dark brain-shaped forest seen from above: a glowing golden path is being walked by one tiny person, and the path grows wider and brighter behind their steps.")
a('ponte',B+f"{BO} hammers a new plank into a long wooden rope bridge across a dark canyon, golden light at the far side."+DOIS)
a('calendario_vida',B+f"{MARGE} waters a small glowing golden tree growing out of an open book in a dark greenhouse, warm light on her face, contented smile."+DOIS,ref='marge')
a('noite_cram',B+f"{KAI} at four in the morning buried under a mountain of books and empty cups, dark circles under his eyes, harsh teal computer light."+DOIS,ref='kai')
a('mapa',B+"Two hands unroll an old blank parchment map on a dark table; a glowing orange line in the shape of a steep falling curve that flattens out is drawn across it, and golden pins mark points on it. The two hands belong to the same person.")
# objeto: o ASSUNTO primeiro e o estilo depois (com o estilo na frente o modelo desenha vidro/vaso)
Es=" Drawn as prestige modern American comic book art: thick black ink outline, fine ink hatching, digitally painted colors, warm orange light from one side and cold teal light from the other. Isolated and centered on a completely plain flat pure white background, no shadow on the ground, no hands, no table, nothing else in the picture."
Ob=lambda n,p,s=31:a(n,p+Es,768,768,s)
Ob('livro','One thick closed old book with a plain dark red leather cover, blank cover without any title.')
Ob('livro_aberto','One open thick book lying open, its two pages are completely blank and glow golden.')
Ob('marcador','One fat yellow highlighter pen lying diagonally with its cap off.')
Ob('cartas','A fan of five blank cream-colored paper cards.')
Ob('ampulheta','One old wooden hourglass with glowing orange sand running down.')
Ob('fone','One pair of big black over-ear headphones with teal ear cushions.')
Ob('olho','One pair of round black-rimmed glasses with orange lenses.')
Ob('mao_barro','One lump of wet brown clay shaped by hand into a simple spiral.')
Ob('lua','One golden crescent moon with two small dark teal clouds in front of it.')
if __name__=="__main__": print(json.dumps(L,indent=1))
