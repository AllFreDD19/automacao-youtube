# Impérios — Cleopatra (epico, antigo). Cleopatra, César, Antonio, Octavio, Pompeyo: pessoas reais, NUNCA em animação,
# só obra real (M: moedas, bustos, pinturas). Animações: Alexandria, palácios, navios de época, objetos.
E='poeira'; S='estrelas'; X='nenhum'; B='brasas'
A=lambda p,e=E,t=None: ('a',p,e,t) if t else ('a',p,e)
AX="the ancient Greek city of Alexandria by the sea with the Pharos lighthouse, white colonnades and palaces"
GAL="an ancient Roman war galley with a ram, one square sail and rows of oars"
L={1:"an empty golden throne of an Egyptian queen in a palace hall with columns",2:"the Great Pyramids of Giza at sunset and a crescent moon above",3:"the Great Pyramids of Giza in the desert, ancient and weathered",
4:"an hourglass in front of the pyramids",5:"a golden Egyptian crown with a cobra resting on a Greek column",6:"the mountains of ancient Macedonia with a Greek temple",7:"two Roman legion eagles facing each other",
8:"ancient war galleys clashing at sea",9:"a basket of figs on a marble table, a shadow of a snake",10:"a door half open with light behind it",11:"a golden laurel wreath on a stone pedestal",12:AX+" at dawn",
13:"the city of Babylon at night, a royal palace with torches",14:"a map of the ancient world divided into kingdoms",15:"an Egyptian temple wall with carved pharaohs and Greek letters",16:AX+", ships in the harbor",
17:"an Egyptian temple relief of a pharaoh making offerings",18:"papyrus scrolls in Greek and Egyptian hieroglyphs on a desk",19:"ambassadors in different robes arriving at a palace hall, silhouettes",20:"a bronze mirror and jewelry on a dressing table",
21:"a lyre with many strings beside an oil lamp",22:"the royal palace of Alexandria at night by the sea",23:"granaries full of wheat by the Nile, a Roman eagle shadow over them",24:"two thrones side by side, one smaller",
25:"a caravan of soldiers leaving a city into the desert at night",26:"a chess-like board game with Egyptian pieces",27:"Roman legions marching under eagles",28:GAL+" arriving at an Egyptian shore",29:"a small boat on a beach at dusk, a dropped Roman helmet",
30:"Roman ships entering the harbor of Alexandria",31:"the corridors of an Egyptian palace with guards at night",32:"a small boat rowing at night toward a palace by the sea",33:"a rolled bedding sack carried through a palace corridor at night",
34:"a rolled Persian carpet crossed out beside a linen sack",35:"a Roman general's red cloak and an Egyptian crown on the same table",36:"the Nile river at dusk with reeds",37:"an Egyptian crown placed back on a throne",
38:"an ancient cradle in a palace room with lamps",39:"a golden laurel wreath on a stone pedestal",40:"a candle in a dark room",41:"a villa with gardens on the bank of the Tiber river in ancient Rome",42:"Roman senators in togas whispering, silhouettes",
43:"the Roman senate hall with daggers on the floor, no people",44:"a dark sky over ancient Rome",45:"a ship sailing back to Alexandria at sunset",46:"a Roman general's tent with standards in the East",47:"an ancient city on a river with mountains behind",
48:"a golden barge with purple sails and silver oars on a river, flutes and lyres",49:AX+" in winter",50:"a sun and a moon carved in gold side by side",51:"a Roman villa at night with a single lit window",52:"a map of the Roman world split between East and West",
53:"a ceremony in a great gymnasium with golden thrones, crowd seen from far",54:"a scroll being read to a crowd in the Roman forum",55:"a Roman forum with a crowd listening to a speaker, silhouettes",56:"Roman legions boarding ships",57:"a declaration of war scroll with a seal",
58:"two great fleets of ancient galleys facing each other at sea off Greece",59:"ancient galleys with purple sails escaping southward from a battle",60:"burning galleys sinking at sea at dusk",61:"a question mark of light over the sea",
62:"a fallen Roman sword on a marble floor, no people",63:"an oil lamp burning out in a palace room",64:"Roman soldiers guarding the gates of an Egyptian palace",65:"a closed tomb door with Egyptian carvings",66:"a royal bed of an Egyptian palace with a golden diadem lying on it, no people",
67:"a question mark carved on a stone",68:"a basket of figs with a small snake hidden among them",69:"an old scroll of Plutarch by a lamp",70:"a small glass vial and a snake on a table",71:"sand dunes covering an ancient tomb entrance",
72:"a Roman eagle standard planted in front of an Egyptian temple",73:"a laurel crown and a Roman imperial scepter",74:"a falling Egyptian crown",75:AX+" under Roman flags",76:"a marble statue of a woman's profile in shadow, no face visible",
77:"a map of Alexander's empire",78:"a golden laurel wreath on a stone pedestal",79:"the Nile at sunset with a felucca"}
T={2:["Cleopatra","más cerca de la Luna que de las pirámides"],13:["323 a. C.","muere Alejandro Magno"],22:["69 a. C.","nace Cleopatra"],32:["48 a. C.","Cleopatra y César"],
43:["15 de marzo del 44 a. C.","los idus de marzo"],48:["41 a. C.","Tarso"],58:["2 de septiembre del 31 a. C.","batalla de Actium"],66:["agosto del 30 a. C.","muere Cleopatra"],73:["27 a. C.","Augusto"]}
EF={60:B,43:X,2:S,9:X,14:X,26:X,34:X,50:X,57:X,61:X,67:X,68:X,70:X,11:X,39:X,78:X}
P={k:A(L.get(k,AX),EF.get(k,E),T.get(k)) for k in range(1,80)}
M={1:6,2:166,5:34,13:30,14:22,15:25,16:40,17:113,18:88,23:97,30:41,35:46,36:105,41:5,43:47,46:57,49:10,51:72,52:61,53:62,54:153,58:7,66:9,72:119,79:106}; M_DE='proprio'
