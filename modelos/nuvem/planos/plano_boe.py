E='poeira'; S='estrelas'; B='brasas'; C='chuva'; N='neve'; X='nenhum'
A=lambda p,e=E,t=None: ('a',p,e,t) if t else ('a',p,e)
L={1:"a stone prison cell in an Italian city with a narrow window, sixth century",2:"a Roman senator's toga and consul's chair in a grand hall",3:"an empty chair and a dropped laurel crown",
4:"a quill and a parchment in a prison cell",5:"an old book with a wheel on its cover glowing",6:"Muses with lyres in a dark room",7:"a great wheel of fortune",8:"lanterns",
9:"Rome at the end of the fifth century, ruined forums and churches",10:"a crown falling from an empty throne",11:"a Gothic king on a throne in Ravenna with mosaics",12:"a boy hostage in a Byzantine palace",
13:"aqueducts being repaired in Italy",14:"peaceful Italian countryside with villas",15:"a young scholar translating Greek scrolls by lamplight",16:"stacks of old manuscripts with Aristotle's name",
17:"musical instruments and numbers on a wooden table",18:"two young men in togas honored in a Roman hall",19:"a high official's seal and keys",20:"tax collectors robbing peasants",
21:"secret letters with a seal",22:"a man speaking boldly before a king",23:"a frightened senate hall",24:"a prisoner writing by candlelight",25:"a man alone with his thoughts in a cell",
26:"a majestic woman with a torn robe appearing in light in a prison",27:"a robe embroidered with Greek letters and a ladder",28:"a ladder from the earth to the stars",29:"a woman chasing away singing muses",
30:"a sick man in bed and sweet poison",31:"a man walking in circles in a small cell",32:"a woman sitting at the edge of a bed",33:"a man looking into a broken mirror",
34:"a giant wheel turning in the sky",35:"a newborn baby with nothing",36:"hands taking back golden objects",37:"a king rising on a wheel and another falling",38:"a cathedral carving of the wheel of fortune",
39:"a storm revealing a lighthouse",40:"friends leaving with bags of gold, one friend staying",41:"two friends holding hands in the rain",42:"a path climbing a hill",43:"a rich man counting coins nervously",
44:"a king surrounded by guards",45:"a sword hanging by a single hair above a man at a feast",46:"a tyrant on a throne",47:"a physician preparing medicines",48:"a medicine bottle and a book",
49:"broken pieces of a golden circle",50:"a golden light beyond clouds",51:"a prisoner looking up at the night sky",52:"a strong man and a weak shadow",53:"a man walking and another crawling",
54:"a dark figure powerless before light",55:"a prisoner free in spirit, judges chained",56:"judges in shadow, a prisoner in light",57:"a timeless eye above a road with a walking man",
58:"a man climbing toward the stars",59:"an old man mourning in public",60:"a feast with a large fish on a plate",61:"a king trembling in bed",62:"a medieval king translating a book by candlelight",
63:"a poet in paradise among lights",64:"an old Italian church with a golden ceiling",65:"a person sitting by a window thinking",66:"a heart of light inside a person",67:"three candles",
68:"a person writing in a notebook",69:"a wheel and true friends",70:"five objects: coins, a medal, a crown, a laurel and a cup",71:"a man walking out of a prison into sunlight",72:"lanterns"}
T={1:["Pavie, vers 524","BOÈCE"],11:["Ravenne","THÉODORIC"],24:["vers 524","LA CONSOLATION"],29:["livre I","LES MUSES"],
37:["livre II","LA ROUE DE LA FORTUNE"],45:["livre III","DAMOCLÈS"],52:["livre IV","LES MÉCHANTS"],62:["IXᵉ siècle","ALFRED LE GRAND"]}
EF={8:S,72:S,51:S,58:S,24:B,4:B,62:B,39:C,41:C}
P={k:A(v,EF.get(k,E),T.get(k)) for k,v in L.items()}
