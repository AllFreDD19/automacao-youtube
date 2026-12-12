# 잠들기 전 철학 명상 2 — 비교하지 않기: noite_azul / tinta_noite. Abertura: 월인천강 (a lua refletida em mil rios).
E='poeira'; S='estrelas'; X='nenhum'
A=lambda p,e=S,t=None: ('a',p,e,t) if t else ('a',p,e)
MOON="a full moon over a quiet Korean river valley at night"
L={1:MOON+", a lone figure in white hanbok on the riverbank seen from behind",2:"the full moon reflected at once in a river, in flooded rice paddies and in a small water bowl in a courtyard",
3:"an old Korean book of songs open on a low wooden table under moonlight, Joseon era",4:"a thousand small streams and rivers each holding a reflection of the same moon",
6:"one moon in the sky and its identical reflections in many waters",7:"a listener's silhouette sitting by a paper window at night",8:"a pair of hands gently setting down a small balance scale",
9:"two silhouettes standing side by side, one looking anxiously at the other",10:"a quiet Korean room at night with a folded blanket and a low lamp",
12:"a moonlit hanok courtyard with one window glowing",13:"a full moon above tiled hanok roofs",14:"mist rising slowly over a calm lake at night",15:"a long breath of mist drifting across the moon",
16:"a reed swaying slowly by moonlit water",17:"a weight lifting off a person's shoulders as light mist",18:"a sleeping village under the moon, ink painting",
19:"two candles burning side by side at different heights, both calm",20:"a glowing phone screen in a dark room showing travel photos, ink painting",21:"a small house and a big house side by side under the night sky",
23:"a person sitting alone on the edge of a bed at night, head lowered",24:"a listener's silhouette lying awake, eyes open, moonlight on the ceiling",25:"a shadow growing larger on a wall as the lamp dims",
27:"a person sitting still, watching a small flame without touching it",29:"an old Confucian scholar's study with books and an inkstone at night",
31:"old scrolls and a modern phone side by side on a low table, ink painting",32:"a first lantern lit on a mountain path at night",
34:"a bright stage with one spotlit figure, and in the dark audience a tired person watching",35:"an uneven old balance scale tipped to one side",
38:"a mirror reflecting a soft glowing light instead of a face",39:"a hand resting on the chest, a faint warm light at the heart",40:"a slow heartbeat drawn as ripples spreading on moonlit water",
41:"a small lantern passed from one hand to another",42:"lanterns floating away to many distant windows at night",43:"a listener's silhouette by the window looking at people walking far ahead on a road",
45:"a tiny Korean bush warbler sitting on a single branch in a vast moonlit forest",47:"a small bird asleep on one branch, content, moonlight through the leaves",
48:"a second lantern lit on a mountain path at night",49:"many people all running on one straight road in the same direction",
51:"an old Roman writing tablet and a stylus by an oil lamp",54:"a person lying down at rest, shoulders relaxed, moonlight over the blanket",
56:MOON+", calm and bright",58:"a third lantern lit on a mountain path at night",59:"a still pond reflecting the whole full moon",
60:"a small water bowl and a great river both holding the full moon",61:"a slow ripple crossing a moonlit pond",62:"footprints on a moonlit path leading home",
63:"the first light of dawn over Korean mountains with the moon still visible",64:"the full moon high in the sky and its reflection in every pond and paddy below",
65:"a hanok gate at night with a lantern left glowing",66:"three lanterns resting together under the moon",67:MOON+", a sleeping village below"}
T={3:["세종대왕","월인천강지곡 (月印千江之曲)"],29:["공자","『논어』 「헌문」"],32:["첫 번째","보여 주기로 한 한 장면"],
36:["노자","자지자명 (自知者明)"],45:["장자","뱁새는 나뭇가지 하나면 족하다"],48:["두 번째","다른 길 위에는 앞과 뒤가 없다"],
51:["마르쿠스 아우렐리우스","『명상록』"],58:["세 번째","당신 위에도 같은 달이"],64:["","비교하지 않기"]}
EF={10:X,14:E,15:E,20:X,21:X,23:X,25:X,31:X,34:X,35:X,49:E,51:X,54:X,63:E}
F='projetos/coreano-acervo-filosofos'; ARTE='projetos/coreano-acervo-arte'
M={1:(317,ARTE),2:(315,ARTE),28:(174,F),30:(177,F),37:(178,F),44:(188,F),52:(18,F),53:(22,F)}
V={5:[84,3],11:[40,4],22:[31,2],26:[67,5],33:[29,4],46:[32,4],50:[33,2],55:[24,1],57:[86,3]}
P={k:A(L.get(k,"moonlight on a quiet river at night"),EF.get(k,S),T.get(k)) for k in range(1,68)}
