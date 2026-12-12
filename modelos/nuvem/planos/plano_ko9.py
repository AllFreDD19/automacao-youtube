# Nietzsche 1부 (carmim / tinta_carmim). Nietzsche (pessoa real) nunca em animação: só objetos, lugares, animais e figuras anônimas.
E='poeira'; S='estrelas'; C='chuva'; N='neve'; X='nenhum'
A=lambda p,e=E,t=None: ('a',p,e,t) if t else ('a',p,e)
L={3:"a mountain summit above the clouds at dawn, an empty trail",4:"hiking boots stepping on a rocky mountain trail",
5:"a small alpine village by a lake under snowy peaks in the 1880s",7:"a dim rented room with medicine bottles and thick glasses on a desk",
8:"a manuscript glowing on a desk, light spreading across a map of Europe",10:"red ink calligraphy on paper by candlelight",
11:"a pen and an old notebook on a wooden table by an alpine window",12:"three lanterns on a dark mountain path",
13:"a camel, a lion and a child silhouetted on a desert ridge",14:"a flower growing through a cracked stone",15:"a hiker reaching a summit at sunrise",
16:"a lantern glowing in a mountain hut window",17:"a red sunrise over layered mountains",18:"a small German village church in the 1840s",
19:"an empty chair beside a window in a pastor's house",20:"old Greek books and a school desk by a lamp",21:"an old Swiss university building by the Rhine river",
22:"a staircase rising quickly into light",24:"a dark room with closed curtains and a bowl of water",25:"blurred eyeglasses on an open book",
26:"an empty lecture podium in an old university hall",27:"a lone suitcase on a railway platform in the 1880s",
28:"an alpine lake village in summer and a Mediterranean harbor in winter",29:"a small rented room with a desk under a sloped roof",
30:"a thin book on a dusty shelf",31:"an empty chair in a cold room",32:"a candle burning in a storm",
33:"a camel, a lion and a child walking in a row across dunes",34:"an old book with a sun rising from its pages",
35:"a shape changing three times in the desert sand",36:"a camel turning into a lion, and the lion into a child",
37:"a camel kneeling under a huge heavy load in the desert",38:"a camel walking across endless dunes carrying a tower of boxes",
40:"a camel in the desert at noon with a lion's shadow behind it",41:"a lion roaring on a desert rock",
42:"a lion facing a huge golden dragon covered with scales",43:"a lion standing victorious under the sun",44:"a lion lying among broken stones",
45:"broken stone tablets in the sand",46:"a child playing in the desert where a lion once stood",47:"a child laughing and spinning a wheel",
48:"a wheel rolling by itself across a sunny field",49:"a child building a sandcastle at sunset",50:"a child dancing on a mountain meadow",
51:"a lantern glowing on a doorstep",52:"a tired camel resting under a tree",53:"a mountain storm with lightning over the peaks",
54:"a pine tree bent but unbroken on a windy cliff",56:"an empty writing desk with a cane leaning on it",
57:"medicine bottles, dark glasses and a pile of unsold books",58:"a wounded tree with new branches growing",
59:"a path splitting in two in a dark forest",60:"one person sitting in the rain, another climbing toward the light",61:"an old scroll in lamplight",
62:"a lantern carried through a long dark tunnel",63:"a barbed wire fence at dawn with a flower growing beside it",64:"storm clouds over a lonely road",
65:"a seed sprouting in cracked earth",66:"a lone figure climbing a mountain ridge at sunset",68:"a mirror reflecting a mountain instead of a face",
69:"many masks hanging on a wall",70:"a sleeping figure curled inside a glowing seed",71:"steps carved into a mountain leading upward",
73:"a starry sky swirling over wild mountains, one star dancing",74:"swirling clouds forming a star",75:"a blank page with ink drops",
77:"a hiker carrying a heavy backpack at dusk",78:"heavy stones piled on a person's back",79:"a lion setting down a heavy load",
80:"a child planting a small tree at dawn",81:"an empty chair facing a window at dawn",82:"books in many languages on a long shelf",
83:"a great wheel of time turning in the night sky",84:"a moonlit mountain village sleeping"}
T={1:["","산에 오르는 사람"],5:["1880년대","스위스 실스마리아"],10:["프리드리히 니체","너는 너 자신이 되어라"],11:["1844 – 1900","프리드리히 니체"],
18:["1844년","독일 뢰켄"],21:["스물네 살","바젤 대학 교수"],30:["1883 – 1885","『차라투스트라는 이렇게 말했다』"],33:["첫 번째 비밀","세 번의 변신"],
47:["『차라투스트라』","아이는 새로운 시작이다"],53:["두 번째 비밀","나를 죽이지 못하는 것"],54:["『우상의 황혼』","나를 죽이지 못하는 것은 나를 강하게 만든다"],
62:["『우상의 황혼』","왜 살아야 하는지 아는 사람은"],63:["빅터 프랭클","『죽음의 수용소에서』"],66:["세 번째 비밀","너 자신이 되어라"],
73:["『차라투스트라』 서문","춤추는 별을 낳으려면 혼돈이 필요하다"],83:["다음 편","영원회귀"]}
EF={12:S,16:S,32:C,51:S,53:C,62:S,64:C,73:S,83:S,84:S,3:N,17:X}
M={1:6}
V={2:[5,1],6:[98,2],9:[41,2],23:[102,1],39:[105,1],55:[104,1],67:[67,2],72:[5,8],76:[41,10]}
P={k:A(L.get(k,"an old scroll in lamplight"),EF.get(k,E),T.get(k)) for k in range(1,85)}
