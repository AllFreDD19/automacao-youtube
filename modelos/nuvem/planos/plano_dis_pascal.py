# Le Disciple — Les Pensées de Pascal (reflexao). Pascal (pessoa real) só em gravuras reais.
E='poeira'; S='estrelas'; X='nenhum'
A=lambda p,e=E,t=None: ('a',p,e,t) if t else ('a',p,e)
L={1:"a 17th century Paris street at night, a candle in a window",2:"hands unstitching the lining of an old coat by candlelight",
3:"a folded parchment with one large word written at the top",4:"hundreds of paper fragments pinned in bundles on a desk",5:"an old printed book from 1670 on a desk",
7:"three lanterns on a path under the stars",8:"a single reed by the water under a starry sky",9:"a folded parchment sewn into cloth",
10:"the town of Clermont in Auvergne with volcanic hills, 17th century",11:"a 17th century study with books and geometry instruments",
12:"geometric figures drawn in charcoal on a wooden floor",13:"a father's hand resting on an open geometry book",14:"a desk covered with tax ledgers by candlelight",
15:"a brass calculating machine with numbered wheels",16:"a glass tube of mercury on a mountain summit",17:"a barometer with mercury and clouds",
20:"an empty desk with medicine bottles",21:"an elegant 17th century Paris salon with card games",22:"an empty quiet room with a chair and a window",
23:"a quiet bedroom with nothing but a chair",24:"a phone glowing on a table in a dark room",25:"an hourglass on a table in an empty room",
26:"a man pacing restlessly in a room",27:"a hollow shadow inside a person",28:"people dancing at a ball, a war banner and a crowded market",
29:"hunters on horseback chasing a hare across a field",30:"a hare escaping while hunters keep riding",31:"a king alone on a throne in an empty hall",
33:"a door to a quiet room left open",34:"a person sitting alone, calm, by a window at dawn",35:"a clock with hands pointing to the past and the future",
36:"a curtain hiding the present moment",37:"a road toward a horizon that never comes",39:"a single reed bending by a lake under the stars",
40:"a drop of water falling on a reed",41:"a reed bent by the wind",42:"a glowing mind above a vast starry universe",43:"an open book with a quill and a candle",
44:"a scale with a crown on one side and a broken mirror on the other",45:"an ancient Egyptian queen's profile carved on a coin",46:"an angel's wing and a wolf's shadow",
47:"two faces of one mask",48:"an old 17th century telescope pointed at the stars",49:"a tiny insect with a universe inside it",
50:"a person standing between the stars above and tiny atoms below",51:"a candle in a dark window",52:"a candle and a clock at midnight in a 17th century room",
53:"a hand copying a text onto parchment by candlelight",54:"a parchment glowing with light",55:"a light breaking through darkness",56:"two hands meeting in light",
57:"a compass and a heart side by side",58:"a sleeping person dreaming of stars",59:"an old abbey in a quiet valley, 17th century",60:"letters with ink and a quill",
61:"a balance scale weighing coins and a light",62:"a coin spinning in the air",63:"a scale tipping toward the light",64:"scholars debating around a table",
65:"an empty bed and a candle going out",67:"a quiet room with a chair at night",68:"a starry sky over a lake",69:"scattered paper fragments glowing",
70:"a lantern glowing on a windowsill at night"}
T={1:["août 1662","Paris"],5:["1670","Pensées"],6:["1623 – 1662","Blaise Pascal"],10:["1623","Clermont, en Auvergne"],15:["1642","la Pascaline"],
16:["1648","le puy de Dôme"],18:["1647","René Descartes"],22:["premier secret","le divertissement"],39:["deuxième secret","le roseau pensant"],
52:["23 novembre 1654","la nuit de feu"],54:["troisième secret","le Mémorial"],59:["","Port-Royal"],65:["19 août 1662","Pascal meurt à 39 ans"],
66:["1670","les Pensées"]}
EF={7:S,8:S,39:S,42:S,48:S,51:S,58:S,68:S,70:S}
M_DE='projetos/coreano-acervo-filosofos'
M={6:162,18:277,19:273,66:169}
V_DE='projetos/coreano-acervo-videos'
V={32:[105,1],38:[41,2]}
P={k:A(L.get(k,"an old book in lamplight"),EF.get(k,E),T.get(k)) for k in range(1,71)}
