# 마흔의 철학 1 (ouro_outono / tinta_ouro). Abertura: 단풍. Pessoas reais só em obras reais.
E='poeira'; S='estrelas'; X='nenhum'
A=lambda p,e=E,t=None: ('a',p,e,t) if t else ('a',p,e)
L={3:"red and yellow maple leaves on a Korean mountain temple roof",4:"a ginkgo leaf turning from green to gold",5:"a green leaf with gold hidden in its veins",
7:"a middle-aged man standing alone under a tall tree at dusk",8:"leaves fading from green to gold on a tall tree",9:"a person standing at a crossroads in autumn",
11:"a lantern glowing by a window",12:"an ancient scroll, an old Italian book and a pocket watch on a desk",13:"three lanterns on an autumn path",
14:"a U-shaped valley at sunset",15:"an old scroll and the sun at noon",16:"a lantern on a doorstep",18:"a valley path dipping down and rising again",
19:"a chart drawn in ink on old paper",20:"a U-shaped curve of golden light over hills",21:"the letter U formed by a valley in sunlight",
23:"many different people walking on autumn paths",24:"an old man nodding under a ginkgo tree",25:"a young dreamer and a middle-aged person facing each other across a stream",
26:"a mirror reflecting a tired face in morning light",27:"an elderly couple and small children around a table, a person in the middle",
28:"an office desk piled with papers at night",29:"an hourglass beside falling leaves",31:"a dark forest path at dusk",32:"a lost path in a dark wood",
33:"an old book with a drawing of a forest",34:"a lantern lighting a dark forest",35:"a scholar's desk with a brush and a scroll",37:"an open scroll of the Analects",
39:"a reed bending in the wind",40:"a calm lake with a slight ripple",41:"a deeply rooted tree in strong wind",42:"ancient scholars walking on a road with scrolls",
43:"stone steps worn by years of footsteps",44:"a scroll tied with a red string",45:"a compass needle settling",46:"hands overflowing with too many things",
47:"an open hand releasing a leaf",48:"a lantern on a doorstep",49:"two friends sitting on a bench in autumn",50:"the sun at noon over autumn mountains",
51:"the arc of the sun over a valley from dawn to dusk",53:"the sun beginning to descend over golden fields",54:"a sundial at noon",55:"an old scroll in lamplight",
56:"morning light and afternoon light on the same tree",58:"a ladder of success with coins and a house",59:"a family house built with care",
60:"a tired runner on an endless road",61:"trophies gathering dust on a shelf",62:"a signpost turning in the wind",63:"a door opening inward to a quiet garden",
64:"a person meeting their own reflection in a pond",65:"deep roots under an autumn tree",67:"an old book with notes in the margins",
68:"a person opening the book of their life by lamplight",71:"a single ginkgo tree outside a window at dusk",73:"a letter written by lamplight",
74:"an old person writing a letter by a window",75:"an old person smiling under autumn trees",76:"golden leaves falling slowly",
78:"a maple tree letting go of its leaves at sunset",79:"a pine tree on a cliff in autumn",80:"a moonlit hanok village in autumn"}
T={1:["","단풍"],18:["첫 번째 비밀","행복의 U자 곡선"],30:["1300년","단테 알리기에리"],31:["단테, 『신곡』 지옥편 1곡","인생길의 한가운데서"],
35:["두 번째 비밀","불혹 (不惑)"],36:["『논어』 「위정」","사십이불혹"],50:["세 번째 비밀","인생의 오후"],51:["카를 융 (1875–1961)","인생의 단계"],
56:["카를 융","인생의 오후를 아침의 계획으로 살 수 없다"],66:["쇼펜하우어","사십 년의 본문, 삼십 년의 주석"],79:["다음 편","인간관계에 지쳤을 때"]}
EF={11:S,13:S,16:S,34:S,48:S,80:S,54:X}
M={36:(177,'projetos/coreano-acervo-filosofos'),66:(9,'projetos/coreano-acervo-filosofos')}
V={1:[43,1],2:[81,1],6:[82,2],10:[102,1],17:[46,1],22:[104,1],38:[105,1],52:[78,1],57:[63,2],69:[86,2],70:[41,8],72:[44,1],77:[81,8]}
P={k:A(L.get(k,"an old scroll in lamplight"),EF.get(k,E),T.get(k)) for k in range(1,81)}
