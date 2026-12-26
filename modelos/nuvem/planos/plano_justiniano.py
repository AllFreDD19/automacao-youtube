# Impérios — Justiniano (epico, antigo). Justiniano/Teodora/Belisário: NUNCA em animação; só mosaicos reais (San Vitale). Santa Sofia: foto real. Sem minaretes nas animações (século VI).
E='poeira'; S='estrelas'; X='nenhum'
A=lambda p,e=E,t=None: ('a',p,e,t) if t else ('a',p,e)
CO="the Byzantine city of Constantinople in the sixth century by the Bosphorus with domes and walls, no minarets, golden hour, no people"
LR="a golden laurel wreath on a stone pedestal"
L={1:"a Byzantine city burning at night, domes and walls, no minarets",2:"an angry crowd with torches in a hippodrome, silhouettes",3:"ships waiting at a palace harbour at night",4:CO,5:"a giant Byzantine dome under construction with scaffolding",6:"a dark cloud of plague over a city",7:"a door opening onto light",8:"a candle flame in the dark",9:LR,10:CO,
11:"a purple imperial cloak and a jewelled crown on a throne",12:"a peasant's plough in a field at dawn",13:"a bear in a hippodrome arena with an empty theatre stage",14:"an old law book with a quill",15:"the hippodrome of Constantinople full of people, silhouettes",16:"two crowds in blue and green banners in a hippodrome, silhouettes",17:"a Byzantine city burning at night, domes and walls, no minarets",18:"a purple cloak folded like a shroud",19:"the empty hippodrome at dawn after the massacre",20:LR,
21:"a giant Byzantine dome under construction with scaffolding",22:"workers building a huge dome, silhouettes",23:"light streaming through windows under a vast dome",24:"stacks of ancient law books and scrolls",25:"a fleet of Byzantine ships sailing west",26:"soldiers entering Rome through a gate, silhouettes",27:"a Roman eagle standard raised at sunrise",28:"a dark cloud of plague over a city",
29:"rats on the docks of an ancient port at night",30:"carts carrying bodies through empty streets at night, silhouettes",31:"a skeleton in an ancient grave studied by scientists",32:"an empty imperial throne",33:"empty fields and abandoned villages",34:"a single candle on a tomb",35:"warriors on horseback entering Italy through the Alps, silhouettes",36:"a sunset over ruins",37:CO,38:"a dark cloud of plague over a city",39:LR}
T={11:["527","Justiniano"],15:["532","la revuelta de Nika"],22:["532 – 537","Santa Sofía"],29:["541","la peste"]}
EF={7:X,8:X,9:X,11:X,14:X,18:X,20:X,24:X,32:X,39:X,1:'brasas',17:'brasas',3:S,29:S,30:S}
P={k:A(L.get(k,CO),EF.get(k,E),T.get(k)) for k in range(1,40)}
M={32:3,27:2,18:23,10:16}; M_DE='proprio'
FOTOS={4:1,11:1,34:1,13:2,33:2,21:3,37:3,23:4}
