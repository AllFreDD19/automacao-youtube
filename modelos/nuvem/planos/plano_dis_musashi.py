# Le Disciple — Musashi (epico). Musashi: só autorretrato/obras reais; animações com samurais anônimos em silhueta, Japão Edo.
E='poeira'; S='estrelas'; X='nenhum'
A=lambda p,e=E,t=None: ('a',p,e,t) if t else ('a',p,e)
JP="misty Japanese mountains with pine trees at dawn, a small wooden temple, no people"
LR="a golden laurel wreath on a stone pedestal"
L={1:"a lone samurai with two swords on a hill at sunset, silhouette",2:"the mouth of a rocky cave in the mountains of southern Japan",3:"a samurai sitting in meditation, silhouette",4:"an old Japanese book open on a low table",5:"an ink brush painting a bird on a branch",6:"a sword and an ink brush crossed",7:LR,8:JP,
9:"samurai armies on a misty battlefield, silhouettes",10:"a young boy with a wooden stick facing a man, silhouettes",11:"a wandering samurai walking on a mountain road, silhouette",12:"a samurai holding a long and a short sword, silhouette",13:"a small island at dawn with two boats, silhouettes",14:"a man in a rowing boat carving an oar into a wooden sword, silhouette",15:"a furious samurai throwing a scabbard into the sea, silhouette",16:"a rocky cave with five hundred stone statues in the mountains",17:"a scroll and an ink brush by candlelight in a cave",
18:"five scrolls lying on a low table",19:"a stone garden with raked sand",20:"a Japanese carpenter planing wood, silhouette",21:"water pouring into a bowl",22:"a calm samurai standing under a waterfall, silhouette",23:"a samurai drawing a sword in flames, silhouette",24:"wind blowing through bamboo",25:"an empty sky over mountains with one circle drawn in ink",26:"a single sword on a stand in an empty room",27:"a samurai looking at a far mountain, silhouette",28:LR,
29:"an ink brush and a sword",30:"a sword resting beside an ink brush and paper",31:"a path splitting into many paths in mountains",32:"a shrike on a withered branch, ink painting",33:"an old samurai writing by candlelight, silhouette",34:"a fallen leaf on still water",35:"a calm lake reflecting mountains",36:"a cluttered desk being cleared",37:"an ancient Chinese general on a hill, silhouette",38:JP}
T={3:["Miyamoto Musashi","~1584 – 1645"],13:["1612","Sasaki Kojirô"],16:["Reigandô",""],18:["Terre · Eau · Feu","Vent · Vide"],26:["« ne rien faire","d'inutile »"]}
EF={2:X,4:X,5:X,6:X,7:X,17:S,18:X,21:X,25:X,26:X,28:X,29:X,30:X,32:X,34:X,36:X,24:'chuva'}
P={k:A(L.get(k,JP),EF.get(k,E),T.get(k)) for k in range(1,39)}
M={11:9,23:30,26:36,10:35,13:3,9:28,17:13}; M_DE='proprio'
FOTOS={32:1,16:2,2:3,3:4}
