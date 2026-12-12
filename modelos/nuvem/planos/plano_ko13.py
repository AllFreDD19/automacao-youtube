# 세네카 — 인생은 짧지 않다 (흔들리지 않는 마음 3): branco_luto / tinta_branco. Abertura: 앙부일구 (relógio de sol de Sejong).
E='poeira'; S='estrelas'; X='nenhum'
A=lambda p,e=E,t=None: ('a',p,e,t) if t else ('a',p,e)
SUN="a bronze hemispherical bowl-shaped sundial on a carved stone pedestal, Joseon Korea"
L={1:"a Joseon-era Seoul street in the morning with tiled roofs and people in white hanbok, a small stone pedestal by the road",
2:SUN+", open to the sky",3:"close view inside a bronze bowl sundial with fine engraved lines and a thin needle",
5:"people in white hanbok gathered around a sundial on a street, seen from behind",6:SUN+", the needle's shadow on the engraved lines",
7:"a Korean royal palace gate with tiled roofs at dawn",8:"an old stone bridge in Joseon Seoul with a sundial beside the road and passers-by",
9:"a commoner in white hanbok looking at a sundial, seen from behind",10:"a person sitting alone at night looking at a glowing clock, anxious",
11:"leaves blown quickly by the wind past a clock",12:"a quiet room with a low lamp and a teacup",13:"seasons changing quickly over a Korean mountain village, spring to winter in one ink painting",14:"a candle burning down very fast",
15:"ancient Roman columns under the moon, ink painting",16:"water slipping through open fingers",17:"three lanterns on a mountain path at night",
18:"a thief's shadow stealing an hourglass",19:"a lantern lit in the dark",21:"a calm moonlit lake with a single boat",
25:"an ancient Roman forum with a speaker and a crowd",28:"a Roman villa with gardens and gold coins on a table",29:"a listener's silhouette by a window, thinking",
30:"a busy ancient Roman street full of people hurrying",31:"crowds waiting at the door of a rich house in ancient Rome",32:"a scroll and a reed pen on a desk by lamplight",
37:"a first lantern lit on a path",38:"a quill pausing over a scroll",39:"a stone boundary marker on a field and an angry shadow",
40:"a purse of coins held tightly",41:"an hourglass handed away freely to many hands",42:"a locked treasure chest and an open hourglass spilling sand",
43:"a person lying on a bed scrolling a phone late at night, ink painting",44:"an abacus and an old calendar",45:"many hands pulling threads away from a spool",
46:"a few remaining grains of sand in an hourglass",48:"an old man's silhouette looking at the sea",49:"a small boat tossed by a storm going in circles",
50:"a door opening from inside",51:"a person holding the door open for a shadow",52:"a second lantern lit on a path",53:"a scroll unrolled with one line glowing",
54:"a calendar with pages pinned for later",55:"a person waiting by a road that never ends",56:"a busy desk piled with papers",57:"a quiet old scholar shaking his head gently",
58:"two signposts on a road marked fifty and sixty",59:"a path disappearing into fog",60:"a tiny last flame at the end of a long candle",
61:"fog over the future, a bright present moment in the foreground",62:"a scholar raising his hand to speak",63:"a sunrise over Korean mountains with mist in the valleys",64:"a letter folded and sealed",
65:"a day from sunrise to moonrise over Korean mountains in one painting",66:"a hand pressing a small seal stamp",67:"a brush writing on paper",
68:"a third lantern lit on a path",69:"three bowls in a row, one empty, one full, one covered",70:"a river flowing: a calm pool behind, rapids ahead",
71:"a listener's silhouette in a moonlit room",72:"a stone carved with words that the rain cannot erase",73:"a jar sealed and stored in a quiet storeroom",
74:"an old scholar opening a book in lamplight",75:"a library of old scrolls glowing",77:"countless old books stacked like mountains under the moon",
79:"a person lying in bed in a dark quiet room with the moon outside",80:"an empty chair in the moonlight",81:"a single lamp in a window",
82:"a small seed in a hand at dawn",83:"a small stone placed on a path",84:SUN+" at sunset, the needle's long shadow",
85:"the sun rising again over Korean mountains after a long night",86:"a long road under a full moon",87:"three lanterns resting together",88:"a full moon over a still lake"}
T={1:["1434년","세종 십육 년, 한양"],6:["","앙부일구 (仰釜日晷)"],16:["세네카","『인생의 짧음에 관하여』"],
22:["기원전 4년 무렵 ~ 서기 65년","세네카"],33:["","『인생의 짧음에 관하여』"],37:["첫 번째 비밀","시간 도둑"],
48:["세네카","오래 산 것이 아니라, 오래 존재했을 뿐"],52:["두 번째 비밀","미루기"],63:["세네카","지금 바로 살아라"],
68:["세 번째 비밀","지나간 시간"],86:["","인생은 짧지 않다"]}
EF={14:X,17:S,19:S,21:S,37:S,52:S,68:S,79:S,80:S,81:S,86:S,87:S,88:S,49:'chuva'}
M={22:(55,'projetos/coreano-acervo-filosofos'),23:(63,'projetos/coreano-acervo-filosofos'),24:(57,'projetos/coreano-acervo-filosofos'),
   26:(58,'projetos/coreano-acervo-filosofos'),27:(65,'projetos/coreano-acervo-filosofos'),33:(54,'projetos/coreano-acervo-filosofos'),
   34:(56,'projetos/coreano-acervo-filosofos'),35:(62,'projetos/coreano-acervo-filosofos'),36:(66,'projetos/coreano-acervo-filosofos'),
   47:(55,'projetos/coreano-acervo-filosofos'),76:(290,'projetos/coreano-acervo-filosofos')}
V={4:[75,2],20:[41,2],78:[20,1],89:[21,1]}
P={k:A(L.get(k,"an old scroll in lamplight"),EF.get(k,E),T.get(k)) for k in range(1,90)}
