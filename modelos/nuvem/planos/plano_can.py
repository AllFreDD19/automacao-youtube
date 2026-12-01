E='poeira'; S='estrelas'; B='brasas'; C='chuva'; N='neve'; X='nenhum'
A=lambda p,e=E,t=None: ('a',p,e,t) if t else ('a',p,e)
L={1:"18th century Lisbon churches full of candles on a feast morning, the river Tagus behind",2:"18th century buildings collapsing and fire spreading in a port city",
3:"a ruined baroque city with smoke over the river and a giant wave",4:"a crowd of survivors looking up at a smoky sky",
5:"a country house near a lake and mountains in Switzerland, a candle in a study window",6:"an 18th century book with a quill and inkwell",
7:"crowds reading small books in an 18th century bookshop",8:"a golden city in the mountains",9:"lanterns",10:"a road winding into the world",
11:"an 18th century German castle with a small garden",12:"a teacher in a powdered wig lecturing a young man in a castle library",
13:"a pair of old spectacles on a big nose shaped stone",14:"a clock mechanism with gears",15:"planets and stars arranged in perfect harmony",
16:"a candle of hope and a cold stone wall",17:"a young couple kissing behind a folding screen in a castle",18:"a young man thrown out of a castle gate",
19:"two 18th century armies in perfect lines with drums and flags",20:"burning villages after a battle",21:"a kind man offering bread in a Dutch street",
22:"a ship in a terrible storm at sea",23:"a man drowning in waves while a sailor climbs on deck",24:"a dark sea at night",
25:"a sick man in rags in a street",26:"ruins and fires of a city after an earthquake",27:"a crowd watching a public ceremony with hooded inquisitors",
28:"lanterns",29:"a ship crossing the Atlantic",30:"travelers telling stories around a campfire",31:"an old woman telling a story by a fire",
32:"golden valleys with roads paved with gold and gems in the Andes",33:"a peaceful temple of light with smiling people",34:"a perfect valley seen from a mountain",
35:"two travelers leaving a golden valley with red sheep loaded with gold",36:"a person looking away from a paradise",37:"a sugar plantation with a mill under a tropical sky",
38:"broken chains and a sugar mill",39:"a scale weighing sugar and chains",40:"a young man weeping on a road",41:"18th century merchant ships loaded with sugar barrels",
42:"sugar cubes on a silver tray casting dark shadows",43:"merchants flattering a rich traveler",44:"gondolas in Venice and Paris rooftops",
45:"travelers reunited on a road",46:"a small farm near Constantinople with domes on the horizon",47:"a teacher talking endlessly at a dinner table",
48:"a ship sailing to Egypt with mice in the hold",49:"a door closing on visitors",50:"an old man offering fruit and coffee in a garden",
51:"a man walking home thoughtfully at dusk",52:"hands working in a vegetable garden",53:"an open book with a sentence glowing",
54:"people working together on a small field",55:"two extremes on a scale balanced",56:"people baking pastries and washing linen together",
57:"a lively small farm at work",58:"a village with new houses, watchmakers' workshops and drained marshes",59:"a garden with a path leading to the world",
60:"newspapers and worries flying in the wind",61:"a house, family and a neighborhood street",62:"a notebook with two columns",63:"a small project on a work table",
64:"calm hands working",65:"cooking, gardening and fixing things in a home",66:"an old man planting a tree",67:"a garden at sunrise",68:"lanterns over a garden"}
T={1:["1er novembre 1755","LISBONNE"],6:["1759","CANDIDE"],12:["le précepteur","PANGLOSS"],15:["Leibniz","LE MEILLEUR DES MONDES"],
32:["le pays de l'or","ELDORADO"],37:["Surinam","LE PRIX DU SUCRE"],52:["il faut cultiver","NOTRE JARDIN"],58:["Ferney","VOLTAIRE"]}
EF={2:B,20:B,26:B,9:S,28:S,68:S,22:C,24:C,5:S}
P={k:A(v,EF.get(k,E),T.get(k)) for k,v in L.items()}
