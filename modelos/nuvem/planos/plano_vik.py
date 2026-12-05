E='poeira'; S='estrelas'; B='brasas'; C='chuva'; N='neve'; X='nenhum'
A=lambda p,e=E,t=None: ('a',p,e,t) if t else ('a',p,e)
L={1:"viking longships with square sails approaching a small island with a monastery at dawn",2:"monks in a stone monastery with books and golden chalices",3:"monks praying as warriors with round shields land on a beach",
4:"raiders carrying chests of silver back to longships, smoke from a monastery",5:"a messenger on horseback riding across Europe",6:"a scholar writing a letter by candlelight in a royal court",
7:"a longship sailing into a stormy sea",8:"longships on rivers, seas and coasts across a map of Europe",9:"a longship disappearing in the fog",10:"three torches",
11:"a warrior helmet with horns crossed out, silhouette",12:"a longship reaching a green unknown coast",13:"a shadow of a warrior fading",14:"lanterns",15:"snowy fjords and mountains in Scandinavia",
16:"men pushing a longship into the sea",17:"farmers becoming sailors",18:"a Scandinavian village with longhouses by a fjord",19:"a jarl, free men and slaves in a longhouse",20:"an assembly of men in a circle on a field, a thing",
21:"a man carving runes on a stone",22:"a one-eyed god with ravens and a god with a hammer in the sky",23:"a great hall in the clouds full of warriors feasting",24:"a medieval scholar writing a saga in Iceland",
25:"warriors looking at the sea",26:"rocky poor fields by a fjord",27:"rival chieftains fighting",28:"rich monasteries along a coast",29:"a secret weapon covered by a cloth",30:"a longship on the open sea",
31:"shipbuilders making a longship with overlapping oak planks",32:"a longship sailing up a shallow river",33:"a longship beaching on a sandy shore",34:"a longship arriving at a riverside town",35:"an old ship in a museum hall",
36:"a burial mound with a ship inside",37:"archaeologists excavating a ship from a mound in 1904",38:"a museum hall with old ships",39:"an empty grave with no horned helmet",40:"a round iron helmet with a spectacle guard",
41:"a romantic painting of heroes with winged helmets",42:"an opera stage with singers in horned helmets in 1876",43:"longships multiplying on the sea",44:"a fleet of longships sailing up the Seine to Paris",
45:"a king paying chests of silver to raiders",46:"raiders laughing over silver",47:"a fortified camp of longships on an Irish river in winter",48:"a dark pool and a new town by the river",
49:"longships on the Guadalquivir before a southern city with palms",50:"a besieged city on an island in a river, longships around it",51:"a huge army landing in England",52:"burning Anglo-Saxon halls",
53:"a Saxon king leading warriors to victory",54:"a map of England divided in two",55:"lanterns",56:"many hands raised",57:"a merchant ship with goods",58:"explorers looking at a horizon",
59:"longships pulled over land between Russian rivers",60:"a wooden fortress town in the northern forests",61:"a city on a hill above a great river",62:"a caravan market with furs and silver",63:"a hoard of silver coins in the earth",
64:"an Arab traveler with a scroll meeting northern traders on a river",65:"tall tattooed traders on a riverbank",66:"a ship burning on a funeral pyre at night by a river",67:"a great city with domes and walls by the sea",
68:"northern guards with axes before an emperor's throne",69:"runes scratched on a marble balustrade",70:"a longship on the North Atlantic waves",71:"an assembly in a rocky valley in Iceland",
72:"a settlement on a green coast with icebergs",73:"a glowing map",74:"a longship reaching a forested coast in the west",75:"an old book of sagas",76:"sod houses on a grassy coast in Newfoundland",
77:"scientists with microscopes studying wood",78:"tree rings with one bright ring",79:"an axe cutting a tree",80:"a calendar of centuries",81:"a church being built in a Scandinavian village",
82:"a chieftain kneeling before a cross",83:"a great runestone with carvings",84:"a king with a crown in a stone church",85:"a map of a northern empire",86:"a king ruling over three kingdoms by the sea",
87:"a king giving land to a northern chieftain by a river",88:"Norman castles in green fields",89:"a calendar showing 1066",90:"a fleet of three hundred longships landing in England",91:"a saga book",
92:"a warrior traveling from the north to a city of domes",93:"a king returning with gold",94:"a fierce king's shadow",95:"ships landing on a northern beach",96:"a battle at a wooden bridge over a river",
97:"a fallen banner by a river",98:"a messenger bringing bad news to a king",99:"an exhausted army marching south",100:"a battle on a hill with archers and cavalry",
101:"a Norman duke on horseback",102:"a glowing door",103:"a question mark over a battlefield",104:"a warrior laying down his axe",105:"northern people becoming kings, knights and scholars",
106:"Norman knights in England",107:"a map with northern routes",108:"old words written on parchment",109:"a hammer of thunder",110:"a runic letter glowing",111:"a horned helmet fading away",
112:"a longship on calm sea at dusk",113:"a caterpillar becoming a butterfly",114:"a cathedral rising where a longhouse stood",115:"a sword becoming a book",116:"storytellers by a fire",
117:"lanterns over a fjord",118:"sunset over the sea"}
T={1:["8 de junio de 793","LINDISFARNE"],37:["año 834","OSEBERG"],40:["Gjermundbu","SIN CUERNOS"],44:["845","PARÍS"],53:["878","ALFREDO EL GRANDE"],
64:["922","IBN FADLÁN"],69:["Santa Sofía","HALFDAN"],76:["1960","L'ANSE AUX MEADOWS"],79:["año 1021","AMÉRICA"],87:["911","NORMANDÍA"],96:["25 de septiembre de 1066","STAMFORD BRIDGE"],100:["14 de octubre de 1066","HASTINGS"]}
EF={4:B,52:B,66:B,14:S,55:S,117:S,15:N,7:C,47:N,72:N}
P={k:A(v,EF.get(k,E),T.get(k)) for k,v in L.items()}
