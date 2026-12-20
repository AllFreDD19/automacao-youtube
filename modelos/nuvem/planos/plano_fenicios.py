# Impérios — Los fenicios (epico). Alejandro/Hiram/Necao só em obra real (M); animações: barcos, cidades, objetos, multidões.
E='poeira'; S='estrelas'; X='nenhum'; B='brasas'
A=lambda p,e=E,t=None: ('a',p,e,t) if t else ('a',p,e)
SHIP="an ancient Phoenician merchant ship with a square sail and a horse-head prow"
TYR="an ancient walled island city of Tyre with stone towers off the Lebanese coast"
L={1:"an ancient Egyptian palace on the Nile at sunset, a pharaoh's throne seen from behind",2:SHIP+" leaving the Red Sea coast at dawn",3:SHIP+" returning to a harbor after a long voyage, worn sails",
4:"an ancient Greek historian writing on a scroll by an oil lamp, shaking his head",5:"a sun high in the sky over the ocean seen from a ship's deck",6:"Phoenician sailors pulling ropes on a ship deck, silhouettes",
7:"small harbor cities on a coast without armies, only ships",8:"letters of an alphabet glowing on an old stone tablet",9:"three lanterns on a harbor quay at night",10:"a roll of purple cloth glowing in lamplight",
11:"tiny coastal cities connected by sea routes drawn as lines of light",12:"a ship sailing around the southern tip of Africa under a strange sun",13:"a door half open with light behind it",14:"a golden laurel wreath on a stone pedestal",
15:"the Lebanese coast with mountains falling into the sea, ancient times",16:"a narrow strip of land between snowy mountains and the sea",17:"several ancient walled port cities along a coast at sunset",18:"a king on a small throne in a modest stone palace by the sea",
19:"Greek traders pointing at Phoenician ships in a harbor",20:"a purple flame",21:"a Greek word written in purple ink on a scroll",22:"spiny murex sea snail shells on a wet rock",23:"huge piles of crushed snail shells near dye vats",
24:"a beach covered with mountains of broken shells beside workshops with smoke",25:"purple cloth drying in the sun on wooden frames",26:"a king's purple cloak on a golden throne",27:"a Roman emperor's purple robe on a statue, seen from behind",
28:"a newborn's cradle draped with purple cloth in a palace",29:"dye workshops of an ancient port city at dusk",30:"giant cedar trees on snowy mountains of Lebanon",31:"cedar logs floating on rafts along a coast toward Egypt",
32:"workers carrying cedar beams to build an ancient temple",33:"shipbuilders constructing a wooden ship on a beach",34:"a map of the Mediterranean with small ports glowing one by one",35:SHIP+" sailing into the open sea at sunset",
36:"a ship passing through the Strait of Gibraltar between two rocky coasts",37:"settlers founding a new city on the African coast, building walls",38:"merchants trading goods on a beach with local people",39:"amphorae, glass vessels, ivory carvings and metal bowls on a ship deck",
40:"many ships crossing the Mediterranean like roads of light",41:"a golden laurel wreath on a stone pedestal",42:"a gift box opening with light coming out",43:"merchants in many harbors writing on tablets",44:"walls covered with complicated hieroglyphs and cuneiform signs",
45:"Egyptian hieroglyphs and Mesopotamian clay tablets side by side",46:"a scribe bent over clay tablets in a dim room",47:"twenty-two simple letters carved on a stone",48:"a single letter glowing as a sound wave",49:"a merchant writing a contract quickly with a reed pen",
50:"a young trader learning letters by lamplight",51:"Greek merchants copying letters from a Phoenician tablet",52:"letters traveling across a map from Greece to Italy",53:"modern books in many languages on a shelf",54:"a hand writing the letter A on paper",
55:"the head of an ox drawn as a letter shape",56:"papyrus rolls stacked in a harbor warehouse",57:"a papyrus scroll becoming a book",58:"an ancient library with scrolls on shelves",59:"Assyrian soldiers collecting tribute from a coastal city",
60:"an army besieging an island city for years, camps on the shore",61:"envoys bowing before a foreign king with gifts",62:"a great naval battle with many oared warships",63:"a Macedonian army marching along a coast",64:"an army marching south along the Lebanese coast toward Egypt",
65:"city gates opening to soldiers",66:"defenders on high island walls refusing entry",67:TYR,68:"the island city standing proud in the sea",69:"soldiers building a stone and earth causeway across the sea toward an island",
70:"soldiers working under arrows, siege towers on the causeway",71:"an island city burning at night after a siege",72:"a peninsula of sand where an island once stood",73:"Greek and Roman buildings rising in a Phoenician port",74:"the walls of Carthage on the African coast",
75:"a fading harbor with empty docks",76:"a sealed scroll opening",77:SHIP+" sailing along the coast of Africa",78:"sailors pointing at the sun on their right side",79:"a compass rose showing north with the sun",80:"a Greek man looking at the Mediterranean sun in the south",
81:"a globe showing the equator and a ship crossing it",82:"a ship's log written in an ancient script",83:"an old scroll with a mark of truth",84:"ruins of a small ancient harbor",85:"many hands writing letters around the world",
86:"a scroll with the alphabet glowing over the sea",87:"the walls of Carthage at sunset",88:"a golden laurel wreath on a stone pedestal",89:"an ancient ship sailing into the sunset"}
T={1:["hacia el 600 a. C.","el faraón Necao II"],17:["Biblos · Sidón · Tiro","Fenicia"],22:["el múrex","la púrpura de Tiro"],37:["814 a. C.","fundación de Cartago"],
47:["hacia el 1050 a. C.","22 letras"],55:["alef","«buey»"],69:["332 a. C.","el asedio de Tiro"],78:["Heródoto, IV, 42","«el sol a la derecha»"]}
EF={71:B,62:B,9:S,89:X,8:X,21:X,47:X,48:X,54:X,55:X}
P={k:A(L.get(k,SHIP),EF.get(k,E),T.get(k)) for k in range(1,90)}
M={6:63,17:16,18:7,22:59,23:51,24:55,29:6,37:40,38:5,39:2,64:25,65:26,67:18,69:34,72:17,73:22,74:47,87:44}; M_DE='proprio'
