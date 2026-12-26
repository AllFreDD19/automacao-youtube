# Le Disciple — Don Quichotte (natureza). Personagens fictícios (silhuetas ok). Cervantès: só retrato real.
E='poeira'; S='estrelas'; X='nenhum'
A=lambda p,e=E,t=None: ('a',p,e,t) if t else ('a',p,e)
MA="the dry plains of La Mancha with windmills on a hill at golden hour"
LR="a golden laurel wreath on a stone pedestal"
L={1:"an old man reading books of chivalry by candlelight, silhouette",2:"a thin old knight on a skinny horse with a lance, silhouette",3:"an old Spanish book of 1605",4:"a thin knight and a round squire on a donkey, silhouettes",5:"a door opening onto light",6:LR,7:MA,
8:"an old quill and inkwell",9:"galleys fighting at sea in the sixteenth century, smoke",10:"a prisoner in chains looking at the sea from a fortress, silhouette",11:"a printing press in the seventeenth century",12:"a small manor house in La Mancha",13:"a thin knight bowing before a peasant girl, silhouettes",14:MA,15:"a knight charging windmills with a lance, silhouette",16:"a knight thrown in the air by a windmill sail, silhouette",17:"a flock of sheep in a dusty plain seen as an army",18:"a knight beaten and lying on the road, silhouette",
19:"a round squire looking at the stars, silhouette",20:"a thin knight speaking wisely to his squire under a tree, silhouettes",21:"a squire sitting on a governor's chair judging villagers, silhouettes",22:LR,23:MA,24:"a knight holding a lance toward the sunrise, silhouette",25:"a windmill and a giant shadow",26:"mocking people pointing at a knight, silhouettes",27:"a knight returning home on a tired horse at dusk, silhouette",28:"an old man in bed surrounded by family, silhouettes",29:"an empty armour by a window",30:"a squire with feet on the ground, silhouette",31:"a knight looking at a star, silhouette",32:"a windmill at dusk",33:"a broken lance in the grass",34:"an old fisherman's boat on the sea",35:MA}
T={9:["1571","Lépante"],11:["1605","Don Quichotte"],14:["les moulins à vent",""]}
EF={3:X,5:X,6:X,8:X,22:X,29:X,9:'brasas',19:S,31:S}
P={k:A(L.get(k,MA),EF.get(k,E),T.get(k)) for k in range(1,36)}
M={15:5,2:8,19:2,8:24,3:3,18:11}; M_DE='proprio'
FOTOS={}
