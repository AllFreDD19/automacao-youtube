# Impérios — Qin Shi Huang (epico). Reais: fotos (Openverse/Commons) e museus. O imperador (pessoa real) nunca em animação.
E='poeira'; S='estrelas'; B='brasas'; X='nenhum'
A=lambda p,e=E,t=None: ('a',p,e,t) if t else ('a',p,e)
L={1:"Chinese farmers digging a well in a dry field in 1974, shovels and baskets",2:"a dry farmland near a Chinese city with withered crops",3:"cracked dry earth and dead crops under a hot sun",
4:"a shovel hitting a hard object in the earth",5:"a fragment of baked clay in the soil",11:"a dragon throne in an ancient Chinese palace hall",13:"an hourglass beside an ancient Chinese bronze vessel",
14:"three lanterns over an ancient map of China",15:"a small crown on a huge throne",16:"a glowing pill on a jade plate",17:"a sealed tomb mound covered with trees at dusk",
18:"a sealed bamboo scroll",19:"a lantern over a map of ancient China",20:"ancient China with seven kingdoms on a map",21:"seven banners of rival kingdoms on a hill",
22:"a patchwork map of warring kingdoms",23:"armies clashing in a valley under banners",25:"a western kingdom fortress in the mountains",27:"a boy king seated on a large throne",
28:"a young king looking at a map by lamplight",29:"powerful ministers whispering behind a young king",30:"a young ruler standing up before his court",
32:"six kingdoms' banners falling one by one",33:"a unified map of China glowing",34:"a crown of a new emperor",35:"Chinese characters for first emperor carved in stone",
36:"a line of thrones disappearing into the future",37:"a sword placed beside a brush and a scale",38:"a vast empire drawn on silk",39:"many different scripts merging into one",
40:"ancient Chinese characters carved on bamboo strips",41:"ancient Chinese spade coins and bronze weights",45:"thousands of workers building a wall on mountains",
46:"an iron fist above scrolls",47:"burning bamboo books in a courtyard",48:"a historian writing with a brush by lamplight",49:"a frightened crowd bowing before soldiers",
50:"a map of China glowing with the name of a kingdom",51:"ancient characters forming the name of a land",52:"a lantern on a doorstep",53:"a shadow of death behind a throne",
54:"a skull-shaped shadow over a palace",55:"an envoy unrolling a map before a king, a dagger hidden inside",56:"a king running around a pillar, a sword drawn",
57:"many palaces connected by covered walkways at night",59:"alchemists with furnaces and potions",60:"ships sailing into a misty eastern sea",61:"an empty sea horizon",
62:"a pill of liquid silver metal",64:"an emperor's cup with silver liquid",65:"a poison symbol made of silver drops",66:"a royal procession of carriages on a long road",
67:"a carriage stopped under the moon",68:"two conspirators whispering in a tent",69:"a closed royal carriage with curtains",70:"a procession of carriages traveling at night",
71:"officials bowing before a closed carriage",72:"carts loaded with salted fish behind a royal carriage",73:"a forged imperial edict with a seal",75:"a palace burning, rebels with torches",
76:"rebel armies marching",78:"rows of clay soldiers underground",79:"workers building a giant tomb",80:"seven hundred thousand workers like ants",92:"a lantern over a map of China",
93:"a tree-covered tomb mound under the stars",95:"an underground palace with rivers of silver and a painted sky",96:"hidden crossbows aimed at a dark corridor",97:"an old scroll legend",
99:"silver rivers glowing under the earth",100:"a locked bronze door underground",101:"colors peeling off a clay soldier",102:"a warning sign of poison silver",
104:"a clay soldier and an empty throne",105:"a dynasty's banner fading",106:"crowds visiting rows of clay soldiers"}
T={1:["marzo de 1974","cerca de Xi'an"],11:["259 – 210 a.C.","Qin Shi Huang"],20:["475 – 221 a.C.","los Reinos Combatientes"],27:["246 a.C.","Ying Zheng, rey a los 13 años"],
33:["221 a.C.","China unificada"],37:["primer secreto","la unificación"],47:["213 a.C.","la quema de libros"],54:["segundo secreto","la inmortalidad"],
66:["210 a.C.","la muerte del emperador"],76:["206 a.C.","cae la dinastía Qin"],84:["unos 8.000","guerreros de terracota"],93:["último secreto","la tumba cerrada"]}
EF={23:B,45:E,47:B,75:B,14:S,17:S,19:S,52:S,67:S,70:S,92:S,93:S}
P={k:A(L.get(k,"an ancient Chinese scroll"),EF.get(k,E),T.get(k)) for k in range(1,107)}
FOTOS={6:6,7:5,8:3,9:8,10:14,81:23,82:15,83:4,84:11,85:7,86:12,87:9,89:17,90:13,91:1,94:19,103:10,106:2}
M={12:69,24:43,26:35,31:32,42:51,43:50,44:24,58:98,63:95,74:17,77:13,88:24,98:95}
