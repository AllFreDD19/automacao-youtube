# Le Disciple — Sénèque et la colère (paleta investigacao? não: reflexao, padrão do canal). Pessoas reais só em obras reais.
E='poeira'; S='estrelas'; B='brasas'; C='chuva'; X='nenhum'
A=lambda p,e=E,t=None: ('a',p,e,t) if t else ('a',p,e)
L={5:"a person clenching fists in a dark room, red light",7:"a candle flame flickering wildly then calming",8:"a lamp turned off in a quiet Roman bedroom at night",
10:"a Roman school with young students and scrolls",11:"a young man coughing by a window, scrolls on the table",12:"a dark Roman palace corridor with guards",
15:"letters sealed with wax on a table",16:"a doctor's tools beside scrolls on a table",20:"a wave of heat rising in the body, drawn as red silhouette",
21:"three doors in a corridor, each darker than the last",22:"cold water splashed on a hand, a shiver",23:"a person standing at a crossroads in his mind",
24:"a narrow gap of light between two dark walls",25:"a hand refusing to pick up a burning coal",26:"a person telling himself a story in the dark",
27:"a book thrown on the floor, dice scattered",28:"a frustrated person shouting at a broken machine",29:"a family dinner table with tension",
30:"a closed door and someone crying behind it",31:"a soldier breaking ranks and running into danger",33:"an overturned wine cup at a banquet, a man in despair",
34:"an hourglass with sand slowly falling",35:"a judge's scale held steady",38:"a raised hand frozen in the air",39:"a phone with an unsent message at night",
40:"a person walking away from a whisper",42:"a calm man lowering his voice in a crowd",44:"a person seeing a wounded stranger with compassion",
45:"two backpacks: one heavy on one's own back, one light on another",46:"a candle burning down, a short life",47:"two people shouting, sparks between them",
48:"one person calmly stepping back and the fire goes out",49:"a lantern glowing on a doorstep",51:"a person writing in a journal by lamplight",
52:"an open notebook with a quill in candlelight",53:"two men debating, one leaving",54:"a friend turning away hurt",55:"a person sleeping peacefully",
56:"a teacher reading a student's notebook kindly",58:"a broken crystal cup on a marble floor",61:"a deep breath in front of a calm sea",
62:"a letter left on a table until morning",64:"a lantern glowing on a windowsill at night"}
T={1:["Rome, Ier siècle","Védius Pollion et Auguste"],4:["vers 4 av. J.-C. – 65","Sénèque"],13:["41","exil en Corse"],14:["","Néron"],
17:["","De la colère"],20:["premier secret","les trois mouvements"],34:["deuxième secret","le délai"],50:["troisième secret","l'examen du soir"],
57:["65","la mort de Sénèque"]}
EF={5:B,20:B,47:B,49:S,55:S,64:S,8:S}
M_DE='proprio'
M={1:90,2:111,3:119,4:7,6:89,9:11,13:124,14:23,17:14,18:79,19:78,32:50,36:67,37:59,41:73,43:141,50:10,57:9,59:40,60:114,63:16}
P={k:A(L.get(k,"an old Roman scroll in lamplight"),EF.get(k,E),T.get(k)) for k in range(1,65)}
