# Epicteto (흔들리지 않는 마음 2): ouro_outono / tinta_ouro. Abertura: 국궁 (arqueiro coreano).
E='poeira'; S='estrelas'; X='nenhum'
A=lambda p,e=E,t=None: ('a',p,e,t) if t else ('a',p,e)
ARQ="a Joseon scholar in white hanbok and black gat"
L={1:ARQ+" drawing a traditional Korean bow at a distant target",2:"an old Confucian book open on a low wooden desk",
3:"an arrow missing the target, the archer looking down calmly",4:"a Korean bow and arrows resting on a wooden rack",
5:ARQ+" adjusting his stance and breathing calmly before a shot",6:"fingers releasing a bowstring, close view",
7:"an arrow flying through sudden wind over an autumn field",8:"wind bending tall grass as an arrow drifts away",
11:"a broken chain and a wooden walking stick on a stone floor",14:"two wooden boxes, one open with warm light, one closed in shadow",
15:"a bird flying out of an open cage at night",16:"three lanterns on a dark path",17:"a lantern glowing by a window",
18:"ruins of an ancient Greek city on a hillside in Asia Minor",19:"an ancient Roman market with silhouettes of people in chains",
21:"a young slave limping with a cane through a Roman villa",22:"a Roman master twisting a young slave's leg",
23:"a young slave speaking calmly to his master",24:"a cane lying on a stone floor of a Roman house",
25:"a calm young man sitting with an injured leg and a cane",26:"a calm face looking at a cruel master",
28:"a teacher seated calmly among students in a Roman courtyard",29:"an old Stoic teacher instructing a young man under columns",
31:"a small Greek harbor town by the sea at dusk",32:"a teacher speaking to students without books under an olive tree",
36:"an open old book glowing in lamplight",37:"two boxes side by side, one glowing",38:"a hand sorting objects into two wooden boxes",
39:"a glowing box holding a heart, a brush and a small lamp",40:"a dark box drifting away on the water",
41:"coins, a house and whispering people floating away in a dark box",43:"an old man with a cane looking at autumn leaves",
44:"a walking stick leaning on a stone wall",45:"a person reaching out to grab drifting clouds",47:"a person lying awake at night staring at the ceiling",
48:ARQ+" standing before a target at sunset",49:ARQ+" drawing the bow with full concentration",50:"wind blowing an arrow off course",
51:ARQ+" bowing calmly after the shot",52:"an ancient scroll in lamplight",54:"a farmer planting seeds and looking at the sky",
55:"a person working hard in a field, then looking up at the sky",57:"an empty open hand in warm light",58:"an old scroll in lamplight",
59:"hands returning a small lamp to another pair of hands",60:"an empty swing under a tree at dusk",61:"an empty chair by a window at dusk",
62:"a field behind a fence at dusk",64:"a person gently comforting another",65:"a person weeping quietly with a lantern beside",
66:"two hands holding a small treasure carefully",67:"a traveler resting at a traditional Korean inn at night with a lantern",
69:"a family sharing dinner warmly in lamplight",70:"a lantern glowing on a doorstep",71:"lanterns floating to many houses",
72:"a bird flying free over mountains",73:"a chained ankle on the ground and a free bird above",74:"a slave in chains looking up with calm eyes",
75:"a lantern glowing inside a prison cell",76:"a fighter jet trailing smoke over a jungle",77:"a pilot's helmet lying on a jungle floor",
78:"a parachute descending over a dark jungle",79:"a parachute descending at dusk, a book glowing in the sky",80:"an old book on a university library desk",
81:"a prison cell with a small barred window",82:"a bowl of rice beside a locked door",83:"prisoners tapping secret messages on a wall",
84:"a small light inside a dark cell",86:"a person closing their eyes in candlelight",87:"a heavy stone resting on a person's chest",
88:"two boxes on a desk at night",89:"a small step on a mountain path at dawn",91:"an arrow flying into the wind under the moon",
92:ARQ+" lowering his bow under the moon",94:"a moonlit hanok village sleeping"}
T={1:["","국궁 — 선비의 활쏘기"],3:["『중용』","실저정곡 반구저기신"],13:["서기 50년 무렵 ~ 135년 무렵","에픽테토스"],
18:["","히에라폴리스 (튀르키예)"],30:["서기 90년 무렵","도미티아누스의 철학자 추방"],31:["","니코폴리스 (그리스)"],
34:["제자 아리아노스의 기록","『담화록』 · 『엥케이리디온』"],36:["『엥케이리디온』 1장","우리에게 달린 것, 달리지 않은 것"],
37:["첫 번째 비밀","두 개의 상자"],52:["『엥케이리디온』 8장","일어나는 대로 일어나기를 바라라"],56:["","진인사대천명 (盡人事待天命)"],
57:["두 번째 비밀","잃었다 말고, 돌려주었다"],72:["세 번째 비밀","빼앗을 수 없는 자유"],73:["『담화록』 1권","내 의지는 제우스도 이기지 못한다"],
76:["1965년 9월","베트남 전쟁"],77:["","제임스 스톡데일"],93:["다음 편","세네카"]}
EF={15:S,16:S,17:S,47:S,70:S,71:S,75:S,81:X,84:S,86:S,91:S,92:S,94:S}
M={10:(68,'projetos/coreano-marco'),12:(1,'projetos/coreano-marco'),13:(46,'projetos/coreano-acervo-filosofos'),
   56:58,93:(58,'projetos/coreano-acervo-filosofos')}
V={9:[41,2],27:[104,1],33:[87,1],42:[102,1],46:[105,1],53:[86,2],63:[100,2],68:[63,2],85:[39,1],90:[64,2]}
P={k:A(L.get(k,"an old scroll in lamplight"),EF.get(k,E),T.get(k)) for k in range(1,95)}
