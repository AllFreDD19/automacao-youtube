# Impérios — Houthis (investigacao, ATUAL). Sem pessoas reais em animação; sem bandeiras inventadas; combatentes só em silhueta anônima.
E='poeira'; S='estrelas'; X='nenhum'
A=lambda p,e=E,t=None: ('a',p,e,t) if t else ('a',p,e)
YE="the rugged mountains of northern Yemen with stone tower houses on the peaks at dusk, no people"
LR="a golden laurel wreath on a stone pedestal"
L={1:"a missile trail rising in the night sky over a desert coast",2:"an empty seaport with cranes at night under a red sky",3:"a container ship on the Red Sea at dusk",4:"a missile flying toward a power station at night",5:"a narrow sea strait between two desert coasts seen from above",6:"a door opening onto light",7:LR,8:YE,
9:YE,10:"an old stone house in the mountains with a carved wooden door",11:"armed men on pickup trucks entering an old city of tower houses, silhouettes",12:"fighter jets flying over desert mountains at sunset, silhouettes",13:"an empty market and a queue for water in a ruined street, silhouettes",14:"a white dove over a ruined city at dawn",15:LR,
16:"a helicopter landing on the deck of a car carrier ship at sea, silhouettes",17:"a dark sea with a single burning ship far away",18:"a narrow sea strait between two desert coasts seen from above",19:"drones flying low over the sea toward a ship at night",20:"a cargo ship sinking in the sea, bow raised",21:"container ships sailing around the Cape of Good Hope",22:"a warship launching missiles at night",23:"explosions on a distant coastline at night",24:"two hands shaking over a map of the Red Sea",25:"a calm sea at sunrise with ships",
26:"storm clouds gathering over a calm sea",27:"missiles crossing a night sky over a desert",28:"a missile streaking toward a Saudi desert city at night",29:"a fortified coastline with old forts and boats",30:"a power station burning at night",31:"smoke over an old city of tower houses",32:"a door opening onto light",33:"a cheap drone on a table next to a map",34:"a ruined street with children walking, silhouettes",35:"smoke rising over a port at night",36:"a woman and children walking past ruins, silhouettes",37:"a narrow strait between mountains at sunset",38:LR}
T={11:["2014","Sanaa"],16:["noviembre de 2023","Galaxy Leader"],18:["Bab el Mandeb",""],28:["13 de julio de 2026","ataques contra Arabia Saudí"],35:["hasta el 19 de diciembre de 2026",""]}
EF={6:X,7:X,10:X,14:X,15:X,24:X,32:X,33:X,38:X,1:S,4:S,19:S,22:S,27:S,28:S,23:'brasas',30:'brasas',31:'brasas',35:'brasas'}
P={k:A(L.get(k,YE),EF.get(k,E),T.get(k)) for k in range(1,39)}
M={}; M_DE='proprio'
FOTOS={11:1,36:2,18:3,19:4,22:5,29:6,37:7}
