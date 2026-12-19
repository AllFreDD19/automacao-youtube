# Impérios — Petra (epico). Litografias de David Roberts, retrato de Burckhardt como "Sheikh Ibrahim", Trajano (M);
# fotos reais do Flickr/Openverse (FOTOS). Animações: lugares, caravanas e multidões anônimas.
E='poeira'; S='estrelas'; X='nenhum'; C='chuva'; B='brasas'
A=lambda p,e=E,t=None: ('a',p,e,t) if t else ('a',p,e)
RK="rose-red sandstone cliffs with tombs carved into the rock"
L={1:"a desert of southern Jordan at dawn in 1812, a lone traveler on a camel",3:"a mountain peak with a small white shrine on top in the desert",4:"a traveler's shadow hiding a notebook under his robe",
6:"a narrow canyon of red rock with light at the end",10:"three lanterns on a desert path at night",11:"nomads with camels crossing an endless desert",12:"a carved rock facade with an urn on top, bullet marks on it",
13:"sand covering ancient carved columns",14:"a door carved in red rock with light behind it",15:"a golden laurel wreath on a stone pedestal",16:"the Arabian desert two thousand years ago, dunes at sunset",
18:"an ancient Greek historian writing on a scroll by lamplight",19:"free nomads riding camels across the desert at full speed",20:"hidden water cisterns carved in rock under the sand",21:"a stone cover over a cistern with a secret sign carved on a rock",
22:"an exhausted army lost in a burning desert",23:"Hellenistic Greek soldiers marching into the desert",24:"soldiers looting a rocky stronghold, carrying treasure",25:"desert riders on camels attacking soldiers at night",26:"a letter written on a papyrus with a seal",
27:"gold coins and incense on a cloth in a desert tent",29:"bags of frankincense and myrrh resin on a market stall",30:"spice sacks and jars arriving by caravan",31:"a caravan resting at a desert well with guards",33:"tents turning into stone houses in a valley",
36:"a very narrow canyon with towering red walls, a caravan walking through",39:"ancient water channels carved along a canyon wall",40:"an ancient stone dam and clay pipes in a desert canyon",41:"an ancient desert city with fountains and gardens among red cliffs",42:"water flowing in a channel through an ancient city in the desert",
43:"a golden laurel wreath on a stone pedestal",44:"the light at the end of a narrow canyon revealing a carved facade",46:"a carved facade forty meters tall in red rock, tiny people below",47:"stone carvers on ropes carving a facade from the top down",
48:"an empty treasure chest in a carved rock chamber",49:"empty plain rooms carved in rock behind a facade",50:"a royal tomb carved in rock with an ancient king's funeral",51:"archaeologists excavating in front of a carved facade",
52:"a stone urn at the top of a facade against the sky",53:"Bedouins telling a legend around a fire at night",54:"riflemen shooting at a stone urn on a cliff",55:"bullet holes in a carved stone urn, close view",
60:"an ancient inscription in Nabataean script carved on stone",61:"old Arabic calligraphy on parchment next to an ancient inscription",62:"Roman legions marching toward a desert kingdom",63:"a Nabataean king and Roman envoys exchanging gifts, seen from behind",
67:"a colonnaded street with a Roman arch in a desert city",68:"caravan routes on a map fading away",69:"ancient merchant ships on the Red Sea",70:"the colonnades of Palmyra in the Syrian desert",71:"an empty caravan road covered with sand",
72:"an earthquake shaking an ancient rock-cut city, columns falling",73:"a Byzantine church with mosaics among ancient ruins",74:"ruins slowly covered with sand over centuries",75:"Bedouin tents in front of ancient carved tombs",76:"a legend scroll fading into desert mist",
79:"a printed book of travels open on a desk in a 19th century library",81:"tourists walking in a narrow red canyon",82:"crowds of visitors in front of a carved facade",83:"archaeologists with brushes uncovering stones",84:"a desert sunset over red cliffs",
85:"nomads on camels standing proud on a dune",86:"merchant ships sailing away while a caravan stops",87:"an empty ancient city in the desert at dusk",88:"the walls and hanging gardens of ancient Babylon at sunset",89:"a golden laurel wreath on a stone pedestal",90:"a desert night sky over carved tombs"}
T={1:["agosto de 1812","Jordania"],5:["Johann Ludwig Burckhardt","«el jeque Ibrahim»"],23:["312 a. C.","Antígono"],35:["Raqmu","Petra, «la roca»"],
36:["el Siq","más de 1 km"],45:["al-Khazneh","el Tesoro"],60:["","alfabeto nabateo"],64:["106 d. C.","Trajano"],72:["363 d. C.","el terremoto"],
81:["UNESCO, 1985","nueva maravilla, 2007"]}
EF={72:E,90:S,10:S,53:B,25:S,54:B,26:X,29:X,48:X,49:X,60:X,61:X,79:X}
P={k:A(L.get(k,"red sandstone cliffs at sunset"),EF.get(k,E),T.get(k)) for k in range(1,91)}
M={2:19,5:31,7:1,8:11,9:3,17:20,28:22,32:25,34:5,35:33,37:4,59:2,64:39,65:44,66:46}; M_DE='proprio'
FOTOS={45:1,38:3,58:4,57:5,56:7,78:8,80:9}  # fotos_reais usar
