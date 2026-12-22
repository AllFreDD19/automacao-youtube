# Impérios — Indo (epico, antigo). Sem reis/pessoas reais; animações: cidade de tijolos, Grande Banho, selos, rio Indo; nada de templos hindus ou pagodes.
E='poeira'; S='estrelas'; X='nenhum'
A=lambda p,e=E,t=None: ('a',p,e,t) if t else ('a',p,e)
MO="an ancient city of baked mud bricks with flat roofs and straight streets on a plain by a wide river, golden hour, no people"
LR="a golden laurel wreath on a stone pedestal"
L={1:MO,2:"an ancient brick city with no palace and no temple, only houses and streets",3:"a map of the ancient world with the Indus valley glowing",4:"small square stone seals with unknown signs",5:"the wide Indus river at sunset",6:"a door opening onto light",7:LR,8:"the Indus river plain at dawn with fields",
9:"archaeologists in the 1920s digging a mound with workers, silhouettes",10:"identical bricks and stone seals laid out on a table",11:"an old newspaper of 1924 announcing a discovery",12:MO,13:"stacks of identical baked bricks",14:"a set of stone cube weights on a scale",15:LR,
16:"a large rectangular brick pool with steps in an ancient city",17:"a covered brick drain along an ancient street",18:"ancient wooden boats sailing from a river mouth to the sea",19:"a small square stone seal with a one-horned animal",20:"an empty throne of mud bricks crumbling",21:"an empty ancient brick city under dust",22:"cracked dry earth around an ancient brick city",23:"chariots and warriors in dust, a faded idea, silhouettes",24:"a door opening onto light",
25:"a dried river bed under a cloudy sky",26:"an empty brick street with dust blowing",27:"families leaving an ancient city with bundles and oxen, silhouettes",28:"ruins of a brick city half buried in dust",29:"ancient brick ruins at sunset",30:"a collapsed Bronze Age palace at sunset",31:LR}
T={11:["1924","John Marshall"],12:["~2600 a.C.",""],16:["el Gran Baño",""],22:["~1900 a.C.",""]}
EF={4:X,6:X,7:X,10:X,11:X,13:X,14:X,15:X,19:X,20:X,24:X,31:X}
P={k:A(L.get(k,MO),EF.get(k,E),T.get(k)) for k in range(1,32)}
M={19:1,4:3,10:4}; M_DE='proprio'
FOTOS={1:1,17:2,21:3,12:4,26:5,28:4}
