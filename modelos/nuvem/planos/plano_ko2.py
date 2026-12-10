E='poeira'; S='estrelas'; B='brasas'; C='chuva'; N='neve'; X='nenhum'
A=lambda p,e=E,t=None: ('a',p,e,t) if t else ('a',p,e)
L={1:"the curved eaves of a traditional Korean hanok roof in the rain",2:"single raindrops falling slowly from a roof edge",3:"a flat stone step under the eaves of a Korean house",
4:"small hollows worn into a stone step by dripping water",5:"water dripping onto a stone, close up",6:"a thin stream of water and a large rock",7:"a woman sitting on a wooden floor looking at the rain",
8:"an old Chinese sage silhouette walking in misty mountains",9:"an old sage riding an ox through mountains",10:"a calm river flowing between mountains",11:"three lanterns floating on a river",
12:"water flowing down to the lowest valley",13:"a farmer resting beside a growing rice field",14:"an empty clay bowl in moonlight",15:"a white moon jar beside a clay bowl",16:"a quiet room with a moon jar at night",
17:"a path of stepping stones across a stream",18:"ancient bamboo scrolls in mist",19:"an ancient Chinese historian writing on bamboo strips",20:"an ancient royal library with scrolls on shelves",
21:"an old man leaving a city gate toward the west",22:"an old sage riding a water buffalo",23:"a mountain pass gate with a guard bowing to an old traveler",24:"a guard kneeling with folded hands before a sage",
25:"a sage writing on bamboo strips at a mountain gate",26:"a lone figure on an ox disappearing into the western sunset",27:"a bundle of bamboo strips tied with string",28:"a scroll unrolled on a low table",
29:"many books in many languages on shelves",30:"mist covering an ancient road",31:"many hands passing a scroll from generation to generation",32:"a quiet voice like ripples on a lake",33:"a stream flowing gently downhill",
34:"an open scroll with brush and ink",35:"a road disappearing into clouds",36:"a mountain river winding through valleys",37:"a hand trying to hold water",38:"a finger pointing at a river",39:"a clear drop of water",
40:"an old scroll lit by a lamp",41:"water reflecting the moon",42:"a river watering fields and villages below",43:"a waterfall in a misty valley",44:"water flowing into the lowest point of a valley",
45:"a stream flowing around a large rock",46:"a river reaching the open sea",47:"water nourishing roots of plants",48:"a flower blooming beside a stream",49:"an office worker walking in the rain with an umbrella",
50:"an old sage sitting by a river",51:"soft water ripples",52:"a waterfall pounding a large rock",53:"a mountain stream that has carved round smooth rocks",54:"a river slowly carving a canyon",
55:"a sage looking at a newborn baby",56:"a stiff dry tree and a soft green willow",57:"a young green sprout in spring",58:"a willow bending in the wind beside a broken stiff branch",59:"a tense figure with clenched fists",
60:"two people turning their backs to each other",61:"a wilting flower",62:"a candle glowing softly",63:"lanterns floating to many houses",64:"a man sitting still by a river",65:"a woman lying on a sofa doing nothing",
66:"a fork in a forest path",67:"a boat drifting with the current",68:"a sailor setting a sail with the wind",69:"a person walking with the flow of a river",70:"a gardener watering a young tree",
71:"a hand pulling a young plant out of the ground",72:"a farmer waiting by a field under the sun",73:"footprints on a long mountain path",74:"a traveler taking the first step on a long road",
75:"stones stacked one by one into a tower",76:"a small seed becoming a tree",77:"a person looking at their reflection in still water",78:"a person standing calm on a mountain top",79:"a hand gently opening instead of a fist",
80:"a calm figure meditating by a waterfall",81:"an ancient scroll and an old wooden cart",82:"an ancient wooden cart wheel with thirty spokes",83:"a potter shaping a clay bowl on a wheel",84:"the hollow inside of a clay bowl",
85:"an empty room with a window and a door",86:"a white moon jar in an empty room",87:"a moon jar and an ancient scroll side by side",88:"a European study and an Asian pavilion side by side",89:"rain filling an empty bowl",
90:"a busy calendar and a phone full of notifications",91:"a cup overflowing with tea",92:"a person sitting cross-legged with eyes closed",93:"a clear stream flowing through a forest",94:"autumn leaves floating on a stream",
95:"a leaf carried away by the water",96:"water flowing around a stone",97:"a quiet path in the night forest",98:"eyes opening at dawn",99:"morning light through a paper window",100:"two people face to face, one taking a breath",
101:"a lone man walking among watching eyes",102:"an old sage silent by a lake",103:"a full moon over a river",104:"a moonlit hanok village sleeping"}
T={1:["","낙숫물이 댓돌을 뚫는다"],9:["기원전 6세기","노자"],13:["두 번째 비밀","무위"],19:["","사마천 『사기』"],29:["","도덕경 · 81장"],
35:["도덕경 1장","도가도 비상도"],41:["도덕경 8장","상선약수"],67:["","무위 — 억지로 하지 않기"],73:["도덕경 64장","천 리 길도 한 걸음부터"],82:["도덕경 11장","빈 그릇"]}
EF={1:C,2:C,3:C,4:C,5:C,7:C,49:C,89:C,41:S,103:S,104:S,92:X,98:X,94:E}
P={k:A(v,EF.get(k,E),T.get(k)) for k,v in L.items()}
