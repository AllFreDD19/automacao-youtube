# Le Disciple — 1984 d'Orwell (investigacao). Orwell (pessoa real) NUNCA em animação: só foto real (M/FOTOS).
# Animações: Winston é ficção (silhuetas), cartazes de olho, telas, arquivos, ministérios brutalistas.
E='poeira'; S='estrelas'; X='nenhum'; C='chuva'
A=lambda p,e=E,t=None: ('a',p,e,t) if t else ('a',p,e)
LON="a grey dystopian city of brutalist concrete towers under a stormy sky, giant posters of a single eye"
L={1:"the numbers 2 + 2 = 5 written in chalk on a dark wall",2:"a cracked mirror reflecting a lonely silhouette",3:"an old typewriter with a page and a red lamp",4:"a giant eye on a poster watching an empty street",5:"a question mark of red light",6:"an old typewriter in a stone farmhouse",
7:"three surveillance screens in a dark room",8:"a notebook and a pencil under a lamp",9:"a golden laurel wreath on a stone pedestal",10:"a wild Scottish island with a lonely farmhouse, sea and clouds",11:"an old passport and a pen on a desk",12:"trenches in a Spanish hillside in 1937 with smoke",
13:"torn political posters on a wall in a Spanish city",14:"a rifle leaning on a ruined wall",15:"a farm with pigs standing on two legs, silhouettes",16:"a lonely white farmhouse on the island of Jura, sea and hills",17:"a bed by a window with medicine bottles",18:"hands typing on an old typewriter, papers everywhere",
19:"a stack of freshly printed books, 1949",20:"a candle going out by a window",21:"a lonely man in overalls on a grey street, silhouette",22:LON,23:"giant posters of a watching eye covering a building",24:"a glowing telescreen on the wall of a small grey apartment",25:"a gigantic pyramid-shaped concrete ministry building",26:"old newspapers being fed into a burning slot",
27:"a pile of old newspapers with words being erased",28:"a hand correcting a newspaper with a pen in a dim office",29:"a photograph with a person being erased",30:"a clock with hands spinning backwards",31:"a dictionary losing its pages",32:"words dissolving into dust from a page",
33:"the word liberté fading from a wall",34:"a shrinking dictionary on a desk",35:"two opposite arrows on a wall",36:"a giant slogan banner on a concrete ministry",37:"three slogan banners on a grey building",38:"a secret diary hidden behind a loose brick",
39:"a pencil writing 2 + 2 = 4 on paper",40:"dominoes falling in a row",41:"a golden laurel wreath on a stone pedestal",42:"a man arrested in a corridor by guards, silhouettes",43:"a hand raising four fingers under a harsh lamp",44:"four fingers casting five shadows",
45:"a door with a red light above it",46:"a surveillance camera turned off",47:"a man staring at his blurred reflection",48:"a broken compass on a table",49:"a heavy metal door with the number 101",50:"a giant poster of a watching eye at night in rain",
51:"a lighthouse warning in the storm",52:"many screens glowing in a dark city at night",53:"three lanterns on a path",54:"an open diary and a pen by a window",55:"a hand writing in a notebook by lamplight",56:"a dictionary open with one word highlighted",
57:"a magnifying glass over a newspaper",58:"an old book on a desk",59:"a golden laurel wreath on a stone pedestal",60:LON+", dawn breaking through clouds"}
T={1:["Orwell, 1984","2 + 2 = 5"],16:["Jura","Écosse, 1947"],19:["juin 1949","1984"],27:["1","contrôler le passé"],31:["2","la novlangue"],34:["3","la doublepensée"],49:["salle 101","la pire peur"]}
EF={50:C,22:C,10:E,1:X,3:X,5:X,8:X,9:X,11:X,30:X,31:X,33:X,34:X,35:X,39:X,40:X,41:X,44:X,46:X,48:X,53:X,56:X,59:X}
P={k:A(L.get(k,LON),EF.get(k,E),T.get(k)) for k in range(1,61)}
M={4:2,50:3,36:10,22:14,47:26,28:52,57:54,26:56,10:65,51:46}; M_DE='proprio'
FOTOS={11:1,12:2,51:3}  # Commons
