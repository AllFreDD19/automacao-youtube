# Le Disciple — Le Prince de Machiavel (reflexao). Machiavel, Borgia, Médicis, Rousseau: pessoas reais, NUNCA em animação, só obra real (M).
# Animações: Florença, objetos (livro, coroa, máscara), animais (raposa, leão), multidões anônimas. Violência só sugerida.
E='poeira'; S='estrelas'; X='nenhum'; B='brasas'; C='chuva'
A=lambda p,e=E,t=None: ('a',p,e,t) if t else ('a',p,e)
FL="Renaissance Florence with the great cathedral dome, red roofs and the Arno river"
L={1:"a crown balanced between a heart and a sword on a dark table",2:"a small old leather book with a crown on its cover, candlelight",3:"a prison cell door with iron bars in a stone wall",4:"a word carved in stone being covered by shadow",
5:"a book opened under a magnifying glass",6:"a door half open with light behind it",7:"a small farmhouse in the Tuscan hills at night with one lit window",8:"three lanterns on a path",9:"a crown and a heart on two plates of a scale",
10:"a fox and a lion standing face to face on a rocky hill",11:"a river with stone dikes under a stormy sky",12:"a golden laurel wreath on a stone pedestal",13:FL+" at sunset",14:FL+" in the fifteenth century, morning",
15:"a modest Florentine house with a wooden door",16:"a boy reading old Roman history books by a window",17:"the tower of a Renaissance palace above a crowded square",18:"a diplomat on horseback crossing mountain passes",
19:"a quill writing notes on a letter, candlelight",20:"a man on horseback in black armor seen from behind on a hill",21:"the keys and tiara of a Renaissance pope on a velvet cushion",22:"an army marching across Italian hills with banners",
23:"two riders meeting in a fortified camp at night, silhouettes",24:"a dark empty town square",25:"a stern governor's empty chair with a sword",26:"a crowd murmuring in a square at dusk",
27:"a Renaissance town square at winter dawn, a crowd in stunned silence, no gore",28:"a crowd looking at something with mixed faces, silhouettes",29:"a candle burning out beside a papal tiara",30:"a falling figure of a chess piece",
31:"soldiers with banners entering a Renaissance city gate",32:"a document with a list of names and a seal",33:"a dark prison corridor with a rope hanging from a beam, no person",34:"a closed mouth carved in stone",
35:"a small stone farmhouse among cypress trees in Tuscany at sunset",36:"a muddy country road under a gray sky",37:"a letter being sealed with red wax",38:"peasants playing cards at a rustic inn table",
39:"rich court robes laid out on a chair beside muddy boots",40:"a candlelit study where ghostly figures of ancient Romans seem to sit and talk",41:"old books opening by themselves in lamplight",42:"a clock and a candle in a quiet study at night",
43:"a manuscript titled De principatibus on a desk",44:"a crown and a heart on two plates of a scale",45:"a sword lying on a heart-shaped stone",46:"a weathervane spinning in the wind",
47:"soldiers kneeling and offering their swords",48:"the same soldiers walking away at dusk",49:"a chain and a padlock on a throne",50:"a lantern revealing a hidden inscription",
51:"a king's shadow keeping a distance from a crowd",52:"a house with a closed treasure chest and a family in silhouette",53:"a coin purse and a funeral candle",54:"a crown with a thin line between light and shadow",
55:"an open book with a fox and a lion drawn in its margins",56:"a law book and a sword side by side",57:"a fox and a lion walking together through a forest",58:"a question mark made of light",
59:"a fox sniffing at a hidden trap in the grass",60:"a lion roaring at wolves on a rocky hill",61:"storm clouds gathering over a palace",62:"a broken seal on a treaty",63:"a golden mask in front of a shadowed face",
64:"a crowd looking at a masked figure on a balcony from far",65:"a scale weighing an arrow and a target",66:"an open book with a sentence crossed out",67:"a road leading to a castle at the end",
68:"a golden laurel wreath on a stone pedestal",69:"an hourglass turned upside down",70:"a manuscript tied with a ribbon and a seal of red balls on gold",71:"a closed palace door",72:"a sixteenth-century printing press producing pages",
73:"a book chained and locked in a church library",74:"a thick volume of history open on a desk",75:"a crowd of citizens debating in an ancient republican assembly",76:"a people voting with stones in urns",
77:"an eighteenth-century writing desk with a quill",78:"a book turning from shadow into light",79:"a crown lying on an open book of laws",80:"a throne in an empty hall",81:"a curtain drawn back to reveal a stage",
82:"a mirror reflecting a candle exactly",83:"a simple family table at evening",84:"a wheel of fortune turning in the sky",85:"a river in flood breaking through fields and trees",86:"water overflowing a riverbank",
87:"workers building stone dikes by a calm river",88:"a river half wild and half calm",89:"a strong dike holding back a storm",90:"three lanterns on a path",91:"a clear mirror in a dark room",92:"a fox hiding near a path, alert",
93:"a small stone wall built beside a calm river",94:"a closed book on a grave with a laurel branch",95:"a lit window in a Tuscan farmhouse at night",96:"an ancient war banner and a bamboo scroll",97:"a golden laurel wreath on a stone pedestal",98:FL+" at sunrise"}
T={14:["Florence","1469"],17:["1498","secrétaire de la République"],27:["Cesena","décembre 1502"],31:["1512","retour des Médicis"],37:["10 décembre 1513","lettre à Vettori"],
55:["chapitre XVIII","le renard et le lion"],73:["1559","l'Index"],78:["Rousseau","Du contrat social"],85:["chapitre XXV","la fortune"]}
EF={85:C,86:C,61:C,7:S,95:S,40:S,2:X,9:X,12:X,44:X,49:X,54:X,58:X,63:X,65:X,66:X,68:X,97:X}
P={k:A(L.get(k,FL),EF.get(k,E),T.get(k)) for k in range(1,99)}
M={13:18,14:67,17:61,16:129,21:14,23:15,31:36,35:19,36:24,40:138,41:134,57:89,59:98,60:87,70:31,74:132,77:161,78:166,85:118,88:121,98:66,68:68}; M_DE='proprio'
