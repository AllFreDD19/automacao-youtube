# Impérios — Haití (epico/atual). Pessoa real nunca em animação: Toussaint, Dessalines etc. só em obra real (M);
# atualidade: fotos reais (FOTOS) quando houver; animações só com lugares, objetos e multidões anônimas.
E='poeira'; S='estrelas'; B='brasas'; X='nenhum'; C='chuva'
A=lambda p,e=E,t=None: ('a',p,e,t) if t else ('a',p,e)
PAP="a hillside Caribbean capital city of colorful concrete houses by a bay"
L={1:"a calendar page reading December 2026 on a wall with bullet holes",2:PAP+", smoke rising from one neighborhood",3:"armored vehicles and soldiers in helmets advancing on a narrow street, seen from behind",
4:"families fleeing on foot carrying bags and mattresses on their heads",5:"a city street blocked by burning tires and barricades",6:"a Caribbean island seen from above, mountains and sea",
7:"broken chains lying on the ground under a tropical sunrise",8:"a revolutionary army of former slaves with flags facing a European army with muskets",9:"an old map of the Caribbean with a candle",
10:"a heavy chest of gold coins chained to a small island",11:"a dark presidential residence on a hill at night",12:"soldiers and a ballot box in fog",13:"a door half open with light behind it",
14:"a golden laurel wreath on a stone pedestal",15:"an 18th century sailing ship arriving at a Caribbean port",16:"18th century sugar plantations and a colonial town on a Caribbean island",
17:"barrels of sugar and sacks of coffee piled in a colonial port",18:"European merchant ships loading sugar",19:"enslaved workers cutting sugarcane under a burning sun, seen from far",
20:"a few planters' mansions surrounded by vast fields full of workers",21:"torches in the night over a plantation, an uprising beginning",22:"drums and torches in a forest clearing at night",
23:"battles in tropical hills with smoke and cannon fire",24:"a stone fortress prison in snowy mountains",25:"rebel fighters marching in the mountains",26:"a sick and exhausted European army retreating to the ships",
27:"a crowd celebrating under a new flag at sunrise in 1804",28:"green mountains of Haiti rising from the sea",29:"coins falling on a scale",30:"a fleet of French warships with cannons facing a Caribbean coast",
31:"a royal decree sealed with wax on a table in a palace",32:"a parchment of recognition signed with a quill",33:"cannons pointed at a small harbor town",34:"a mountain of coins towering over a small poor village",
35:"bankers counting money in a 19th century bank",36:"a ledger book with endless pages of payments",37:"newspapers stacked on a desk",38:"an empty schoolhouse and an unfinished road",
39:"a long scar on old wood",40:"early 20th century warships in a Caribbean bay",41:"a dark palace with guards in sunglasses",42:"an empty presidential chair in a dim hall",
43:"a city collapsing in an earthquake, dust rising",44:"ruined houses and dust over a city at dusk",45:"a collapsed white palace with a broken dome",46:"aid planes and tents in a field",
47:"a golden laurel wreath on a stone pedestal",48:"storm clouds gathering over a city",49:"narrow alleys of a poor neighborhood at night",50:"shadowy figures exchanging money and guns behind a building",
51:"a puppet cutting its own strings",52:"a door slammed shut",53:"a hillside residence at night with armed silhouettes approaching",54:"police tape and a dark gate",55:"files and folders piling up unsolved",
56:"an empty presidential chair",57:"an empty parliament with dust on the seats",58:"a ballot box covered with cobwebs",59:"an official desk with no one behind it",60:"many separate street gangs merging into one crowd, silhouettes",
61:"graffiti on a wall of a poor neighborhood",62:"an armed man's silhouette on a rooftop at dusk",63:"a police station burning at night",64:"an empty prison yard with open gates",
65:"an airplane circling unable to land",66:"a round table with nine empty chairs",67:"a city map with most of it shaded dark",68:"many candles lit for the dead",
69:"a roadblock with armed men collecting tolls",70:"crowds of displaced people in a camp of tents",71:"foreign police in uniforms getting off a plane",72:"a small group of armored cars on a big dangerous road",
73:"a large council table with flags and microphones",74:"soldiers in helmets preparing equipment",75:"an hourglass running out beside a folded flag",76:"a lone office with a light on at night",
77:"military cargo plane landing at an airport",78:"soldiers of many countries standing in a row, seen from behind",79:"a mostly empty military camp",80:"a gang barricade in flames",
81:"an ambush on a road in the hills, smoke and a damaged truck",82:"a ballot box pushed further down a long road",83:"a long road to a distant ballot box",84:"a city at dusk with smoke",
85:"a chessboard with soldiers and empty squares",86:"two centuries of history drawn as a cracked wall",87:"young men with nothing to do on a street corner",88:"crates of guns arriving by boat at night",
89:"soldiers clearing a street",90:"an empty school and an empty police station in a cleared street",91:"soldiers advancing slowly through a neighborhood",92:"a soldier standing guard at a checkpoint",
93:"civilians hiding behind a wall during gunfire",94:"people watching soldiers pass, hopeful and cautious",95:"the Haitian revolutionary flag waving at sunrise",96:"children walking to school on a quiet street at sunrise",
97:"an open book with blank pages",98:"a golden laurel wreath on a stone pedestal",99:"a Caribbean sunset over the sea"}
T={1:["2 de diciembre de 2026","Carrefour, Puerto Príncipe"],27:["1 de enero de 1804","independencia"],31:["1825","150 millones de francos"],
41:["1957–1986","los Duvalier"],43:["12 de enero de 2010","terremoto"],53:["7 de julio de 2021","asesinato de Jovenel Moïse"],61:["Viv Ansanm","«vivir juntos»"],
67:["ONU","~90 % de Puerto Príncipe"],68:["2024","más de 5.600 muertos"],73:["septiembre de 2025","Fuerza de Supresión de Pandillas"],
77:["abril de 2026","llegan las primeras tropas"],82:["18 de julio de 2027","nuevas elecciones"],91:["diciembre de 2026","la ofensiva continúa"]}
EF={21:B,22:B,23:B,63:B,80:B,5:B,43:E,44:E,11:S,53:S,49:S,88:S,99:X,1:X,9:X,29:X,31:X,32:X,36:X,37:X,58:X,66:X,67:X}
P={k:A(L[k],EF.get(k,E),T.get(k)) for k in range(1,100)}
M={8:5,16:30,17:24,19:27,24:6,25:7,26:4}; M_DE='proprio'
FOTOS={2:1,28:6,43:4,44:9,45:11,46:5,70:16,90:3,94:10}  # fotos_reais usar
