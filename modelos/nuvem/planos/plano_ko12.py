# 논어 1부 (ouro_outono / tinta_ouro). Cópias diretas do ko10 (mesma paleta tinta_ouro).
E='poeira'; S='estrelas'; X='nenhum'
A=lambda p,e=E,t=None: ('a',p,e,t) if t else ('a',p,e)
K10='coreano-maheun-1'
L={2:"children in hanbok sitting in a row reciting books before a teacher in a Joseon village school",6:"a young person and an old person sitting face to face",
7:"a calm dignified scholar bowing slightly",9:"an official's hat beside an empty chair",10:"people talking politely in a courtyard",12:"a scroll with three red seals",
15:"an autumn mountain landscape with a small village school",16:"an ancient Chinese city wall at dawn",17:"a small poor house with a mother and child",
18:"a young man counting grain sacks in a storehouse",20:"an ancient court with officials",22:"a closed palace gate",23:"travelers in a storm on a mountain road",
25:"a teacher surrounded by many students under a tree",29:"an old book passed through many hands over centuries",30:"different musical instruments playing together",
31:"five traditional instruments in harmony",32:"an ink brush writing four characters",34:"a meeting room where everyone nods the same way",
35:"people smiling outwardly with dark shadows behind them",36:"smiling masks with angry shadows",37:"identical paper dolls tearing apart",38:"a calm scholar among a crowd",
39:"two people disagreeing respectfully over tea",40:"two trees with different leaves sharing one root",41:"musicians playing traditional Korean instruments together",
42:"many different notes forming a melody",44:"two friends shaking hands after an argument",45:"a single character brushed in ink",46:"a disciple bowing to his teacher",
47:"a disciple waiting for an answer",48:"a teacher speaking gently",49:"a mirror reflecting another person's face",51:"two characters brushed in ink, one above the other",
52:"two hearts reflected in water",53:"a gentle hand on a shoulder",54:"a person helping another person stand up",55:"a person speaking softly to another in private",
57:"an old scroll in lamplight",58:"three travelers walking on a country road",59:"a person learning from a farmer and from a child",60:"a crowd of people each holding a small light",
61:"a cracked bowl repaired with gold",62:"a person picking up a dropped bowl",63:"a scholar correcting his own writing",64:"a footprint on a road turning back",
66:"a person looking in a mirror instead of pointing at others",68:"a hand pointing outward with three fingers pointing back",70:"a seedling growing slowly",
72:"two people with different opinions sitting quietly together",73:"a person keeping their own color among gray people",74:"words flying like arrows, then falling softly",
75:"a small step on a path at dawn",76:"a person walking on after a stumble at sunrise",77:"children reciting at a village school in the morning",78:"a brush and an ink stone"}
T={1:["","서당"],16:["기원전 551년","노나라"],21:["14년","천하를 떠돌다"],26:["","제자 삼천, 뛰어난 이 칠십여 명"],28:["","『논어』"],
30:["첫 번째 비밀","화이부동 (和而不同)"],31:["『논어』 「자로」","군자는 화합하되 같아지지 않는다"],45:["두 번째 비밀","서 (恕)"],
49:["『논어』 「위령공」","내가 원하지 않는 것을 남에게 하지 말라"],58:["『논어』 「술이」","세 사람이 가면 반드시 스승이 있다"],
61:["세 번째 비밀","잘못을 고치는 사람"],78:["다음 편","논어, 어른의 품격 2부"]}
EF={11:S,14:S,43:S,79:S,23:'chuva'}
M={1:3,3:2,4:200,8:(170,'projetos/coreano-acervo-filosofos'),26:(174,'projetos/coreano-acervo-filosofos'),28:(172,'projetos/coreano-acervo-filosofos')}
V_DE='projetos/coreano-acervo-videos'
V={5:[102,1],24:[104,1],33:[105,1],50:[63,2],67:[100,2],71:[41,2]}
CP={11:(K10,13),13:(K10,44),14:(K10,16),19:(K10,35),21:(K10,42),27:(K10,37),43:(K10,48),56:(K10,43),65:(K10,55),69:(K10,41),79:(K10,80)}
P={k:A(L.get(k,"an old scroll in lamplight"),EF.get(k,E),T.get(k)) for k in range(1,80)}
