# Le Disciple — Démocrite (aprendizado). Démocrite/Héraclite/Hippocrate: NUNCA em animação; só obra real. Animações: átomos, poço, Abdera, estrelas.
E='poeira'; S='estrelas'; X='nenhum'
A=lambda p,e=E,t=None: ('a',p,e,t) if t else ('a',p,e)
AT="glowing atoms and particles floating in a dark void"
LR="a golden laurel wreath on a stone pedestal"
L={1:"two ancient Greek theatre masks, one laughing and one crying",2:"two ancient Greek theatre masks, one laughing and one crying",3:AT,4:"a question mark made of tiny glowing particles",5:"three oil lamps on a stone path",6:"a calm sea at dawn",7:"a small cloud of worries floating away",8:LR,9:"an ancient Greek coastal town with white houses at dawn",
10:"an ancient Greek town by the sea in Thrace with walls",11:"an ancient ship sailing toward Egyptian pyramids",12:"two Greek men talking under an olive tree, silhouettes",13:"a stone being cut in two, then into smaller and smaller pieces",14:AT,15:"colours dissolving into tiny particles",16:"a deep stone well with light at the bottom",
17:"an ancient Greek man looking at the sea, silhouette",18:"a calm lake reflecting a clear sky",19:"a small simple table with bread and olives",20:"a ladder too tall reaching into the clouds",21:"a man looking over a wall at his neighbour's garden, silhouette",22:"a poor fisherman smiling on a beach, silhouette",23:"a cup of water in morning light",24:LR,
25:"two ancient Greek theatre masks, one laughing and one crying",26:"townspeople gathered at a city gate, silhouettes",27:"two old men talking in a garden, silhouettes",28:"a crowd running after coins in a square, silhouettes",29:"people climbing over each other for a crown, silhouettes",30:"a tiny worried figure seen from very far away",31:"the earth seen from the stars",32:"a smile made of stars",33:"a river flowing between stones",34:"an ancient Greek coastal town at sunset"}
T={10:["~460 av. J.-C.","Abdère"],14:["atomos","« insécable »"],18:["l'euthymie",""]}
EF={3:S,4:S,14:S,31:S,32:S,1:X,2:X,5:X,8:X,13:X,15:X,16:X,19:X,23:X,24:X,25:X}
P={k:A(L.get(k,AT),EF.get(k,E),T.get(k)) for k in range(1,35)}
M={1:3,2:8,28:1,10:16,17:10,12:2,33:18,25:9}; M_DE='proprio'
FOTOS={}
