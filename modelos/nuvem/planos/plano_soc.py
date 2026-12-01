E='poeira'; S='estrelas'; B='brasas'; C='chuva'; N='neve'; X='nenhum'
A=lambda p,e=E,t=None: ('a',p,e,t) if t else ('a',p,e)
L={1:"an ancient Athenian prison cell with stone walls, a shaft of spring light, a clay cup on a bench",2:"friends in ancient Greek robes weeping in a dim stone room, seen from behind",
3:"an empty writing tablet and a stylus never used",4:"two question marks carved in marble",5:"the Parthenon on the Acropolis at sunrise",
6:"the temple of Apollo at Delphi on a mountainside",7:"an open prison door at night with a small boat waiting",8:"lanterns over Athens at night",
9:"an ancient Athenian street with stone houses and a sculptor's workshop",10:"the Parthenon under construction with scaffolds",
11:"a stone mask with a snub nose and a big beard on a table",12:"worn bare footprints on a dusty road and an old cloak",13:"ancient soldiers' bronze helmets and spears",
14:"a hoplite camp in the snow",15:"a calm walker among retreating soldiers in a chaotic battle",16:"a young man climbing the sacred way to Delphi",
17:"a priestess sitting on a tripod in smoke inside a temple",18:"a riddle carved in stone at a temple entrance",19:"politicians in togas arguing in an assembly",
20:"poets reciting verses in a theater",21:"craftsmen at work in potters' and bronze workshops",22:"a small oil lamp shining in a dark room",
23:"an open hand holding nothing",24:"a seed opening in the soil",25:"a crowd shouting opinions in a market square",26:"two people talking calmly under an olive tree",
27:"a long stone colonnade where people walk and talk",28:"a winding path leading up a hill",29:"a midwife's hands holding a newborn by lamplight",
30:"a light coming out of a clay vessel",31:"the steps of a law court in Athens",32:"a confident young man walking to court",33:"gods arguing on Mount Olympus in the clouds",
34:"a man hurrying away through a colonnade",35:"words carved above the entrance of a temple",36:"a single candle",37:"angry men leaving a market square",
38:"a fleet of burning warships",39:"soldiers and tyrants in a dark assembly",40:"a crowd pointing fingers in a city square",41:"an ancient theater full of laughing spectators",
42:"a basket hanging in the air on a stage",43:"a comic mask and a tragic mask",44:"rumors flying like birds over a city",45:"three men writing an accusation on a tablet",
46:"a temple with closed doors and young men listening outside",47:"a scribe writing a dialogue on a scroll",48:"a speaker's stand in an ancient court with 500 jurors",
49:"a mirror reflecting a face in light",50:"bronze voting tokens falling into two urns",51:"a ship leaving into exile",52:"a few silver coins on a table",
53:"a sacred ship with garlands sailing to a sacred island",54:"friends with coins and a guard in the shadows",55:"two silhouettes talking in a prison cell at dawn",
56:"great stone tablets of the laws standing like guardians",57:"an empty road leading out of the city",58:"a straight line drawn in the sand",
59:"a woman with a baby leaving a prison crying",60:"the sun setting behind mountains",61:"a guard holding a clay cup",62:"friends covering their faces with their cloaks",
63:"a figure lying under a cloak, seen from far",64:"a rooster on an altar of the temple of healing",65:"a smile carved in old marble",66:"a temple of medicine with snakes on a staff",
67:"a question mark of light in the night sky",68:"a person sitting alone thinking at a window",69:"a calm lake reflecting the sky",70:"a sunrise over an old notebook",
71:"a crack in a stone revealing light",72:"two people talking at a table",73:"an evening candle by a bed",74:"a quiet night sky",
75:"old scrolls flying through time and becoming books",76:"two hands passing a lamp",77:"lanterns over the Acropolis"}
T={1:["399 av. J.-C.","ATHÈNES"],17:["Delphes","LA PYTHIE"],23:["Socrate","JE NE SAIS RIEN"],29:["l'art d'accoucher les esprits","MAÏEUTIQUE"],
35:["temple de Delphes","CONNAIS-TOI"],41:["423 av. J.-C.","LES NUÉES"],49:["une vie sans examen","NE VAUT PAS"],64:["les dernières paroles","ASCLÉPIOS"]}
EF={8:S,36:S,74:S,77:S,73:B,22:B,38:B,67:S}
P={k:A(v,EF.get(k,E),T.get(k)) for k,v in L.items()}
