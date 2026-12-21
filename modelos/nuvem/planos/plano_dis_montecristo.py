# Le Disciple — Monte-Cristo (investigacao). Personagens fictícios (silhuetas ok). Dumas: só retrato real. Château d'If: foto real quando chegar.
E='poeira'; S='estrelas'; X='nenhum'
A=lambda p,e=E,t=None: ('a',p,e,t) if t else ('a',p,e)
IF="a stone fortress on a rocky island off Marseille at dusk, sea all around"
LR="a golden laurel wreath on a stone pedestal"
L={1:"an old book open on its last page by candlelight",2:"an old book of 1844 on a table",3:"a prison key, a treasure chest and a dagger on a table",4:"an hourglass beside a dagger",5:"a door opening onto light",6:LR,7:"the old port of Marseille in 1815 with sailing ships",
8:"a young sailor on the deck of a ship at sunrise, silhouette",9:"a young couple holding hands by the sea, silhouettes",10:"three men whispering in a dark tavern, silhouettes",11:"soldiers arresting a young man at an engagement feast, silhouettes",12:IF,13:"a dark prison cell with a small barred window",14:"a hand scratching on a stone wall in darkness",
15:"an old man digging a tunnel by candlelight, silhouette",16:"an old man teaching a young prisoner by candlelight, silhouettes",17:"a letter of denunciation burning",18:"an old map of an island with a cross",19:"a sack sewn shut on a stone floor",20:"a sack falling from a fortress into the sea at night",21:"a mysterious count in a cloak at a Paris ball, silhouette",22:"chess pieces falling one by one",23:LR,
24:"a man alone on a cliff above the sea, silhouette",25:"a man looking at his hands in remorse, silhouette",26:"innocent people in tears in a salon, silhouettes",27:"a letter written with a quill at dawn",28:"a sunrise after a storm over the sea",29:IF,30:"a ship sailing toward the horizon at dawn",31:"a person at a crossroads between a dagger and an open hand",32:"an old fisherman's boat on the sea",33:"a ship sailing toward the horizon at dawn"}
T={7:["1815","Marseille"],12:["le château d'If","14 ans"],15:["l'abbé Faria",""],18:["Monte-Cristo",""]}
EF={1:X,2:X,3:X,4:X,5:X,6:X,17:'brasas',18:X,19:X,22:X,23:X,27:X,13:S,14:S,15:S,16:S,20:S}
P={k:A(L.get(k,IF),EF.get(k,E),T.get(k)) for k in range(1,34)}
M={}; M_DE='proprio'
FOTOS={12:1,29:1,24:2}
