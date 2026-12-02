E='poeira'; S='estrelas'; B='brasas'; C='chuva'; N='neve'; X='nenhum'
A=lambda p,e=E,t=None: ('a',p,e,t) if t else ('a',p,e)
L={1:"a round stone tower of a French chateau in winter at dawn, a Latin inscription painted on a wall inside",2:"a magistrate's robe and hat hung on a chair, a quiet tower room",
3:"a quill pen and an inkwell on an empty desk in a tower room",4:"an old book opening with light coming out of its pages",5:"a medal with a balance spinning in the air",
6:"a horse galloping riderless on a country road",7:"lanterns in a library",8:"a sixteenth century chateau among vineyards in the Perigord",
9:"a small child in a crib, a musician playing a lute at dawn",10:"servants and a tutor speaking to a child, Latin words floating",11:"a sixteenth century courtroom in Bordeaux",
12:"two friends in sixteenth century clothes talking by a window",13:"two chairs side by side by a fireplace",14:"a candle burning low beside a sickbed",
15:"two shadows walking together, one fading",16:"a man writing alone at night by candlelight, seen from behind",17:"a round tower with a chapel, a bedroom and a library above",
18:"Latin and Greek inscriptions painted on wooden ceiling beams of a library",19:"a round library with a thousand old books",20:"many small objects on a table: a cup, a feather, a skull, a flower",
21:"a page of an old book with handwritten notes in the margins",22:"an open old book, first page",23:"a mirror reflecting an old book",24:"a simple meal of fish on a sixteenth century table",
25:"an honest portrait sketch on paper",26:"a sieve filtering grain",27:"a child reading under a tree",28:"many different people standing in a row, all lit the same",
29:"a silver medal with a balance",30:"a balance with equal plates glowing",31:"burning houses and fighting crowds in a sixteenth century town at night",32:"a calm man standing still amid an angry crowd",
33:"an eye, an ear and a mind as symbols drifting",34:"a man looking up at the stars from a library window",35:"a cat playing with a ribbon on a library floor",
36:"a tiny figure looking at a huge world through a keyhole",37:"an open window onto a wide landscape",38:"Brazilian natives with feathers meeting French nobles in a Renaissance city",
39:"a scale weighing two civilizations",40:"two different peoples looking at each other through a glass",41:"a country road in the Perigord with horsemen",
42:"a man lying on the ground beside a road, a horse running away",43:"soft light like falling asleep",44:"a blurred world seen through half closed eyes",
45:"a skull and a book on a desk",46:"autumn leaves falling gently",47:"a cabbage garden at sunset with a gardening tool",48:"a vegetable garden being tended",
49:"a carriage traveling through the Alps toward Italy",50:"a sixteenth century city hall with a crowd",51:"a mask and a face side by side",52:"a stack of three volumes of an old book",
53:"an old book closing with light",54:"an old man's hands holding a cane",55:"an hourglass with heavy golden sand",56:"a man looking at his reflection in a pond",
57:"a river in motion",58:"a chateau at dusk in September",59:"a young woman holding an old book to her chest",60:"dancing couples in a sixteenth century garden",
61:"a beautiful orchard with fruit trees and a path",62:"a person walking slowly in an orchard",63:"a hand gently guiding a bird back to a branch",64:"an empty royal throne",
65:"a simple life: bread, wine, a window, a garden",66:"a person breathing calmly by a window",67:"an orchard at morning",68:"a balance and two people talking",
69:"a person eating slowly at a table",70:"a notebook and a pen at night",71:"an old book on a desk with sunlight",72:"a person sitting peacefully with a book",73:"lanterns over a chateau"}
T={1:["28 février 1571","LA TOUR"],8:["1533","MICHEL DE MONTAIGNE"],12:["1563","LA BOÉTIE"],22:["1580","LES ESSAIS"],29:["1576","QUE SAIS-JE ?"],
31:["1572","LA SAINT-BARTHÉLEMY"],38:["Rouen, 1562","DES CANNIBALES"],50:["1581-1585","MAIRE DE BORDEAUX"],61:["De l'expérience","QUAND JE DANSE, JE DANSE"]}
EF={7:S,14:B,16:B,31:B,34:S,46:N,73:S,43:X,44:X}
P={k:A(v,EF.get(k,E),T.get(k)) for k,v in L.items()}
