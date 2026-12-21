# Le Disciple — Arendt, la banalité du mal (reflexao). Arendt, Eichmann, Hitler: NUNCA em animação; só foto real (M/FOTOS).
# Animações SEM pessoas reconhecíveis: objetos (carimbos, trens, gaiola de vidro, passaporte), cidades, silhuetas anônimas.
E='poeira'; S='estrelas'; X='nenhum'; C='chuva'
A=lambda p,e=E,t=None: ('a',p,e,t) if t else ('a',p,e)
BER="a German city of the early twentieth century with old stone buildings and a river at dusk, no people"
L={1:"an ordinary office rubber stamp on a pile of documents in harsh light",2:"an empty courtroom with wooden benches and a glass booth, 1961",3:"a giant shadow of a monster on a wall",4:"an ordinary grey office desk with files and a pen",5:"a tiny rubber stamp casting an enormous shadow",6:"a question mark of light",
7:"three oil lamps on a stone path",8:"an old suitcase and a worn passport on a railway platform",9:"a glass booth in an empty courtroom",10:"a candle burning in darkness",11:"a golden laurel wreath on a stone pedestal",12:BER,13:"a quiet street of a German town in 1906 with old houses",
14:"an old university lecture hall with wooden benches, no people",15:"red banners with dark shadows over a German city street in 1933, no symbols",16:"a bare interrogation room with a lamp and a chair",17:"Paris rooftops at dusk in the 1930s",18:"barbed wire around a camp in southern France under a grey sky",19:"a ship arriving in New York harbor in 1941 with the skyline",
20:"a passport torn in half on a table",21:"a lonely silhouette outside a closed gate",22:"a thick old book with a dark cover on a desk",23:"a mirror in a dark room",24:"a quiet street in Buenos Aires at night in 1960",25:"a Jerusalem courthouse building in 1961",26:"an old typewriter with a press badge",
27:"a bulletproof glass booth with headphones on a table",28:"bureaucratic forms and identical stamps",29:"a man's shadow facing a wall, no face",30:"an ordinary filing cabinet in grey light",31:"railway timetables and train schedules on a desk",32:"a book with a red cover on a desk",33:"an immense dark field of railway tracks",
34:"an ordinary hat on a coat rack",35:"broken teacups on a table",36:"a golden laurel wreath on a stone pedestal",37:"a dark root under the earth",38:"an empty chair facing a blank wall",39:"a closed book and a pair of glasses",40:"a hand stopping a turning wheel",
41:"two chairs facing each other in an empty room",42:"a mirror reflecting a candle",43:"an empty witness stand in shadow",44:"a crowd of identical umbrellas in rain",45:"a sunrise over a city",46:"a newborn's tiny hand in light, no face",47:"a seedling growing through a crack in concrete",
48:"a first step on a path at dawn",49:"a New York apartment desk with a typewriter and an unfinished page",50:"three oil lamps on a stone path",51:"a hand pausing over a stamp",52:"a newspaper full of slogans",53:"a candle and a journal on a nightstand",54:"an old book on a desk",55:"a golden laurel wreath on a stone pedestal",56:BER+", sunrise"}
T={1:["Hannah Arendt","la banalité du mal"],13:["1906","Hanovre"],20:["18 ans","apatride"],25:["1961","procès Eichmann"],32:["1963","Eichmann à Jérusalem"],41:["penser","dialogue silencieux"],48:["agir","c'est commencer"]}
EF={10:S,45:S,24:C,1:X,3:X,4:X,5:X,6:X,7:X,11:X,20:X,22:X,23:X,26:X,28:X,30:X,31:X,32:X,34:X,35:X,36:X,37:X,39:X,42:X,50:X,51:X,52:X,55:X}
P={k:A(L.get(k,BER),EF.get(k,E),T.get(k)) for k in range(1,57)}
M={8:17,20:18,17:38,44:40,25:13,23:11}; M_DE='proprio'
FOTOS={2:2,27:1}  # Commons
