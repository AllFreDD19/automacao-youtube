# Impérios — Asiria (epico, antigo; teste do formato longo 2026-12-23). Reis reais: só relevos/obras; animação só com
# objetos, lugares e multidões anônimas em silhueta.
EPOCA = "antiga"
E='poeira'; S='estrelas'; X='nenhum'; B='brasas'; C='chuva'
A=lambda p,e=E,t=None: ('a',p,e,t) if t else ('a',p,e)
CID="an ancient Mesopotamian city of mud brick with crenellated walls and towers on a mound above the Tigris river, palm trees"
PAL="a vast ancient Mesopotamian palace hall with carved stone wall reliefs and cedar beams, torches"
EXE="an ancient army of spearmen and archers with tall pointed helmets marching across a plain, silhouettes"
L={
1:CID+", sunset, menacing sky",2:"sand covering ruined mud brick walls, wind, empty desert",3:"a colossal winged bull statue with a human head guarding a palace gate, torchlight",
4:"soldiers pushing a wheeled battering ram against a tall city wall, silhouettes, dust",6:"thousands of clay tablets stacked on shelves in a dark room lit by an oil lamp",
7:"a cracked stone relief with a question mark of light",8:"a map of the ancient Near East from the Persian Gulf to the Mediterranean drawn on parchment",
9:"a broken royal crown on stone steps",10:"crowds of people dancing in a city square at night with torches, silhouettes",
12:"a small ancient town of traders beside a wide river, donkeys with packs, dawn",14:"a river diverted through ruined city walls, water flooding streets",
15:"a palace burning at night seen from far",16:"layers of earth and ruins in an archaeological trench, golden light",17:"a golden laurel wreath on a stone pedestal",
18:"two great rivers through a flat plain, mountains in the north, aerial view at dawn",19:"a hill with an ancient city above a wide river, evening",
20:"a temple on a high mound with a stepped tower, ancient Mesopotamia",21:"a winged sun disc symbol glowing above a city",22:"a priest raising his hands before a temple at dawn, silhouette",
23:CID+", morning",24:"an ancient market with bales of cloth and metal ingots, merchants, silhouettes",25:"a caravan of donkeys crossing snowy mountain passes, silhouettes",
26:"bars of tin, folded fine textiles and silver rings on a wooden table",27:"archaeologists brushing clay tablets in an excavation trench",
29:"a woman weaving cloth on a loom in a mud brick house, silhouette, warm light",30:"a clay envelope with a seal and a clay letter inside",
31:"a merchant city turning into a fortress, soldiers on the walls, silhouettes",32:"an open plain without borders, mountains far to the north and desert to the west",
33:"rugged mountains with warrior tribes on horseback, silhouettes",34:"nomad tents in the desert and a great walled city far to the south",35:"a lonely rich city on an open plain, storm clouds approaching",
36:"the rising and setting sun over an ancient city, time passing",37:"a clay tablet letter being handed to a messenger on a ship of the Nile",
38:"burned ancient cities along a coast, smoke over the sea",39:"a small walled city alone on the bank of a river, dusk",40:CID+", dawn, banners",41:EXE,
42:"a royal throne in a dark palace hall, empty, torchlight",43:"an ancient royal war chariot with horses racing across a plain, silhouette",44:"a stone tablet with lines of wedge-shaped writing, close up",
45:"a conquered city with its gates opened, defeated people kneeling, silhouettes",46:"the dark walls of a conquered city at dusk, crows",47:"a stone relief of soldiers in battle, worn by time",
48:"heralds reading a royal proclamation to a crowd at a city gate, silhouettes",49:"a city gate opening, people coming out to surrender, silhouettes",50:"builders carrying bricks to a rising city wall, silhouettes",
51:"a new royal city rising on a mound beside a river, cranes of wood, workers",52:"gardens with exotic trees inside a palace courtyard, ancient",53:"a pair of colossal winged bulls with human heads flanking a palace doorway",
55:"stonemasons carving a colossal winged bull from a single block of stone",56:"a winged human-headed bull statue seen from the side, legs visible",57:"a winged human-headed bull statue seen from the front",58:"a sculptor looking at his finished colossal statue, silhouette",
59:"a huge royal banquet in a palace courtyard with long tables and torches, many guests, silhouettes",61:"heaps of sheep, birds and fish, jars of beer and wineskins prepared for a feast",62:"guests leaving a city at sunrise, carrying gifts, silhouettes",
63:"a royal scepter on a cushion",64:"a king's silhouette between a sword and a cup of wine",65:"a storm gathering over a palace",66:"twelve banners of different kingdoms on a hill",
67:"a royal army camp with tents at dusk",68:"two great armies facing each other on a plain by a river, chariots, silhouettes",69:"hundreds of war chariots charging, dust, silhouettes",
70:"a victory banner planted on a battlefield",71:"soldiers marching again along the same road west, seasons changing",72:"a tall black stone obelisk with carved panels in a museum hall",
77:"a mysterious queen's silhouette on a palace terrace with doves",78:"a legendary queen on horseback leading an army, silhouette, golden haze",79:"a statue of a queen dissolving into sand",80:"a boundary stone stele with an inscription in a field",
81:"a young prince on a throne with a veiled woman standing beside him, silhouettes",83:"a Greek scroll and a stylus by a lamp",84:"dark clouds over a palace",85:"rebels fighting in a city street at night, silhouettes",86:"a cracked clay map of an empire",
87:"a new king's crown placed on a throne, light beams",88:"a city being emptied of its people, long lines of families, silhouettes",
90:EXE+", banners",91:"farmers harvesting grain and then picking up spears",92:"peasants returning home before winter snow, silhouettes",93:"professional soldiers training in a fortress yard, silhouettes",
94:"soldiers receiving pay in silver from a treasurer",95:"warriors of many peoples joining an army, different helmets, silhouettes",96:"archers, slingers, horsemen and war chariots in formation",
97:"a siege of a walled city with towers, ladders and archers, silhouettes",98:"engineers building an earth ramp up to a city wall",99:"a wheeled battering ram covered with wood and leather striking a city gate",
100:"soldiers swimming across a river on inflated animal skins",101:"a blacksmith hammering glowing iron on an anvil",102:"racks of iron swords and arrowheads in an armory",
103:"a king studying a map of rebel provinces by lamplight",104:"a rebellious province burning and soldiers leaving",105:"the same province rising in revolt again",106:"uprooted trees and a family leaving their village",
107:"long columns of deported families walking across a desert, carts and sheep, silhouettes",108:"families walking hundreds of kilometers along a dusty road, silhouettes",109:"mountain people walking down to a hot plain",
110:"strangers arriving in a distant province with no temple, silhouettes",111:"an empty village with no one left",112:"a scholar writing numbers in a book",113:"a sea of tiny human silhouettes on a plain",
114:"a light revealing a stone relief in the dark",115:"a family walking into exile with children and a cart, silhouettes",116:"deportees given land and tools by officials",117:"new fields being plowed and a city built by many hands",
118:"a hand holding a whip and a hand holding seeds",119:"a stone pathway leading into the future",120:"many peoples speaking around a fire",121:"a scribe writing letters in ink on a scroll, ancient Near East",
122:"merchants and officials speaking in a busy ancient market",123:"an ancient village in the hills of Galilee at sunset",124:"a single flame passing from hand to hand",125:"a question mark over a map",126:"green hills with a small walled city",
127:"a hilltop city with walls in the land of Israel, ancient",128:"a city besieged for a long time, starving defenders, silhouettes",130:"refugees dispersing in many directions across a plain",
131:"ten lamps going out one by one in the dark",132:EXE+", sunset",133:"armies marching to the four directions",134:"snowy high mountains with a fortress, the kingdom of Urartu",
135:"marshes and reed boats in southern Iran, ancient",136:"a battle by the Nile and a battle in Anatolian hills",137:"an architect's plan of a square city on clay",138:"a new square city with seven gates being built on open ground",
139:"a royal palace on a great terrace above city walls",141:"an empty new palace with no king",142:"a battlefield in the mountains of Anatolia at dusk",143:"an abandoned battlefield with broken chariots and no burial",
144:"crows over a battlefield at dawn",145:"a wandering ghost over an unburied field at night",146:"a clay tablet letter addressed to a god, lamp light",
147:"an army crossing very high mountains, cutting a path with axes, silhouettes",148:"a fleeing king on horseback in the mountains",149:"a temple glowing on a mountain, offerings of gold",150:"a priest presenting war spoils to a god's statue",
151:"a court leaving a new empty city in a long procession",152:"an empty city slowly covered by dust",153:"a dark palace corridor with torches",154:"chroniclers of many peoples writing with fear, silhouettes",
155:"a golden laurel wreath on a stone pedestal",156:"a speech bubble of light",157:"a golden laurel wreath on a stone pedestal",
159:"a gigantic ancient city with long walls and fifteen gates beside a river, aerial view",160:"monumental city gates with towers",161:"wide avenues, parks and orchards inside an ancient city",
163:"a palace garden on terraces with trees and flowing water",164:"canals carrying water from distant mountains across the plain",165:"a stone aqueduct carrying water across a valley, ancient",166:"a stone aqueduct at sunset",
167:"terraced hanging gardens with trees and waterfalls, golden light",168:"a scale with a feather and a stone",169:"archaeologists searching in ruins of Babylon without finding gardens",
170:"a palace garden at night",171:"two cities on a map, one on a hill and one on a river",172:"rebel kings meeting in a tent, silhouettes",173:"a hill country kingdom with a capital city on a ridge",174:"an army taking city after city, smoke rising",
175:"a city on a hill with double walls, ancient Judah",176:"a hill with a fortified city surrounded by two walls",177:"soldiers building a huge ramp of stones against a city wall",178:"defenders building a counter ramp inside the walls",
179:"archaeologists finding arrowheads and sling stones in the ground",180:"a battle-scarred hill seen from the air",181:"two halves of the same scene, an excavation and an ancient book",182:"an ancient scroll and an excavation trench",
184:"archers shooting and a battering ram climbing a ramp, defenders throwing torches from towers",185:"captives walking into exile past impaled bodies at a city wall, silhouettes",
186:"an army camped around a walled city on hills, ancient Jerusalem",188:"a closed city gate that was never opened",189:"an angel of light over a sleeping army camp at night",190:"field mice gnawing bowstrings in an army camp at night",
191:"historians arguing over old books",192:"three paths: sickness in a camp, a treaty, and a departing army",193:"a city still standing at dawn",194:"a king turning his face toward a distant great city",195:"shocked people covering their faces, silhouettes",
196:"a great city of temples and a tall ziggurat by the Euphrates",197:"an ancient city of learning with scholars and temples",198:"a governor bowing before temple priests",199:"a city in revolt, torches and crowds",200:"a captured prince led away in chains",
201:"an empty throne and a waiting king",202:"a great city besieged and its walls breached",203:"workers throwing rubble into a canal, a city flooded with river water",204:"water covering the ruins of a city",205:"a dagger on a temple floor",
206:"two shadows with daggers in a dark temple",207:"priests looking at the sky for omens",208:"a young prince fighting his brothers in the night",210:"a youngest son chosen by his father, silhouettes",211:"brothers' armies clashing",
212:"workers rebuilding temple walls in a great city",213:"a ziggurat rising again from the ruins",214:"a sick king lying in a dark bedroom, physicians",215:"astrologers watching the night sky from a ziggurat",216:"a solar eclipse over a palace, a man placed on a throne",
217:"an empty throne after a ritual",218:"a sick king's crown shining",219:"an army crossing the Sinai desert toward Egypt, camels carrying water",220:"the Nile and the Tigris joined on a map under one crown",221:"a map of an empire at its greatest extent",
222:"a battlefield fading into a palace interior",223:"a royal decree sealed with wax",224:"two princes standing back to back, silhouettes",225:"women of a royal palace walking in a courtyard, silhouettes",226:"a powerful queen mother seated in a palace hall, silhouette",
227:"officials bowing before a queen mother",228:"clay letters addressed to a queen",229:"a royal family swearing an oath before gods, raised hands",230:"a veil over hidden treasures",
231:"an archaeologist kneeling on a palace floor noticing uneven tiles",232:"a dark vault under a stone floor",233:"a vaulted royal tomb discovered beneath a palace",235:"names engraved on golden objects",
237:"a stone tablet with a curse in a dark tomb",238:"a cursed tomb, a restless spirit wandering",239:"a stone sarcophagus with two skeletons",240:"an ancient tomb opened long ago",
241:"a king dividing his kingdom between two sons, silhouettes",242:"a crown of Assyria",243:"a crown of Babylon below another crown",244:"governors and nobles swearing an oath before gods",245:"fragments of an oath tablet in a temple",
246:"a royal funeral procession",247:"a new king on the throne of a great city",249:"a king holding a stylus and a clay tablet, silhouette",250:"very old clay tablets from before the flood",251:"royal messengers riding to every corner of an empire",
253:"a great royal library with thousands of clay tablets on shelves",255:"a royal seal mark at the end of a clay tablet",256:"a flood with a great boat on dark waves",257:"a scholar king leaving his library",
259:"lions released from cages in an arena, silhouettes",261:"a wounded lioness roaring, arrows in her back",262:"a king protecting an ordered city from wild chaos",263:EXE,264:"an army sailing up the Nile toward great temples of Thebes",265:"an old prophet writing on a scroll",
266:"a crack running through a palace wall",267:"a second prince bowing to his brother",268:"a prince raising the flag of rebellion in a city",269:"allied armies of desert and mountain peoples gathering",270:"two brothers' armies fighting each other",
271:"a great city besieged, smoke over Mesopotamia",272:"hungry people in a besieged city, silhouettes",273:"a palace on fire at night",274:"smoke rising from a burned palace",275:"a victorious army returning",
276:"an ancient city of Elam in the Iranian highlands",277:"soldiers storming the city of Susa",278:"statues of gods carried away and salt scattered on fields",279:"a triumphant empire at sunset",280:"Egypt far away across the desert",
281:CID+", golden hour, at its height",282:"a single candle in a vast dark palace",283:"blank clay tablets, silence",284:"two dates written in sand and blown away",285:"a burning city seen from far at night",286:"a question mark of light over ruins",
287:"a door opening into darkness",288:"a golden laurel wreath on a stone pedestal",289:"princes fighting for a throne, silhouettes",290:"three crowns on a table",291:"a general seizing a throne room",292:"a man watching from the southern marshes",
293:"a rebel leader standing on the walls of Babylon, silhouette",294:"marshes and palm trees of southern Mesopotamia",295:EXE+", heading south",296:"an army stuck fighting in the south year after year",297:"a broken war chariot",
298:"horsemen descending from eastern mountains",299:"Median horsemen with long coats in the Iranian mountains, silhouettes",300:"horsemen attacking a sacred city on a hill",301:"a sacred city burning",302:"two kings shaking hands among ruins, silhouettes",
303:"two armies arriving before the walls of a gigantic city",304:"a clay tablet chronicle",305:"the walls of a great city under siege from spring to summer",306:"soldiers pouring into a city through breached walls",
308:"a crown falling into flames",309:"archaeologists excavating a city gate",310:"skeletons and arrowheads in a city gate excavation",311:"a city gate hastily narrowed with bricks",312:"a last flame still burning",
313:"a prince crowned in a distant city",314:"an Egyptian army marching north",315:"a city taken by horsemen",316:"a failed counterattack",317:"a name fading from a tablet",318:"a battle by the Euphrates river",
319:"a young prince leading an army to victory, silhouette",320:"the end of a kingdom, banners on the ground",321:"an hourglass running out over a map",323:"faces of hatred among conquered peoples, silhouettes",
324:"burned villages and deported families",325:"a drowning empire with no hand reaching out",326:"an old prophet raising his hand over a burning city",327:"people clapping their hands as a city burns far away",
328:"a ruined southern land after civil war",329:"an empty throne with cracks",330:"a huge map with tiny garrisons",331:"soldiers spread thin across deserts and mountains",332:"foreign soldiers turning away",
333:"a cave with stalagmites lit by a lamp",334:"scientists studying stalagmite samples in a laboratory",335:"water dripping onto a stalagmite in a cave",336:"layers inside a cut stalagmite glowing",
338:"cracked dry fields and dead crops under a burning sun",339:"dry northern fields and green irrigated fields in the south",340:"a scale with a dry leaf and a sword",341:"four threads woven into a rope",342:"an invincible empire breaking like glass",343:"rain stopping over a city",
344:"sand burying a palace",345:"a great city with glazed blue gates rising in the south",346:"people of the northern hills tending flocks today",347:"grassy mounds hiding ruined cities",348:"a ruined wall at dawn",
349:"ten thousand Greek soldiers marching north through Mesopotamia, silhouettes",350:"a Greek writer with a scroll at a campfire",351:"soldiers passing by the huge walls of an abandoned city",352:"a name written on papyrus",353:"ruins of a palace with winged bulls half buried",
354:"wind blowing over forgotten ruins",355:"a lantern lighting buried ruins",356:"a nineteenth-century archaeologist with workers digging a mound in the desert",358:"a winged bull statue loaded on a raft on a river",
360:"dark smoke over ruins",361:"a hammer striking an ancient statue, silhouette",362:"a bulldozer and explosion destroying ancient ruins, dust cloud",363:"archaeologists restoring broken reliefs",364:"a broken statue's face in the dust",
365:"a palace built of fear, dark",366:"a palace, an army and a library fading",367:"rain, two brothers and an alliance of enemies",368:"the blue gates of an ancient city",369:"a golden laurel wreath on a stone pedestal",
}
T={1:["hace 2.700 años","ASIRIA"],19:["Asur","junto al Tigris"],25:["hacia 1900 a. C.","caravanas a Anatolia"],43:["883 a. C.","Asurnasirpal II"],68:["853 a. C.","Qarqar"],87:["745 a. C.","Tiglatpileser III"],
128:["722 a. C.","cae Samaria"],142:["705 a. C.","muere Sargón II"],158:["Nínive","capital de Senaquerib"],172:["701 a. C.","asedio de Laquis"],202:["689 a. C.","Babilonia arrasada"],219:["671 a. C.","Asiria entra en Egipto"],
231:["1989","las tumbas de las reinas"],246:["669 a. C.","Asurbanipal"],268:["652 a. C.","guerra entre hermanos"],300:["614 a. C.","cae Asur"],303:["612 a. C.","cae Nínive"],318:["605 a. C.","Carquemis"],334:["2019","Science Advances"],
356:["1843","Botta en Jorsabad"],361:["2015","Nimrud destruida"]}
EF={2:E,15:B,273:B,274:B,285:B,301:B,306:B,308:B,6:X,9:X,17:X,44:X,63:X,155:X,156:X,157:X,288:X,369:X,215:S,216:S,189:S,190:S,333:X,335:X,336:X,343:C,204:C,203:C}
P={k:A(L.get(k,CID),EF.get(k,E),T.get(k)) for k in range(1,370)}
# Obras de museu (acervo próprio: museus_folha_N)
M={13:1,22:9,52:4,61:5,64:6,227:7,162:13,307:32,357:51,159:35,252:50,28:69,236:8}; M_DE='proprio'
# Motion (rodar motion_cenas.py depois do alinhar; estas cenas viram vídeo e saem da fila de animações)
MOTION={
 2:("frase",{"linhas":["TRES SIGLOS DE TERROR","QUINCE AÑOS PARA CAER"],"destaque":["TERROR","QUINCE"],"pequeno":"Asiria · 911 – 609 a. C."}),
 11:("arcos",{"rotulos":["EL ASCENSO","LA MÁQUINA","NÍNIVE","LA CAÍDA"],"titulo":"LA HISTORIA COMPLETA"}),
 19:("capitulo",{"numero":"I","nome":"DEL COMERCIO A LA CONQUISTA","parte":"PARTE 1 DE 5"}),
 33:("cartoes",{"titulo":"UNA TIERRA SIN FRONTERAS","itens":["MONTAÑAS AL NORTE","DESIERTO AL OESTE","BABILONIA AL SUR"]}),
 60:("frase",{"linhas":["69.574 INVITADOS","DIEZ DÍAS DE FIESTA"],"destaque":["69.574"],"pequeno":"Estela del banquete · Nimrud"}),
 89:("capitulo",{"numero":"II","nome":"LA MÁQUINA DE GUERRA","parte":"PARTE 2 DE 5"}),
 97:("cartoes",{"titulo":"EL EJÉRCITO ASIRIO","itens":["RAMPAS DE ASEDIO","ARIETES CON RUEDAS","ODRES PARA CRUZAR RÍOS","HIERRO"]}),
 112:("frase",{"linhas":["4,5 MILLONES","DE DEPORTADOS"],"destaque":["4,5"],"pequeno":"Estimación de Bustenay Oded · tres siglos"}),
 158:("capitulo",{"numero":"III","nome":"SENAQUERIB Y NÍNIVE","parte":"PARTE 3 DE 5"}),
 225:("capitulo",{"numero":"IV","nome":"LAS REINAS Y EL ÚLTIMO GRAN REY","parte":"PARTE 4 DE 5"}),
 241:("arcos",{"rotulos":["ASIRIA · ASURBANIPAL","BABILONIA · SU HERMANO"],"titulo":"LA HERENCIA DE ASARHADÓN"}),
 254:("frase",{"linhas":["30.000 TABLILLAS","Y FRAGMENTOS"],"destaque":["30.000"],"pequeno":"Biblioteca de Asurbanipal · Museo Británico"}),
 289:("capitulo",{"numero":"V","nome":"LA CAÍDA DE NÍNIVE","parte":"PARTE 5 DE 5"}),
 321:("frase",{"linhas":["DE 614 A 609 a. C.","EL FIN DE UN IMPERIO"],"destaque":["614","609"],"pequeno":"Asur · Nínive · Harrán"}),
 322:("cartoes",{"titulo":"¿POR QUÉ CAYÓ TAN RÁPIDO?","itens":["EL ODIO","LA GUERRA CIVIL","EL TAMAÑO","LA SEQUÍA"]}),
 337:("reguas",{"pares":[("HÚMEDO","SECO",0.15,0.9)],"nota":"ESTALAGMITAS DE KUNA BA · 925 a. C. → SIGLO VII a. C."}),
}
FOTOS={}  # Commons: preencher depois de ver acervo_folha_N
# Cenas reservadas para fotos do Commons (acervo em andamento): ficam fora da fila de animações até lá
RESERVA=[3,5,20,27,51,53,54,55,56,57,58,72,73,74,75,76,140,165,166,183,184,185,187,234,248,253,255,256,258,259,260,261,301,310,353,357,358,359,361,362]
for k in RESERVA:
    P[k]=('s','commons','reserva commons')
# 2026-12-23: Commons e Openverse bloqueados -> obras do Met (museus_folha_4..7). Reserva desfeita.
for k in RESERVA:
    P[k]=A(L.get(k,CID),EF.get(k,E),T.get(k))
L.update({140:"a colossal winged bull statue standing in a grand museum hall",253:L[6],258:"a royal lion hunt in an arena, lions and archers, silhouettes",310:"an ancient city gate with arrowheads and fallen defenders, dusk",
 353:"half-buried ruins of a palace on a mound, winged bull statue fragments",361:"masked vandals smashing ancient statues in a museum, silhouettes",362:"an explosion and a bulldozer at ancient ruins, dust cloud",
 20:"a temple and stepped tower on a high mound above a river, ancient Assur",301:"a sacred ancient city burning on a hill above a river, night"})
for k in (140,253,258,310,353,361,362,20,301):
    P[k]=A(L[k],EF.get(k,E),T.get(k))
M.update({3:96,5:84,53:85,56:85,57:84,27:128,29:127,30:135,51:75,73:107,74:147,75:95,183:121,184:112,115:118,187:124,189:123,234:144,
 248:129,255:130,256:131,260:111,356:126,358:33,359:34,44:94,43:98,62:80,90:116,96:113,100:114,129:122,146:132,228:134,150:74,
 16:82,47:76,153:83,247:97,262:146,281:77,345:78})
# Imagens reais de vídeos anteriores (com o crédito)
R={264:('imperios-nilo',13),280:('imperios-kush',43),167:('imperios-sumeria',50),196:('imperios-sumeria',14),220:('imperios-kush',36),37:('imperios-nilo',63)}
