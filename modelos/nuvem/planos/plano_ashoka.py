# Impérios — Ashoka (epico, antigo). Ashoka/Chandragupta: NUNCA em animação; só obra/foto real. Animações: Ganges, Pataliputra, Kalinga, elefantes de guerra, colunas (sem pagodes chineses).
E='poeira'; S='estrelas'; X='nenhum'
A=lambda p,e=E,t=None: ('a',p,e,t) if t else ('a',p,e)
GA="the wide Ganges river at golden hour with ancient Indian wooden boats and palm trees, no people"
LR="a golden laurel wreath on a stone pedestal"
L={1:"an ancient Indian battlefield at dusk with war elephants, silhouettes",2:"an inscription carved on a large rock in ancient script",3:"a map of ancient India glowing",4:"a stone sculpture of four lions back to back",5:"war elephants crossing a river, silhouettes",6:"a door opening onto light",7:LR,8:GA,
9:"an ancient Indian army with war elephants and chariots, silhouettes",10:"an ancient Indian city of wooden palaces and walls by a great river at dusk",11:"a royal throne under a parasol in an ancient Indian palace, empty",12:"a dark palace corridor with a sword on a table",13:"war elephants and soldiers advancing toward a coastal kingdom, silhouettes",14:"a battlefield after the battle with smoke at sunset, silhouettes",15:LR,
16:"an inscription carved on a large rock in ancient script",17:"a long line of captives walking, silhouettes",18:"a lone figure kneeling on a battlefield at dusk, silhouette",19:"a teacher with students and a parent being honoured, silhouettes",20:"a polished stone pillar with a lion on top in a field",21:"travellers resting under shade trees beside a well on a road, silhouettes",22:"Buddhist monks walking toward a ship at sea, silhouettes",
23:"a polished pillar standing alone in ruins at dusk",24:"a funeral pyre by the river at night",25:"a general raising a sword before soldiers, silhouettes",26:"an inscription on a stone pillar covered by vines",27:"ancient script letters carved on stone",28:"villagers walking past an ancient stone pillar, silhouettes",29:"a scholar studying copies of inscriptions by candlelight, 1837, silhouette",30:"light revealing letters on a stone pillar",31:"a wheel with twenty-four spokes glowing",32:"a sword laid down at the foot of a pillar",33:"terracotta warriors in rows in dim light",34:LR}
T={9:["~320 a.C.","Chandragupta Maurya"],13:["~261 a.C.","la guerra de Kalinga"],17:["edicto XIII","150.000 deportados · 100.000 muertos"],29:["1837","James Prinsep"]}
EF={2:X,4:X,6:X,7:X,15:X,16:X,26:X,27:X,30:X,31:X,34:X,24:'brasas',14:'brasas',29:S}
P={k:A(L.get(k,GA),EF.get(k,E),T.get(k)) for k in range(1,35)}
M={23:7,11:18}; M_DE='proprio'
FOTOS={4:1,31:1,17:2,22:3,20:4,28:5,3:6}
