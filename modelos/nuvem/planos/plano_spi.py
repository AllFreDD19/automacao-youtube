E='poeira'; S='estrelas'; B='brasas'; C='chuva'; N='neve'; X='nenhum'
A=lambda p,e=E,t=None: ('a',p,e,t) if t else ('a',p,e)
L={1:"a 17th century synagogue interior in Amsterdam with tall windows and brass chandeliers",2:"a scroll with a sentence being read aloud before a crowd of men in hats",3:"an empty chair in a synagogue",4:"an open book glowing with warm light",
5:"a stone flying through the air against a bright sky",6:"the last page of an old book with a quill",7:"lanterns",8:"Amsterdam canals with merchant ships unloading spices, 17th century",9:"a printing press with books",
10:"a merchant house on a canal in Amsterdam",11:"a whip and a closed synagogue door",12:"a candle going out in a dark room",13:"old books of philosophy stacked on a desk by a window",14:"an empty throne in the clouds fading away",
15:"a sealed document with a curse",16:"a man walking away from a city gate at dusk",17:"a torn dark coat hanging on a wall",18:"a small village by a canal with windmills",19:"glass lenses and grinding tools on a workbench",
20:"a wax seal with a rose",21:"a simple room with a bed, a pipe and a few books",22:"a university building with towers in Germany",23:"a scandalous book thrown into a fire",24:"a desk covered with manuscripts by candlelight",
25:"a book written like geometry with diagrams",26:"a triangle and a compass",27:"five doors leading to light",28:"a path from the stars down to a human heart",29:"an empty throne in the sky",
30:"the infinite universe of stars over a calm sea",31:"a hand throwing a stone",32:"a stone flying through the air",33:"a puppet with invisible strings",34:"a wine glass and a broken mirror",35:"a man looking at the gears inside a clock",
36:"a man calmly watching a thunderstorm through a window",37:"lightning over the sea studied with instruments",38:"a plant growing through a crack in stone toward the light",39:"a flame burning steadily",40:"a balance scale with a heart",
41:"a growing tree and a withering tree",42:"a person climbing upward into sunlight",43:"a person walking downward into shadow",44:"two hands joined in warm light",45:"chains and a crying face mask",
46:"a puppet tangled in its strings",47:"a hand hesitating over a letter",48:"two friends talking by a fireplace with books",49:"many people building a bridge together",50:"a small fire becoming a sun",
51:"an angry crowd with torches in a Dutch square at night",52:"a closed door with a key turned by an old man",53:"a workbench with lenses in the morning light",54:"two scholars talking by candlelight",55:"a candle burning out at dawn in The Hague",
56:"a few coats, a bed and lens tools in an empty room",57:"a book printed and carried by friends",58:"a forbidden book hidden in a chest",59:"sunlight through a window on a living plant",60:"a star shining in the night sky",
61:"the final page of an old book",62:"a telegram on a desk with a violin",63:"the harmony of planets and stars",64:"a single rose on an old book",65:"a library with busts and books",
66:"a calm lake at dawn",67:"storm clouds reflected in still water",68:"a stone held in an open hand",69:"a scale with a heart",70:"friends walking on a path at sunset",
71:"a sunrise over hills",72:"a stone and a question mark",73:"a notebook with a pen at night",74:"a map with glowing paths",75:"two people reconciling",76:"a door opening onto a bright garden",77:"lanterns",78:"a sunrise over the sea"}
T={1:["27 juillet 1656","AMSTERDAM"],10:["24 novembre 1632","SPINOZA"],20:["","CAUTE"],23:["1670","TRAITÉ THÉOLOGICO-POLITIQUE"],25:["publiée en 1677","L'ÉTHIQUE"],30:["","DEUS SIVE NATURA"],
38:["","CONATUS"],42:["la joie","PUISSANCE D'AGIR"],51:["1672","LA HAYE"],55:["21 février 1677","44 ANS"],62:["1929","EINSTEIN"]}
EF={12:X,23:B,51:B,7:S,77:S,30:S,60:S,63:S,36:C,37:C,55:X}
P={k:A(v,EF.get(k,E),T.get(k)) for k,v in L.items()}
