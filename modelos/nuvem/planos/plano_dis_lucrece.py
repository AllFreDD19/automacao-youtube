# Le Disciple — Lucrèce (misterio). Lucrèce/Épicure/Pogge: NUNCA em animação; só obra real. Animações: pergaminhos, mosteiro, átomos, mar, espelho.
E='poeira'; S='estrelas'; X='nenhum'
A=lambda p,e=E,t=None: ('a',p,e,t) if t else ('a',p,e)
AT="glowing atoms falling in a dark void, one swerving"
LR="a golden laurel wreath on a stone pedestal"
L={1:"an ancient Latin scroll open by candlelight",2:"an ancient Latin scroll open by candlelight",3:"a scroll crumbling into dust",4:"a dusty medieval monastery library with manuscripts on shelves",5:"a candle flame in the dark",6:"three oil lamps on a stone path",7:"an old manuscript on a shelf with a beam of light",8:AT,9:"a starry night sky over a calm sea",10:LR,11:"ancient Rome at dusk with temples and smoke",
12:"ancient Rome burning in civil war at night, silhouettes",13:"six scrolls tied with red ribbons on a table",14:"chains breaking into birds",15:"temples in storm clouds, a dark cave, a shadowy afterlife river",16:"monks walking in a monastery cloister in the Middle Ages, silhouettes",17:"a hand pulling a manuscript from a dusty shelf in a monastery",18:"scribes copying manuscripts by candlelight, silhouettes",19:"a map of Europe with lights spreading from Italy",
20:AT,21:"a light bulb of glowing particles",22:"atoms falling in straight parallel lines in darkness",23:AT,24:"one glowing particle deviating from the others",25:"atoms colliding and forming a flower of light",26:"a bird flying free out of a cage of light",27:"a stormy sea with a small ship seen from a calm shore",28:"a person standing calmly on a cliff above a storm, silhouette",29:LR,
30:"a candle and an hourglass",31:"a sunlit room with a person reading, silhouette",32:"an empty chair in a dark room",33:"a flower closing at night",34:"a vast starry sky before dawn",35:"a mirror reflecting a peaceful night sky",36:"a calm landscape at dusk",37:"a banquet table after a joyful meal with an empty chair",38:"a door opening onto a sunrise",39:"a person breathing freely on a hill at dawn, silhouette",40:"a person writing in a notebook by lamplight",41:"two paths: one in light, one in fog",42:"two ancient Greek theatre masks, one laughing",43:"a starry night sky over a calm sea"}
T={13:["De la nature des choses","6 livres"],17:["1417","le Pogge"],24:["le clinamen",""],31:["« la mort","n'est rien pour nous »"]}
EF={5:X,1:X,2:X,3:X,6:X,10:X,13:X,14:X,21:X,29:X,30:X,35:S,9:S,34:S,43:S,8:S,20:S,22:S,23:S,24:S,25:S,12:'brasas',27:'chuva',28:'chuva'}
P={k:A(L.get(k,AT),EF.get(k,E),T.get(k)) for k in range(1,44)}
M={2:4,20:14,13:12,27:17,18:29,16:30,7:39}; M_DE='proprio'
FOTOS={}
