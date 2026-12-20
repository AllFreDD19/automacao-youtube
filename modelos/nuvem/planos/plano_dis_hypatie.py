# Le Disciple — Hypatie (reflexao). Hypatie/Synésios/Cyrille são pessoas reais: NUNCA em animação, só obra real (M);
# animações: Alexandria, objetos (astrolábio, rolos, carro vazio), multidões anônimas. Violência nunca mostrada (só sugestão).
E='poeira'; S='estrelas'; X='nenhum'
A=lambda p,e=E,t=None: ('a',p,e,t) if t else ('a',p,e)
ALX="the ancient city of Alexandria by the sea with the great lighthouse in the distance"
L={1:ALX+" at dawn in late antiquity",2:"an empty horse-drawn chariot crossing a busy ancient street, seen from far",3:"an astrolabe, a scroll of geometry and a lamp on a table",4:"distinguished citizens in togas gathered in a hall, listening",
5:"an angry crowd gathering in a narrow ancient street, silhouettes",6:"a fallen scroll on the paving stones of an empty street",7:"a door half open with light behind it",8:"books, poems and film reels piled in lamplight",9:"a fake quote written on a modern screen, crossed out",
10:"a veil of legend lifting to reveal an old scroll",11:"two crowds shouting at each other across a square",12:"a person sitting quietly thinking amid noise",13:"three lanterns on a path",14:"students of different origins sitting around a teacher's empty chair",
15:"an ancient library with empty shelves and dust",16:"a single candle in a dark room",17:"an open book with light rising from its pages",18:ALX+" seen from the sea",19:"a city plan of Alexandria drawn on papyrus",20:"scholars arriving by ship at a great harbor",
21:"an ancient institute with colonnades and scholars studying",22:"geometric figures drawn in sand with a stick",23:"a scroll of mathematics and a child's small hands",24:"an astronomer's instruments under the night sky",25:"a teacher's lamp passing to a younger hand",
26:"pages of ancient mathematical treatises with curves and numbers",27:"conic sections drawn on a wax tablet",28:"a star map and an armillary sphere",29:"a study full of scrolls opening onto a sunny street",30:"a scroll of Plato on a marble bench",
31:"a philosopher's cloak hanging on a chair by a window over the city",32:"a door opening onto light",33:"a circle of students listening under a colonnade",34:"a divided city: temple, church and synagogue on three hills",35:"tension in a city square, guards between groups",
36:"students of different backgrounds sharing scrolls",37:"a young man writing a letter at a desk in Cyrene",38:"letters tied with string, a seal",39:"a letter beginning with respectful greetings by lamplight",40:"an astrolabe and a hydrometer being assembled",
41:"a bridge of light connecting people across a divide",42:"two people calmly discussing over a scroll",43:"a small island of light in a stormy sea",44:"a group of people walking together at sunrise",45:"two friends sharing a book",
46:"a famous library burning in a dramatic legend painting style, crossed by doubt",47:"an hourglass beside old scrolls",48:"dusty shelves of a declining library over centuries",49:"a great temple with columns being torn down",50:"a crowd with ropes pulling down a statue",
51:"a modern phone showing a viral quote with a question mark",52:"an ink pen correcting a false sentence",53:"a statue of legend covering a real face",54:"a path leading to a more complex truth",55:"a new bishop's staff entering a city",
56:"a firm hand gripping a staff",57:"two palaces facing each other across a square",58:"riots in ancient streets, smoke in the distance",59:"a governor's chair and a philosopher's scroll on the same table",60:"influential guests arriving at a house at night",
61:"whispers passing from mouth to ear through a crowd, silhouettes",62:"a shadow growing over a city wall",63:"a church historian writing by lamplight",64:"an empty chariot stopped in a street, its horses gone",65:"broken pottery shards on the ground",
66:"a historian's quill pausing over a page",67:"an old scroll with a condemnation written in it",68:"a lamp lit on a writing desk",69:"a whisper drawn as smoke",70:"a person stopping before speaking, hand raised",
71:"a rumor as a dark cloud over a city",72:"two people from different backgrounds talking at a table",73:"a calm conversation in a café",74:"two hands shaking after a debate",75:"a magnifying glass over a page",76:"a quote on a screen with a search for its source",
77:"a true old scroll beside a shiny fake one",78:"an empty chariot under a grey sky",79:"a scroll of mathematics and a woman's empty chair",80:"empty library shelves",81:"two powers pulling a rope with a lamp in the middle",
82:"a small light in the middle of a storm",83:"faded scrolls crumbling into dust",84:"a scroll being copied by many hands through centuries",85:"a lamp passed from hand to hand through the ages",86:"a cup of hemlock on a stone table in Athens",
87:"a lantern lit on a doorstep at sunset",88:ALX+" at sunset"}
T={1:["Alexandrie","mars 415"],21:["le Musée d'Alexandrie","Euclide · Ératosthène"],24:["Théon","le père d'Hypatie"],37:["Synésios de Cyrène","l'élève"],
46:["le mythe","de la bibliothèque"],49:["391","le Sérapéum"],55:["412","l'évêque Cyrille"],63:["Socrate le Scolastique","Histoire ecclésiastique"]}
EF={1:E,87:S,9:X,26:X,27:X,51:X,52:X,75:X,76:X,77:X}
P={k:A(L.get(k,ALX),EF.get(k,E),T.get(k)) for k in range(1,89)}
M={3:23,18:21,19:10,20:14,22:31,24:43,28:42,40:30,49:44,58:6,64:5}; M_DE='proprio'
