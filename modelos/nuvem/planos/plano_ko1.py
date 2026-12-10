E='poeira'; S='estrelas'; B='brasas'; C='chuva'; N='neve'; X='nenhum'
A=lambda p,e=E,t=None: ('a',p,e,t) if t else ('a',p,e)
L={1:"a potter's workshop at dawn with clay jars drying",2:"a plain white jar with no decoration",3:"two halves of a large white jar being joined by hands",4:"a slightly uneven round white jar",
5:"a round white jar glowing like the full moon",6:"an empty white jar in an empty room with moonlight",7:"a full moon over misty mountains",8:"a woman sitting alone by a window at night",
9:"an empty room after unpacking new things, a person looking at the night",10:"an old European scholar's study in the 1800s with candlelight",11:"a lonely writing desk with an inkwell and old books",
12:"a pendulum swinging between darkness and grey light",13:"three paths in a misty valley",14:"a pendulum clock in shadow",15:"a narrow path leading out of a dark forest toward light",
16:"a white jar and a pendulum side by side under the moon",17:"a lantern glowing at night by a river",18:"three lanterns in a row",19:"an old Baltic port city with merchant ships in the 18th century",
20:"a merchant's ledger and coins on a desk",21:"a boy reading books by a window, ignoring a ledger",22:"a funeral in the rain with black umbrellas",23:"an old warehouse with a high window at night",
24:"a woman writing a novel by candlelight",25:"an elegant salon with guests and candles in the 1800s",26:"a mother and son standing far apart in a cold hallway",27:"a closed door in a long corridor",
28:"a lone man walking in the snow",29:"a man writing a thick book alone at night",30:"a thick old book with a heavy cover",31:"a young author holding his book with hope",32:"a bookshop with dusty unsold books",
33:"stacks of books being carried away as waste paper",34:"a university lecture hall in the 1800s",35:"one full lecture hall and one empty lecture hall",36:"an old German city by a river",
37:"a man walking with a small poodle in a park",38:"a man playing a flute alone by a window at dawn",39:"a question mark drawn in ink",40:"a small book of essays on a desk",41:"people reading in a library",
42:"an old man walking in a park in autumn",43:"a door opening onto a misty garden",44:"a winding mountain path",45:"an invisible force flowing through trees and rivers",46:"a glowing current inside all living things",
47:"a clenched fist dissolving into mist",48:"a blind wind pushing grass and animals forward",49:"a tree growing toward the sun, an animal hunting, a couple holding hands",50:"many living things moving in one direction",
51:"an empty bowl in the dark",52:"an empty hand reaching out",53:"a figure holding his chest in pain",54:"a hand finally grabbing a glowing object",55:"a door with light leaking under it",
56:"a firework fading quickly in the night sky",57:"a calm still lake after a storm",58:"a person drinking water from a stream after a long walk",59:"a new car, an office promotion and a couple, all fading into fog",
60:"an empty chair where a guest sits down",61:"a person yawning on a sofa in a silent room",62:"a large pendulum between a dark side and a grey side",63:"a pendulum seen from below",
64:"a person running after something, then sitting bored",65:"a pendulum swinging again to the other side",66:"a child joyfully holding a new toy",67:"a forgotten toy in the corner of a room",
68:"a child looking at another toy in a shop window",69:"an adult looking at a shop window at night",70:"a house, a car and a name plate turning into toys",71:"an office worker alone at night in an empty office",
72:"a gentle hand on a shoulder",73:"a person standing between two walls",74:"a heart drawn in ink",75:"ripples spreading on water",76:"a figure chained to a giant pendulum",
77:"a woman looking out at the rain",78:"a dark cloud over a lonely man",79:"a small door of light in a wall",80:"a glowing door",81:"a person standing before a painting in a quiet gallery",
82:"a person listening to music with eyes closed",83:"a pendulum frozen in the air",84:"sound waves becoming mountains and rivers",85:"musical instruments in moonlight",86:"a musician playing a gayageum under the moon",
87:"two hands holding each other",88:"a wall between two people crumbling",89:"roots of a great tree",90:"a hand loosening a rope",91:"a person sitting quietly, letting go of strings",
92:"an Indian temple and a Buddha statue in the mist",93:"a man reading an ancient scroll by lamplight",94:"an old book resting on a pillow",95:"a person content alone under a tree",
96:"a white moon jar in an empty room",97:"hands filling a box with things endlessly",98:"shopping bags, trophies and applause",99:"an empty white jar",100:"moonlight pouring into an empty jar",
101:"a person contemplating a painting",102:"open hands releasing a bird",103:"empty space in a painting with a single bird",104:"a woman smiling softly by a window",105:"a person sitting cross-legged with eyes closed in a dim room",
106:"a person looking inward, a soft light in the chest",107:"three threads pulling a heart",108:"a hand opening",109:"a still lake under the moon",110:"a moon jar glowing in the dark",
111:"eyes opening at dawn",112:"a bedside lamp at night",113:"a diary on a bed",114:"a clock showing ten minutes",115:"steam rising from a tea cup",
116:"a mask hanging on a wall",117:"people's eyes watching a lone man",118:"a person peeling off a mask",119:"a full moon over a sleeping village",120:"a moon over the sea"}
T={1:["조선","달항아리"],12:["쇼펜하우어","고통과 권태의 시계추"],19:["1788년","그단스크"],30:["1818년","의지와 표상으로서의 세계"],35:["1820년","베를린 대학"],36:["","프랑크푸르트"],
40:["1851년","삶의 지혜에 관한 아포리즘"],46:["쇼펜하우어의 핵심 개념","의지"],61:["","권태"],81:["첫 번째 길","예술"],87:["두 번째 길","연민"],90:["세 번째 길","덜 원하기"],
93:["","우파니샤드"],103:["","여백"]}
EF={7:S,17:S,18:S,105:X,109:S,110:S,119:S,120:S,22:C,77:C,28:N,42:E}
P={k:A(v,EF.get(k,E),T.get(k)) for k,v in L.items()}
