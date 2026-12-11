# Le Disciple — Schopenhauer : l'art d'être heureux. Paleta reflexao. Pessoa real só em obra real (sem animação dele).
E='poeira'; S='estrelas'; C='chuva'; X='nenhum'
A=lambda p,e=E,t=None: ('a',p,e,t) if t else ('a',p,e)
L={1:"a 19th century Frankfurt apartment full of books at dawn, an empty armchair and a white poodle waiting",
3:"visitors in 19th century coats gathered around a long dinner table in an old hotel",5:"unwrapped gifts in a big empty house at night",
6:"an old pendulum clock in a dim room",7:"three doors of light in a dark stone wall",9:"the Baltic port of Danzig in 1788 with tall merchant ships",
10:"an elegant 18th century salon with candles, books and a harpsichord",11:"galley convicts in chains at an old French harbor",
12:"a dark canal beside a merchant warehouse at night",13:"rain on the window of a rich merchant's house",
16:"a thick old book on a desk by candlelight, 1818",17:"a 19th century German university lecture hall",
18:"a crowded lecture hall seen through a door, and an almost empty one beside it",19:"a blind dark wind moving through trees, stones and animals",
20:"a seed sprouting from the earth, a stone falling, a deer running",21:"a puppet pulled by invisible threads",
22:"dream bubbles showing a house, a crown and a gift",23:"hands unwrapping a long-awaited gift in warm light",
24:"the same gift forgotten on a dusty shelf",25:"a great pendulum swinging between a dark storm and a grey fog",
26:"an empty picture frame on a table full of food",27:"a small pebble inside an old leather shoe",28:"a trap hidden on a forest path, seen from above",
30:"a yawning rich man in a palace and a poor man carrying bread",31:"a shop window with expensive things, a passer-by walking away",
32:"an empty 19th century city street at night during an epidemic, a cart and lanterns",33:"old houses along the Main river in Frankfurt, 19th century",
34:"a white poodle walking along a river path in the afternoon",35:"a flute and manuscripts on a desk by a window at dawn",
36:"an old book with a Greek motto engraved on the first page",37:"three treasure chests in a dim library",
38:"a lantern glowing inside a quiet room",39:"a crowd applauding a pedestal of gold coins",40:"a lantern carried through many rooms",
41:"a beggar smiling in the sun and an empty royal bed with medicine",42:"many eyes watching from the dark",43:"a head filled with other people's faces",
47:"an open book of a life by a fireplace",48:"old letters and a pair of glasses by a fireplace",50:"an hourglass with the sand stopped in the middle",
52:"a door of light opening in a dark wall",54:"a flute and sheet music in candlelight",55:"a grand piano in a candlelit hall with a silent audience",
56:"two hands reaching toward each other through a broken wall",57:"a person comforting a crying stranger on a bench",
58:"a hand stopping a whip raised over a frightened dog",60:"an old book of Indian scriptures beside a small Buddha statue on a desk",
61:"a dog chasing its own tail, then lying calmly in the sun",62:"a lone figure on a hilltop at dawn",
63:"a simple gravestone in an old cemetery with ivy",64:"a laurel wreath turning into dust",65:"an old bookshop in Leipzig with one book glowing on the counter",
68:"three treasure chests under the moon",70:"a lantern glowing on a windowsill at night"}
T={4:["1788 – 1860","Arthur Schopenhauer"],9:["1788","Dantzig"],14:["Weimar","Goethe"],
16:["1818","Le Monde comme volonté et comme représentation"],25:["La vie oscille comme un pendule","de la souffrance à l'ennui"],
32:["1831","le choléra à Berlin"],33:["","Francfort-sur-le-Main"],36:["Aristote, en exergue","le sage cherche l'absence de douleur"],
37:["Les trois trésors","ce que l'on est · ce que l'on a · ce que l'on représente"],44:["Parerga et Paralipomena","les porcs-épics"],
47:["Aphorismes","40 ans de texte, 30 ans de commentaire"],59:["","les Upanishads"],63:["Francfort","« Arthur Schopenhauer »"],
65:["1865","Leipzig"]}
EF={13:C,6:X,12:S,32:S,63:E,68:S,70:S}
M_DE='projetos/coreano-acervo-filosofos'
M={2:13,4:9,14:228,15:10,44:(34,'projetos/coreano-schopenhauer-2'),45:(46,'projetos/coreano-schopenhauer-2'),
   46:(41,'projetos/coreano-schopenhauer-2'),53:224,59:199,66:220}
V_DE='projetos/coreano-acervo-videos'
V={8:[39,1],29:[102,1],49:[75,1],51:[41,2],67:[63,2],69:[39,12]}
P={k:A(L.get(k,"an old book in lamplight"),EF.get(k,E),T.get(k)) for k in range(1,71)}
