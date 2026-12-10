E='poeira'; S='estrelas'; B='brasas'; C='chuva'; N='neve'; X='nenhum'
A=lambda p,e=E,t=None: ('a',p,e,t) if t else ('a',p,e)
L={1:"an old Korean village of thatched and tiled houses by a river bend",2:"a carved wooden Korean mask with a smiling face hanging on a wall",3:"a wooden mask with a separate moving jaw tied with string",4:"a wooden mask jaw hanging on a string",
5:"a masked dancer lifting his head, the mask laughing",6:"a masked dancer lowering his head, the mask looking angry",7:"one wooden mask seen from two angles",8:"many faces looking at one person",9:"a calm person standing still among moving crowds",
10:"a young woman looking anxiously at her phone at night",11:"a woman lying awake in bed thinking",12:"a pendulum clock in a dim room",13:"an old doctor's prescription paper and a pen",14:"a person surrounded by many watching eyes in the dark",
15:"three lanterns on a dark path",16:"three treasure chests",17:"hedgehogs huddled together in the snow",18:"a lone person walking freely on a hill at night",19:"a lit window in a quiet house at night",20:"three old books on a shelf",
21:"an old German philosopher writing at a desk in the 1850s",22:"an old book of essays opened by candlelight",23:"people in a 19th century bookshop reading a new book",24:"three stone steps leading up",25:"a glowing heart inside a silhouette",
26:"a strong tree with deep roots",27:"coins, a house and a cart of goods",28:"a person on a stage under a spotlight",29:"medals and a crown on a cushion",30:"a woman thinking by a window",31:"a large glowing jewel beside small coins",
32:"a lamp glowing inside a person's chest",33:"two people in the same rain, one smiling and one frowning",34:"one world seen through two different windows",35:"a staircase drawn upside down",36:"a person polishing a mirror while their room is dark",
37:"a head silhouette with a small figure inside it",38:"an old philosopher with stern eyes",39:"thought bubbles over strangers' heads",40:"a reflection in a distant window",41:"a puzzled person looking at a mirror",
42:"a person dressing in front of a mirror while shadows watch",43:"a closet full of clothes, a phone camera",44:"a person hesitating before speaking",45:"a worried young man at an office desk",46:"an old philosopher raising a finger",
47:"two people shaking hands",48:"a heavy stone on a person's back",49:"a crowd chasing a golden crown",50:"a person becoming a faded copy of others",51:"a wooden mask on a low table under moonlight",52:"a mask smiling and frowning in two lights",
53:"a person straining to smile at a crowd",54:"a stiff neck and tense shoulders silhouette",55:"Korean mask dancers performing in a village yard with villagers watching",56:"a masked dancer shouting joyfully",
57:"a person wearing a mask all day in a city",58:"a silent person behind a mask",59:"a person standing far from a group",60:"an old philosopher by the fireplace in winter",61:"hedgehogs huddling together in a snowy forest",
62:"hedgehogs pricking each other with spines",63:"hedgehogs moving apart in the cold",64:"hedgehogs resting at a small distance from each other",65:"two hedgehogs sitting close but not touching under the moon",66:"two people sitting at a comfortable distance on a bench",
67:"a warm lantern between two people",68:"two people bowing politely to each other",69:"a person pulled by many strings",70:"a person flinching at small arrows",71:"a phone screen with an unanswered message in the dark",
72:"a Korean hanok courtyard with a low stone wall",73:"wind and a neighbor's greeting over a low wall",74:"a low wall around a small garden",75:"a quiet garden protected by a low wall",76:"a lantern glowing on a doorstep",
77:"lanterns floating to many houses",78:"a single path in a quiet forest",79:"a person walking alone with calm",80:"a person sitting alone on a mountain peak at dawn",81:"a scholar alone in a study with a smile",
82:"a person reading under a lamp happily",83:"an empty vessel being filled with applause",84:"a person anxious in an empty room",85:"a book, a tea cup and a music record on a table",86:"a person enjoying the silence of the night",
87:"a young woman sitting alone uneasily",88:"a gentle hand on a shoulder",89:"three books, the third one glowing",90:"a person sitting cross-legged with eyes closed",91:"a face in memory, blurred",
92:"lips speaking, blurred",93:"a person stepping back to watch a scene",94:"a thought bubble floating away",95:"a person walking freely in the morning",96:"a person taking off a wooden mask",97:"night air and moonlight on a calm face",
98:"eyes opening at dawn",99:"morning light through a paper window",100:"a person breathing calmly at a desk",101:"an old philosopher alone under the stars",102:"a moonlit hanok village sleeping",103:"a full moon over mountains"}
T={1:["경북 안동","하회마을"],3:["","양반탈"],16:["쇼펜하우어","세 가지 재산"],22:["1851년","삶의 지혜에 관한 아포리즘"],25:["첫째","그 사람이 무엇인가"],27:["둘째","무엇을 가졌는가"],
28:["셋째","남에게 어떻게 보이는가"],37:["첫 번째 비밀","남의 머릿속"],55:["","탈춤"],61:["두 번째 비밀","고슴도치의 거리"],80:["세 번째 비밀","고독"]}
EF={17:N,61:N,62:N,63:N,64:N,65:S,18:S,19:S,102:S,103:S,90:X,98:X,60:B}
P={k:A(v,EF.get(k,E),T.get(k)) for k,v in L.items()}
