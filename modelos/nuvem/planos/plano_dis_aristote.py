# Le Disciple — Éthique à Nicomaque (reflexao). Aristote/Platon/Alexandre só em obras reais (M, acervo próprio).
E='poeira'; S='estrelas'; X='nenhum'
A=lambda p,e=E,t=None: ('a',p,e,t) if t else ('a',p,e)
SW="a single swallow flying over a field at the first light of spring"
L={1:SW,2:"an old book of proverbs open in lamplight",3:"an ancient Greek scroll on a marble table",4:"a person standing alone in a field watching a bird",
5:"one bright sunny day in a calendar of grey days",6:"a closed door with light behind it",7:"an ancient Greek philosopher's study with scrolls and specimens",
8:"an old teacher and a young prince reading together in a garden, seen from behind",9:"a row of ancient books with one glowing",10:"a crossroads under a starry sky",
11:"people running in many directions in a busy city",12:"coins, a laurel crown, a wine cup and a locked chest on a table",13:"a person sitting alone in a large empty luxurious room",
14:"an arrow stuck far from the center of a target",15:"three lanterns on a garden path",16:"a balance scale with a wrestler's silhouette beside it",17:"two friends walking together under olive trees at sunset",
18:"an open book with light rising from its pages",19:"the green hills of northern Greece with a small ancient town by the sea",20:"a small ancient Macedonian town of Stagira on a hill by the sea",
21:"a physician's tools and herbs in an ancient royal court",22:"a boy observing a shell and a beetle with great attention",23:"a young man arriving at the gates of an ancient Athenian school in an olive grove",
24:"a young man reading surrounded by stacks of scrolls",25:"an ancient school with covered walkways and a garden",26:"a teacher walking among columns followed by students",
27:"students walking together under a covered colonnade",28:"animals, stars, a lyre and a scroll arranged on a table",29:"a philosopher looking up at the night sky",
30:"a young man gathering pages of notes into a book",31:"a simple handwritten notebook",32:"a lively classroom in an ancient garden",
33:"an arrow flying toward a target",34:"a physician, a shipbuilder and a general, each at work",35:"a staircase of steps each leading to another",
36:"coins turning into a house and a meal",37:"a glowing mountaintop above all other peaks",38:"a radiant sunrise over a calm sea",39:"a quill writing on a scroll",
40:"an archer drawing a bow, aiming at a clear target",41:"an archer shooting blindly in fog",42:"a door opening onto sunlight",43:"a feast table with wine and fruit",
44:"a crown of laurel and a purse of gold",45:"a herd of cattle grazing peacefully",46:"a crowd applauding a man on a podium, then turning away",47:"a coin being used as a key",
48:"a flute player in an ancient theatre",49:"a sculptor carving marble, an eye drawn on a scroll",50:"a plant, a horse and a thinking person side by side",
51:"a person reflecting by lamplight",52:"a person tending a garden every day",53:"a passing emotion as fading smoke versus a steady flame",54:"hands working at a craft day after day",
55:"a long road through the seasons",56:"a single swallow flying alone over a cold field",57:"a single sunny moment in a long life drawn as a path",58:"a bird cage opening",
59:"a person smiling calmly on a grey rainy day",60:"a tired person sitting on a step after work, peaceful",61:"spring slowly filling a valley with flowers",
62:"a golden Greek word on a scroll",63:"a sharp knife cutting bread cleanly",64:"a horse running freely across a plain",65:"a staircase rising into light",
66:"a phrase carved in marble",67:"a young musician practicing the lyre and a builder laying stones",68:"a seedling growing day by day in a garden",69:"footprints worn into a path by repetition",
70:"a book about courage closed on a table",71:"a person taking one brave step across a small stream",72:"a group of people walking together at sunrise",73:"two people sharing a book on a bench",
74:"a balance scale perfectly level",75:"a narrow path between two cliffs",76:"a soldier between a fleeing man and a reckless man charging",77:"a hand neither clutching nor throwing away coins",
78:"a calm person between an angry crowd and a sleeping man",79:"a lukewarm cup of water versus a precise target",80:"an ancient wrestler's silhouette eating a large meal",
81:"an ancient wrestler with broad shoulders carrying a calf",82:"two plates of food, one huge and one tiny",83:"a giant wrestler and a thin beginner at the same table",
84:"a tailor measuring different people",85:"a narrow mountain path",86:"a man shouting in anger in a marketplace",87:"a calm man speaking firmly and rightly to another",
88:"an archer practicing at a target at dawn",89:"a tree leaning to one side",90:"a cautious person stepping forward boldly",91:"an impulsive person pausing with hand raised",
92:"hands straightening a bent wooden stick",93:"two old scrolls tied together",94:"two friends talking by a fire",95:"a lonely rich man in a palace and two poor friends laughing together",
96:"three doors in a row",97:"two merchants shaking hands",98:"colleagues working side by side",99:"a handshake breaking apart",100:"young people laughing at a festival",
101:"friends dancing at night",102:"a party ending, lanterns going out",103:"two old friends sitting quietly together",104:"a person caring for a friend who is ill",
105:"a gift given without expectation",106:"a single rare flower in a field",107:"an hourglass beside two cups of tea",108:"two people sharing a meal with a small bowl of salt",
109:"two silhouettes facing each other like a mirror",110:"a person looking into a mirror that shows a friend",111:"two people climbing a mountain together, helping each other",
112:"an old philosopher leaving a city by boat",113:"an angry ancient Athenian crowd",114:"a philosopher looking back at a city with a cup of hemlock in memory",
115:"an island coast at sunset in Greece",116:"a lamp lit on a writing desk",117:"a target painted on a sheet of paper",118:"a person writing a list on paper",
119:"a list with arrows pointing to one goal",120:"an arrow returning to the right target",121:"a bent stick being straightened",122:"a purse and an angry face side by side, balanced",
123:"a small step on a path toward the center",124:"a bowl of salt on a wooden table",125:"two friends walking on a beach",126:"two friends sharing a meal",127:"a friendship drawn as two trees with roots entwined",
128:SW,129:"one bright day among many",130:"a second swallow joining the first",131:"a flock of swallows arriving over a blossoming valley",132:"spring blooming fully over the countryside",
133:"a lantern lit on a doorstep at sunset",134:"a swallow resting on a windowsill",135:"swallows flying into a golden sky"}
T={1:["Aristote","«une hirondelle ne fait pas le printemps»"],20:["384 av. J.-C.","Stagire"],25:["335 av. J.-C.","le Lycée"],38:["eudaimonia","le bonheur"],
52:["Éthique à Nicomaque, I","«une activité de l'âme conforme à la vertu»"],62:["aretè","l'excellence"],66:["Éthique à Nicomaque, II","«on devient juste en pratiquant la justice»"],
74:["deuxième secret","le juste milieu"],81:["Milon de Crotone","le lutteur"],96:["troisième secret","trois amitiés"],109:["Aristote","«un autre soi-même»"],115:["322 av. J.-C.","Chalcis"]}
EF={29:S,133:S,12:X,31:X,47:X,62:X,66:X,82:X,93:X,117:X,118:X,119:X,124:X}
P={k:A(L[k],EF.get(k,E),T.get(k)) for k in range(1,136)}
M={1:44,7:9,8:13,23:29,24:8,25:10,26:30,36:28,40:46,56:41,67:62,80:35,81:34,83:31,113:14,128:42,130:39}; M_DE='proprio'
