E='poeira'; S='estrelas'; B='brasas'; C='chuva'; N='neve'; X='nenhum'
A=lambda p,e=E,t=None: ('a',p,e,t) if t else ('a',p,e)
L={1:"a straight country road lined with plane trees in winter, a 1960 car wrecked against a tree",2:"a medal on a table next to a train ticket",
3:"an old leather bag with handwritten pages spilling out on a road",4:"a single figure under a vast starry silent sky",
5:"a man pushing a huge boulder up a steep mountain at dusk",6:"a boulder at the top of a mountain against the sky",7:"three paths branching on a hill",
8:"lanterns over the Mediterranean sea at night",9:"a poor neighborhood of white houses in Algiers by the sea in the 1910s",
10:"soldiers leaving on a ship in 1914, a woman waving",11:"a silent mother sitting at a window in a small apartment",
12:"a schoolteacher's desk in an old classroom with a blackboard",13:"a letter being written by hand at a desk",
14:"a young goalkeeper on a dusty football field at sunset",15:"a hospital bed by a window with sunlight",16:"bright sunlight on the sea and white rocks",
17:"a bright beach and a dark storm cloud at the same time",18:"Roman ruins among wild plants by the sea in spring",19:"a person swimming in a sparkling sea",
20:"a person shouting a question to a silent sky",21:"a hand reaching out toward an empty sky",22:"a person facing a huge silent wall of stars",
23:"an open book with a single line of light",24:"a man standing at the edge of a quiet sea thinking",25:"a commuter train at dawn with tired workers",
26:"an office clock, a tram, a desk, the same day repeating",27:"a person frozen in front of a screen in an office",28:"a person sitting on a bench with head down",
29:"a person climbing a ladder into the clouds",30:"a person leaping over a chasm toward a light",31:"old books of philosophy on a shelf",
32:"a person jumping into darkness",33:"a person walking on a narrow mountain ridge",34:"lanterns",35:"a person standing tall in a storm",
36:"a sunrise seen with wide eyes",37:"broken chains on the ground",38:"many colorful paths in a field",39:"a funeral procession under a blazing sun",
40:"a courtroom with judges in robes",41:"a prisoner looking at the stars through a cell window",42:"an old coastal city in quarantine with closed shutters",
43:"a doctor walking through empty streets at night with a bag",44:"a stack of books and newspapers",45:"a red flag over a crowd",
46:"two friends turning their backs to each other in a cafe",47:"a scale balancing a book and human lives",48:"a light bulb on a simple desk",
49:"a grand ceremonial hall with chandeliers",50:"an ancient Greek king laughing at the gods",51:"a man rolling a boulder up a mountain under dark clouds",
52:"a boulder rolling down a slope",53:"a man walking down a mountain path toward a boulder",54:"a man looking calmly at a boulder",
55:"a man's hand resting on a boulder",56:"grains of stone glowing on a mountain",57:"a man pushing a boulder toward a sunrise",
58:"dishes and laundry in a small kitchen",59:"a person looking out of a window at sunrise",60:"an old Roman column in winter sunlight",
61:"a small sun glowing inside a winter landscape",62:"a person breathing calmly with closed eyes by a window",63:"the sky and light through leaves",
64:"hands washing dishes in golden light",65:"three small details of a street at dusk",66:"a new path in a park",67:"a sheet of paper with three lines and a pen",
68:"a straight road in winter",69:"people helping each other in the rain",70:"a man walking down a mountain smiling at the sky",71:"lanterns over the sea"}
T={1:["4 janvier 1960","ALBERT CAMUS"],13:["1957","PRIX NOBEL"],22:["1942","LE MYTHE DE SISYPHE"],23:["la seule question sérieuse","LE SUICIDE"],
35:["la troisième réponse","LA RÉVOLTE"],39:["1942","L'ÉTRANGER"],42:["1947","LA PESTE"],44:["1951","L'HOMME RÉVOLTÉ"],
57:["il faut imaginer","SISYPHE HEUREUX"],61:["au milieu de l'hiver","UN ÉTÉ INVINCIBLE"]}
EF={4:S,8:S,22:S,34:S,41:S,71:S,35:C,69:C,68:N,61:N,60:N}
P={k:A(v,EF.get(k,E),T.get(k)) for k,v in L.items()}
