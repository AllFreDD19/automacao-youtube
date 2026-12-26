# Le Disciple — Tchouang-tseu (natureza). Tchouang-tseu: NUNCA em animação; só pintura antiga real. Animações: borboleta, tartaruga, árvore, rio, montanhas chinesas.
E='poeira'; S='estrelas'; X='nenhum'
A=lambda p,e=E,t=None: ('a',p,e,t) if t else ('a',p,e)
BF="a butterfly fluttering over flowers at dawn, Chinese landscape"
LR="a golden laurel wreath on a stone pedestal"
L={1:BF,2:"a sleeper waking up under a tree, silhouette",3:"a butterfly reflected in still water as a human silhouette",4:"an old Chinese scroll unrolled",5:"three oil lamps on a stone path",6:"a crown left on a riverbank",7:"a huge gnarled old tree alone on a hill",8:"a bronze basin and a drumstick",9:LR,10:"misty Chinese mountains with pine trees at dawn",
11:"armies of the Warring States in mist, silhouettes",12:"an old Chinese scroll unrolled",13:"two envoys in robes walking toward a river, silhouettes",14:"a fisherman sitting with his back turned by a river, silhouette",15:"a sacred tortoise shell in a precious box in a temple",16:"two envoys bowing and leaving, silhouettes",17:"a tortoise walking in the mud by a river",
18:"a huge gnarled old tree alone on a hill",19:"a carpenter walking past a giant oak, silhouette",20:"a gnarled twisted trunk",21:"a giant ancient tree with travellers resting in its shade, silhouettes",22:"tools of a carpenter on a bench",23:"an empty bowl",24:"busy people rushing, silhouettes",25:"a felled tree and a standing gnarled tree",26:LR,
27:"a visitor arriving at a simple house, silhouette",28:"a man sitting on the ground beating a basin and singing, silhouette",29:"two friends talking under a willow, silhouettes",30:"mist rising from a valley",31:"four seasons of the same tree",32:"a river flowing between rocks",33:"a butterfly landing on an open hand",34:"clouds changing shape",35:"rain falling on a quiet pond",36:"misty Chinese mountains with a small hermitage",37:BF}
T={1:["Tchouang-tseu","le rêve du papillon"],11:["IVe s. av. J.-C.","Royaumes combattants"],15:["la tortue sacrée",""],22:["« l'utilité","de l'inutile »"]}
EF={4:X,5:X,6:X,8:X,9:X,12:X,15:X,20:X,22:X,23:X,26:X,35:'chuva'}
P={k:A(L.get(k,BF),EF.get(k,E),T.get(k)) for k in range(1,38)}
M={2:5,10:1,33:14}; M_DE='proprio'
FOTOS={}
