# Impérios — Átila (epico, antigo). Átila, Honória, Aécio, Leão: NUNCA em animação; só obra real. Animações: estepes, cavaleiros anônimos, Aquileia, laguna.
E='poeira'; S='estrelas'; X='nenhum'
A=lambda p,e=E,t=None: ('a',p,e,t) if t else ('a',p,e)
ST="the endless grass steppe at dusk with a herd of horses and felt tents, no people"
LR="a golden laurel wreath on a stone pedestal"
L={1:"a gold ring with a seal on a sealed letter by candlelight",2:"a map of the Western Roman Empire torn in half",3:"a horde of horsemen riding across the steppe at dusk, silhouettes",4:"Roman city walls at dusk with smoke on the horizon",5:"a door opening onto light",6:LR,7:ST,
8:"horsemen with bows riding across the steppe, silhouettes",9:"horse archers on a ridge at sunset, silhouettes",10:"a column of Gothic refugees crossing a great river, silhouettes",11:"two thrones side by side in a wooden hall",12:"a single empty throne in a wooden hall with a sword",13:"Constantinople with its walls and domes at sunset",14:"chests of gold coins being loaded on wagons",15:"a wooden cup and a wooden plate among silver dishes on a feast table",16:LR,
17:"a sealed letter and a gold ring on a velvet cushion",18:"a horde crossing the Rhine river at dawn, silhouettes",19:"Roman legionaries with shields in formation, silhouettes",20:"a vast battle on a plain between horsemen and Roman soldiers, silhouettes",21:"a battlefield at dusk with smoke and a fallen banner",22:"a Roman city burning at night",23:"refugees rowing small boats to marshy islands in a lagoon, silhouettes",
24:"the gates of a Roman city in Italy at dawn",25:"a procession of Roman envoys on a riverbank, silhouettes",26:"a papal tiara and a crosier on a table",27:"a horde turning back toward the mountains, silhouettes",28:"a sick camp with smoke and empty wagons",29:"a wedding feast hall at night, empty, candles burning low",30:"three nested coffins of gold, silver and iron",31:"a river at night flowing over a hidden grave",32:"ruins of a wooden palace in the grass",33:"a name carved in stone fading",34:"the Roman Forum in ruins at sunset",35:LR}
T={1:["450","el anillo de Honoria"],11:["434","Bleda y Atila"],20:["451","Campos Cataláunicos"],22:["452","Aquilea"],29:["453",""]}
EF={1:X,2:X,5:X,6:X,11:X,12:X,15:X,16:X,17:X,26:X,30:X,33:X,35:X,22:'brasas',21:'brasas',29:S,31:S}
P={k:A(L.get(k,ST),EF.get(k,E),T.get(k)) for k in range(1,36)}
M={26:8,25:11,27:9,3:14,32:16,33:10}; M_DE='proprio'
FOTOS={}
