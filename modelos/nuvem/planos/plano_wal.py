E='poeira'; S='estrelas'; B='brasas'; C='chuva'; N='neve'; X='nenhum'
A=lambda p,e=E,t=None: ('a',p,e,t) if t else ('a',p,e)
L={1:"a small wooden cabin by a forest pond in New England on a summer morning in 1845",2:"the inside of a tiny cabin with a bed, a table, a desk and three chairs",
3:"a bean field next to a pond and a forest",4:"an old book on a wooden table in sunlight",5:"an old university building and a path leading into the woods",
6:"a path disappearing into a deep green forest",7:"three stones on the shore of a pond",8:"a price tag hanging on a clock",9:"lanterns on a pond at dusk",
10:"a misty pond surrounded by pine trees at sunrise",11:"pencils on a workbench in an old workshop",12:"an old 19th century pencil workshop",
13:"a man handing a key to another near a pond",14:"an old ledger with handwritten numbers",15:"tired workers walking home at dusk in a grey town",
16:"people bent over work at desks in a dark office",17:"a farmer pushing a huge barn on his back",18:"a quiet sad house at night",19:"a person stepping out of a crowd",
20:"bread, a roof, a coat and a fire",21:"planks, nails and a small cabin being built",22:"a person reading by a pond in the afternoon",
23:"an hourglass with sand made of moments of life",24:"a person weighing coins against an hourglass",25:"a car, a house and a phone tied to a clock",
26:"many different paths in a forest",27:"a thunderstorm over a forest and a small poor house",28:"two men talking at a table in a poor kitchen",
29:"a man walking away in the rain",30:"chains made of coins",31:"lanterns",32:"sunlight through leaves on a pond",33:"a person swimming in a pond at sunrise",
34:"red and black ants fighting on a woodpile",35:"frogs in a pond, ice cracking, first spring leaves",36:"corn growing at night under the moon",
37:"three wooden chairs in a cabin",38:"a pie on a kitchen table in a small town",39:"a frozen pond with men cutting blocks of ice",40:"ships carrying ice across the ocean",
41:"a pond's water flowing into a sacred river in India",42:"a hurried crowd running for a train",43:"a man reading a newspaper at breakfast",
44:"a phone with endless notifications glowing in the dark",45:"a single bowl of food on a simple table",46:"a person counting on one hand",
47:"a tax collector at a door",48:"a man in a small jail cell at night with moonlight",49:"crowds marching peacefully with candles",
50:"an empty cabin by a pond in autumn",51:"a man walking out of the woods with a bag",52:"a path worn in the grass from a cabin door to a pond",
53:"a rut deepening in a road",54:"many paths in the mind like roads",55:"a clockwork inside a simple cabin",56:"a person walking confidently toward a light",
57:"a drummer in the distance in a forest",58:"a person walking to a different rhythm in a field",59:"a forest at autumn sunset",
60:"a person breathing calmly by a window looking at trees",61:"birds on a branch, wind in leaves",62:"open hands releasing leaves",
63:"a price tag next to a clock",64:"a person sitting without a screen by a lake",65:"an organized simple wardrobe",66:"an open window with fresh air",
67:"a pond reflecting the sky",68:"two hands sharing a cup of tea",69:"lanterns over a pond"}
T={1:["4 juillet 1845","WALDEN"],3:["deux ans, deux mois","DEUX JOURS"],15:["des vies de","DÉSESPOIR"],21:["la cabane","28 DOLLARS"],
23:["le vrai prix","LA VIE"],45:["simplicité","SIMPLICITÉ"],48:["1846","DÉSOBÉISSANCE CIVILE"],50:["6 septembre 1847","LE DÉPART"]}
EF={9:S,31:S,69:S,36:S,48:S,27:C,29:C,39:N}
P={k:A(v,EF.get(k,E),T.get(k)) for k,v in L.items()}
