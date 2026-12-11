# Meditação 1 (내려놓기): maioria vídeos reais do acervo Coverr + pinturas; animações só para ideias.
# Reais aplicados depois com museus/videos_arquivo usar (ver M e V); cópias de outros vídeos em CP.
E='poeira'; S='estrelas'; C='chuva'; X='nenhum'
A=lambda p,e=S,t=None: ('a',p,e,t) if t else ('a',p,e)
L={1:"a large bronze Buddhist temple bell hanging in a wooden pavilion in the mountains at dusk",
2:"a huge bronze temple bell with carved patterns, close view",3:"a monk swinging a wooden log to strike a great temple bell",
7:"sound waves rippling softly over a sleeping valley under the moon",10:"a traveler putting down a heavy bundle on the ground at night",
11:"a person sitting cross-legged with eyes closed in a dim hanok room",12:"a smartphone lying face down beside a dim paper lamp",
13:"a lantern glowing at night by a river",18:"a person sitting with relaxed shoulders, exhaling softly",
25:"autumn leaves floating down a quiet stream at night",28:"a stack of old books on one side and an empty bowl on the other under moonlight",
29:"an empty clay bowl in moonlight",31:"many small clouds of thought above a resting person lying down",
34:"clouds drifting slowly past a full moon",35:"small clouds drifting over a quiet sleeping village",
36:"a dark rain cloud drifting slowly away from a hanok house",39:"a vast starry night sky above a small person lying on a hill",
40:"a bamboo fish trap left on a riverbank in moonlight",42:"a traveler leaving a bamboo fish trap behind and walking on lightly",
44:"a person lying on a sleeping mat in a dim hanok room",45:"a calm sleeping face in soft moonlight",46:"a peaceful face with eyes closed, soft glow on the forehead",
48:"a porter carrying a heavy wooden A-frame jige on his back at dusk",49:"the porter setting down the wooden A-frame and resting under a tree",
55:"a person sleeping under a thick quilt in a warm ondol room at night",57:"a closed paper door with warm light inside and rain outside",
58:"a door with light leaking under it",61:"a person sleeping peacefully as the rain stops outside",62:"a temple bell pavilion under the full moon",
66:"an old scroll and an oil lamp on a low table at night",67:"a broken chain lying beside an old book",72:"a moonbeam falling on a sleeping person's face",
75:"a lantern glowing on a doorstep",76:"lanterns floating to many houses"}
T={2:["","범종 (梵鐘)"],26:["노자, 『도덕경』 48장","위학일익 위도일손"],40:["장자, 「외물」","득어망전 — 통발은 잊어라"],
59:["『법구경』","미움은 미움을 버릴 때 그친다"],66:["에픽테토스, 『엥케이리디온』","생각이 우리를 괴롭힌다"]}
EF={57:C,61:C,25:E,10:E,48:E,49:E}
# reais: museus (acervo arte) e vídeos (acervo Coverr: [nº, segundo])
M={6:180,26:137,27:138,37:178,41:135,59:79,60:42,70:84,71:184,77:47}
V={4:[6,2],5:[4,1],8:[41,2],9:[39,1],14:[67,2],15:[2,2],16:[1,2],17:[53,1],19:[56,1],20:[86,2],21:[32,1],22:[105,2],
23:[101,1],24:[104,1],30:[102,1],32:[57,1],33:[56,8],38:[6,12],43:[98,2],47:[83,1],50:[51,1],51:[53,7],52:[64,2],
53:[24,1],54:[36,2],56:[100,2],63:[3,2],64:[84,2],65:[34,3],68:[41,15],69:[39,12],73:[86,8],74:[53,4]}
# cópias de animações já prontas de outros vídeos (mesma paleta noturna)
CP={13:('coreano-schopenhauer-1',17),58:('coreano-schopenhauer-1',55),57:('coreano-schopenhauer-3',38),
75:('coreano-schopenhauer-3',59),76:('coreano-schopenhauer-3',60)}
P={}
for k in range(1,78):
    P[k]=A(L.get(k,"a full moon over misty mountains"),EF.get(k,S),T.get(k))
