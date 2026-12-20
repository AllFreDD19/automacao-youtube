# Le Disciple — Kierkegaard (reflexao). Kierkegaard, o pai, Regine: pessoas reais, NUNCA em animação, só obra real (M).
# Animações: Copenhague do séc. XIX, objetos (diário, pena, anel), paisagens (charneca, mar, precipício), multidões anônimas.
E='poeira'; S='estrelas'; X='nenhum'; C='chuva'
A=lambda p,e=E,t=None: ('a',p,e,t) if t else ('a',p,e)
CPH="nineteenth-century Copenhagen with church spires, canals and old merchant houses"
L={1:"a narrow mountain ledge above a deep abyss in mist",2:"an old leather journal and a quill in a Danish study by candlelight",3:"an open cage door with a bird flying out at dusk",4:"a door half open with light behind it",
5:"a short candle burning in a dark room",6:"a broken engagement ring on an old letter",7:"stacks of philosophy books with a single lamp",8:"three lanterns on a path",9:"a locked family chest in a dark attic",
10:"a single rose on a windowsill in the rain",11:"three paths diverging in a misty field",12:"a golden laurel wreath on a stone pedestal",13:CPH+" at dawn",14:CPH+", a merchant house on a square",
15:"a wool merchant's shop with bales of wool and a dark coat on a hook",16:"a heavy cloud over a wealthy house",17:"a barren windswept heath in Jutland with a few sheep",18:"a lonely hill on a heath under a stormy sky, a shepherd's staff left on the ground",
19:"a dark storm cloud over a family house",20:"a black mourning veil on a chair",21:"seven candles, five of them extinguished",22:"an hourglass with the number 34 carved on it",23:"a child's shadow on a long dark corridor",
24:"a lively nineteenth-century café and theater at night",25:"a question mark drawn in candle smoke",26:"a beach in northern Denmark at sunset, a notebook left on a rock",27:"an open journal with a single line of handwriting",
28:"an elegant nineteenth-century Copenhagen street in spring",29:"an engagement ring in a small velvet box",30:"a man's shadow hesitating before a door",31:"a heavy dark cloud inside a room",32:"a returned ring on a letter",
33:"a cold empty room with a closed window",34:"a church wedding in the distance, seen through a window, silhouettes",35:"a single chair by a window at night",36:"a sealed will on a desk",37:"several masks on a writing desk with books",
38:"several quills writing different manuscripts",39:"a mountain at dawn with a knife and a ram caught in a thicket, no people",40:"a book with a title page and a single candle",41:"a narrow mountain ledge above a deep abyss in mist",42:"looking down from a high cliff into fog",
43:"many doors in a long corridor, all open",44:"a crossroads under a stormy sky",45:"a school slate with a single word written in chalk",46:"a lantern on a dark staircase",47:"a golden laurel wreath on a stone pedestal",48:"a candle in a dark room",
49:"three paths in a forest at dawn",50:"a nineteenth-century masked ball with dancers, silhouettes",51:"wine glasses, playing cards and theater masks on a table at night",52:"an empty ballroom after the party, scattered masks",53:"a handshake over a signed promise",
54:"a sturdy oak tree on a hill",55:"a small Danish village church at dusk",56:"a figure leaping across a dark gap toward light, silhouette",57:"a door half open with light behind it",58:"a bridge crossing a misty river",59:"an open window with morning light",
60:"a dense crowd in a city square, silhouettes",61:"a crowd of identical umbrellas in the rain",62:"faceless crowd walking in the same direction",63:"a flock of sheep following each other",64:"a single person stepping out of a crowd, silhouette",
65:"a dark mirror reflecting nothing",66:"a clock with no hands",67:"people hurrying in a street, blurred",68:"a seed sprouting in cracked earth",69:"rain on a window at night",70:"a satirical newspaper with a caricature of a man in uneven trousers",
71:"children pointing in a cobbled street, silhouettes",72:"a quill and a walking stick by a door",73:"a nineteenth-century hospital corridor at night",74:"an open journal with handwriting and a candle",75:"three lanterns on a path",
76:"a person standing at the edge of a cliff at sunrise, calm, silhouette",77:"a notebook by the sea with a pen",78:"a path along the sea in Denmark",79:"a walking stick on a country road",80:"a winding path through fields toward the sunrise",
81:"a boulder at the top of a mountain at dawn",82:"a golden laurel wreath on a stone pedestal",83:CPH+" at sunset"}
T={1:["Le Concept d'angoisse","1844"],14:["Copenhague","1813"],17:["les landes du Jutland","le berger"],26:["Gilleleje","1835"],29:["Regine Olsen","1840"],
50:["le stade","esthétique"],53:["le stade","éthique"],55:["le stade","religieux"],61:["« la foule est","la non-vérité »"],70:["1846","Le Corsaire"]}
EF={69:C,10:C,61:C,13:E,26:S,83:S,5:X,6:X,9:X,12:X,21:X,22:X,25:X,27:X,36:X,37:X,45:X,47:X,65:X,66:X,82:X}
P={k:A(L.get(k,CPH),EF.get(k,E),T.get(k)) for k in range(1,84)}
M={13:8,15:65,16:60,17:25,18:21,19:24,26:29,31:55,35:7,39:43,41:33,42:36,55:6,60:75,61:76,70:85,72:96,79:94}; M_DE='proprio'
