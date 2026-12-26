# Le Disciple — La Métamorphose (melancolia). Kafka (pessoa real) NUNCA em animação; só foto real (M/FOTOS).
# Gregor/família são ficção: silhuetas; o inseto nunca desenhado (pedido do próprio Kafka): sombras, porta fechada.
E='poeira'; S='estrelas'; X='nenhum'; C='chuva'
A=lambda p,e=E,t=None: ('a',p,e,t) if t else ('a',p,e)
PRA="Prague old town with gothic towers, the Charles bridge and the Vltava river in fog, early twentieth century, no people"
L={1:"a narrow bed in a small room at dawn with a huge strange shadow on the wall",2:"an old book open at the first page by a window",3:"a closed bedroom door with light under it",4:"an alarm clock on a nightstand showing late",5:"a question mark of light",6:"three oil lamps on a stone path",
7:"an insurance office of 1910 with ledgers and a desk lamp",8:"a family dinner table with an empty chair",9:"a small book on a desk",10:"a golden laurel wreath on a stone pedestal",11:PRA,12:"a Prague street with shops in the 1880s",13:"a huge shadow of a standing man over a small chair",
14:"a long handwritten letter in an envelope never sent",15:"an office of 1910 with stacks of files",16:"a desk lamp lit at night and handwritten pages",17:"a candle and an inkpot at midnight",18:"handwritten manuscript pages in winter by a window",19:"a stack of small printed books, 1915",20:"a book cover with a closed door instead of a picture",
21:"a question mark of light",22:"a mirror covered with a cloth",23:"a travelling salesman's sample case and a hat",24:"a train at four in the morning in the dark",25:"a family portrait frame on a wall, faces hidden in shadow",26:"a bed with tangled sheets in grey morning light",27:"a man in a coat knocking at an apartment door, silhouette",
28:"a door opening into a dark room, people recoiling in silhouette",29:"a walking stick on the floor before a closed door",30:"a bowl of food left on the floor before a door",31:"an ear pressed against a door, silhouette",32:"a family counting coins on a table",33:"an old man's uniform jacket on a chair",34:"three strange hats on a coat rack in a hallway",
35:"red apples rolling on a wooden floor",36:"a single red apple on a dark floor",37:"a golden laurel wreath on a stone pedestal",38:"a violin played in a parlor, silhouettes",39:"three men standing up from chairs, silhouettes",40:"a young woman's silhouette pointing at a closed door",41:"the word ça written in chalk on a door",
42:"a moonlit empty room with a window open",43:"a tram on a sunny Prague street in spring",44:"a sunny countryside path in spring",45:"a key turning in a lock",46:"a mirror showing a normal room",47:"a price tag hanging on an empty chair",48:"coins stacked on a table, warm light",
49:"an empty chair pushed into a corner",50:"a sanatorium window with winter light",51:"a stove with manuscripts beside it, not burning",52:"a bookshelf full of books",53:"three oil lamps on a stone path",54:"a scale weighing a heart against coins",55:"an elderly person's hands holding a cup, no face",56:"a desk lamp lit at night with a notebook",
57:"an old book on a desk",58:"a golden laurel wreath on a stone pedestal",59:PRA+", sunrise"}
T={2:["Franz Kafka","La Métamorphose"],12:["1883","Prague"],19:["1915","La Métamorphose"],41:["« ça »","plus « il »"],47:["aimé","parce qu'utile ?"],51:["Max Brod","« brûle tout »"]}
EF={42:S,11:E,24:C,1:X,2:X,3:X,4:X,5:X,6:X,9:X,10:X,14:X,20:X,21:X,22:X,30:X,35:X,36:X,37:X,41:X,45:X,47:X,48:X,53:X,54:X,58:X}
P={k:A(L.get(k,PRA),EF.get(k,E),T.get(k)) for k in range(1,60)}
M={1:35,11:10,12:24,35:46}; M_DE='proprio'
FOTOS={12:1,50:1}  # Commons
