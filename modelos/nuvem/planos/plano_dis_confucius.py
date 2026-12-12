# Le Disciple — Confucius (reflexao). Confucius (pessoa real) só em obras reais (M, acervo próprio e coreano-acervo-filosofos).
# Animações: evitar pagodes/samurais anacrônicos; China antiga (dinastia Zhou), casas de madeira e telhado simples.
E='poeira'; S='estrelas'; X='nenhum'
A=lambda p,e=E,t=None: ('a',p,e,t) if t else ('a',p,e)
ZH="ancient Chinese Zhou dynasty"
L={1:"misty mountains and rivers of ancient China at dusk",2:"a wooden stable burning at night in an "+ZH+" town",3:"horses running in a field in ancient China",
4:"disciples in long robes waiting anxiously in a courtyard at night",5:"an old bamboo book with characters, lit by a lamp",6:"a closed wooden door with light behind it",
8:"many people across East Asia reading the same old book, silhouettes",9:"an old teacher looking out at a wide landscape, melancholic",10:"a family, colleagues and neighbors as silhouettes around a table",
11:"two people turning their backs on each other after an argument",12:"three lanterns on a garden path",13:"two hands offering each other a cup of tea",14:"a scholar in a long robe standing upright on a hill",
16:"an open book with light rising from its pages",17:"the small "+ZH+" kingdom of Lu with walls and fields",18:"a poor noble house with a small garden in "+ZH+" China",19:"a mother weaving cloth by a lamp while a small boy watches",
20:"a young man counting sacks in a granary and herding cattle",21:"a young man reading bamboo slips under a tree",22:"a scholar writing on bamboo slips by a lamp",23:"a boy of fifteen studying, then a man of thirty standing firm",
24:"a man of forty walking calmly, a man of fifty looking at the sky",25:"an old man listening with a gentle smile",26:"an old man walking freely in a garden in harmony",27:"a long mountain path climbed step by step",
29:"a path that becomes one with a river",30:"crumbling walls and a broken royal banner in "+ZH+" China",31:"warring armies with chariots on a plain in ancient China",32:"a doctor's herbs and an old scholar thinking",
33:"a teacher with students of all origins, rich and poor, sitting together",35:"a young poor disciple smiling with a bowl of rice in a narrow alley",36:"a narrow poor alley with a single bowl and a gourd of water",37:"a young man reading joyfully in a poor room",
38:"an old teacher weeping beside a grave",39:"disciples watching their teacher grieve",40:"a golden scroll with a single character",41:"a disciple bowing to ask a question to his teacher",
42:"a single Chinese character written with a brush on paper",43:"two people facing each other like mirrors",44:"a brush resting on a scroll",45:"one hand pushing a gift on another",46:"a hand gently withdrawn, offering respect",
47:"a person bowing slightly in respect",48:"a person stepping into another person's shoes, silhouettes",49:"words like arrows flying toward a person",50:"a person waiting alone at a door, the other arriving late",
51:"two people walking together on a mountain path",52:"a warm light passing between two people",53:"the Chinese character for humanity painted with a brush",54:"two people sharing an umbrella in the rain",
55:"a group of people walking together at sunrise",56:"two friends sharing tea",57:"a scholar in front of a palace gate",58:"a scholar presenting a scroll to a ruler, seen from behind",
59:"an official hall in an "+ZH+" palace",60:"a prince with musicians and dancers ignoring a scholar",61:"a man leaving a city gate with a few followers",62:"a long road through many kingdoms",
63:"a small group of travelers with a cart crossing mountains",64:"travelers threatened by soldiers on a road",65:"exhausted travelers sitting by an empty pot",66:"an angry disciple speaking to his calm teacher",
67:"an old teacher standing firm and serene in poverty",68:"a man losing his temper, throwing a bowl",69:"a noble scholar in simple robes",70:"a prince's son in rich robes",71:"a poor farmer reading, glowing with dignity",
72:"many different people climbing the same stairs of learning",73:"a scroll with a list of rules",74:"a man examining himself in a mirror while another points at others",75:"a group in harmony but each different, like instruments",
76:"a man listening silently, then acting",77:"three travelers walking on a road",78:"a man learning from a good and a bad example",79:"a candle lighting only part of a dark room",80:"a person thinking among piles of newspapers",
81:"a brush correcting a character on a scroll",82:"words not matching things, a confused crowd",83:"a father, a son and a ruler each in their place",84:"a person whose shadow matches their body exactly",85:"a parent sitting with a child",
86:"an old man returning to his home village",87:"an empty throne and a closed gate",88:"an old teacher with students and old scrolls",89:"a quiet grave under pine trees",90:"disciples in white mourning robes at a grave",
91:"a lone disciple in a hut next to a grave",92:"a lamp lit on a writing desk",93:"a mirror on a table",94:"a person pausing before speaking, hand on chest",95:"a person imagining being in another's place",
96:"a softer word replacing a harsh one, drawn as light",97:"two people passing in a street",98:"a person admiring another's kindness",99:"a person seeing their own flaw in another",100:"a teacher's lesson drawn as a lantern",
101:"a parent, a friend, a colleague",102:"a person reflecting at night by a lamp",103:"a stable at night with smoke",104:"disciples expecting a question about money",105:"an old teacher asking with concern: is anyone hurt",
106:"horses running free in the distance, unnoticed",107:"a person helping another stand up",108:"burnt coins and a laurel ignored",109:"a warm light between two people",110:"a person rushing to help someone after a fire",
111:"a lantern lit on a doorstep at sunset",112:"an old book of sayings open by a lamp",113:"misty mountains at dawn"}
T={1:["Chine","Ve siècle av. J.-C."],7:["Kong Fuzi","Confucius"],17:["551 av. J.-C.","royaume de Lu"],22:["Entretiens, II, 4","«à quinze ans… à soixante-dix ans»"],
34:["Sima Qian","3 000 disciples"],42:["shu (恕)","la réciprocité"],53:["ren (仁)","l'humanité"],62:["vers 497 av. J.-C.","quatorze ans d'errance"],
69:["junzi (君子)","l'homme de bien"],79:["Entretiens, II, 17","«savoir ce que l'on ne sait pas»"],89:["479 av. J.-C.","mort de Confucius"],105:["Entretiens, X","«quelqu'un a-t-il été blessé ?»"]}
EF={2:'brasas',103:'brasas',38:'chuva',89:S,111:S,5:X,40:X,42:X,44:X,53:X,73:X,81:X,92:X,93:X,112:X}
P={k:A(L.get(k,"misty mountains of ancient China"),EF.get(k,E),T.get(k)) for k in range(1,114)}
F='projetos/coreano-acervo-filosofos'
M={7:10,15:(177,F),28:28,33:1,34:(170,F),58:8,62:20,3:30,106:34,21:15,88:16,90:(174,F),26:50}; M_DE='proprio'
