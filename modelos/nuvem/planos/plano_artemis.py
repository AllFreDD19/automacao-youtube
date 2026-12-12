# Impérios — La nueva carrera a la Luna (epico). Reais: NASA (domínio público) por fotos_reais usar e videos_arquivo usar (acervo próprio).
E='poeira'; S='estrelas'; B='brasas'; X='nenhum'
A=lambda p,e=S,t=None: ('a',p,e,t) if t else ('a',p,e)
L={4:"a small space capsule disappearing behind the dark side of the Moon",5:"a mission control room with silent screens and waiting engineers",
9:"two rockets on launch pads facing each other under the Moon",10:"two space flags, American and Chinese, planted on a glowing Moon",11:"a lonely Moon in the night sky over an empty launch pad",
12:"many rockets rising toward the Moon",13:"three lanterns over a map of the Moon",14:"footprints on the Moon slowly covered by time",15:"a capsule glowing red hot entering the atmosphere",
16:"the dark south pole of the Moon with deep shadowed craters",17:"a sealed envelope with a Moon stamp",18:"a lantern glowing over a star map",19:"a 1960s stadium full of people under a hot Texas sun",
22:"a small metal sphere satellite with antennas orbiting the Earth",23:"a scoreboard of a space race between two superpowers",24:"a podium with a microphone and a crowd",
25:"a chess board with a rocket and the Moon as pieces",26:"two superpowers' shadows reaching toward the Moon",27:"a road to the stars full of obstacles",
28:"a burned space capsule on a launch pad at night",29:"engineers redesigning a capsule on drawing boards",30:"a spacecraft orbiting the Moon at Christmas",
31:"three astronauts' helmets inside a small capsule",34:"the small blue Earth floating alone in the black sky",47:"jungle and helicopters in the 1960s",
48:"an old television set with fading lunar images in an empty living room",52:"a calendar with pages flying away over fifty years",53:"a space station orbiting the Earth",
54:"a barrier line drawn around the Earth's orbit",55:"a government document with a Moon seal",57:"a lantern glowing on a doorstep",58:"a capsule silhouetted against the Moon",
61:"engineers celebrating in a control room",64:"a capsule falling through a wall of fire",65:"a wall of plasma around a capsule",67:"engineers studying charred material samples",
69:"four empty seats inside a capsule",74:"a capsule orbiting the Earth in a high orbit",75:"a figure-eight path drawn between the Earth and the Moon",76:"a damaged spacecraft circling the Moon",
89:"the Earth and the Moon with a second rocket rising from Asia",90:"a red rocket on a launch pad by the sea at dawn",91:"a long road of lanterns toward the Moon",
93:"a robotic lander collecting lunar soil",94:"a Moon with a calendar showing 2030",95:"a giant new rocket on a seaside launch pad",96:"a rocket landing upright in the sea",
97:"a calendar pinned with mission patches",98:"a capsule docking with a lander in Earth orbit",99:"two spacecraft meeting above the Earth",100:"astronauts' boots stepping onto lunar soil",
101:"a tall silver lander on the Moon",102:"tanker rockets refueling a ship in orbit",103:"a lander with landing legs on the lunar surface",105:"a question mark made of stars above the Moon",
106:"a lantern over a map of the Moon",107:"a spotlight on the Moon's south pole",110:"a lunar crater with ice glittering in its shadow",111:"a glass of water floating with the Moon behind",
112:"water splitting into oxygen and fuel, a rocket refueling",113:"a lunar base with domes and a rocket heading to Mars",114:"a lander near the lunar south pole",115:"two lunar bases on opposite rims of a crater",
116:"an old 1969 flag and a new lunar base",117:"a lunar base being built",118:"a rulebook floating over the Moon",119:"many national flags around a Moon map",120:"a lunar station design on a table",
121:"a gavel on the Moon",122:"an old treaty document from 1967",123:"no flag can claim the Moon, an empty pole",124:"a mining drill on the Moon",125:"two flags facing each other over an icy crater",
126:"ancient empires' maps morphing into a Moon map",127:"a footprint on the Moon and an old flag",129:"a new frontier gate on the Moon",130:"the Earth rising over a lunar base"}
T={1:["6 de abril de 2026","detrás de la Luna"],7:["Artemis II","el récord de distancia"],20:["12 de septiembre de 1962","Universidad Rice, Houston"],
28:["enero de 1967","Apolo 1"],33:["diciembre de 1968","Salida de la Tierra"],35:["20 de julio de 1969","Apolo 11"],40:["abril de 1970","Apolo 13"],
43:["primer secreto","¿por qué dejaron de ir?"],50:["diciembre de 1972","Apolo 17, la última vez"],56:["2017","programa Artemisa"],
63:["segundo secreto","el escudo térmico"],71:["98 metros","el cohete SLS"],77:["la tripulación","Wiseman · Glover · Koch · Hansen"],
79:["1 de abril de 2026","despegue de Artemis II"],82:["406.771 km","récord de distancia"],86:["10 de abril de 2026","amerizaje en el Pacífico"],
95:["China","Larga Marcha 10 · Mengzhou · Lanyue"],99:["2027","Artemis III en órbita"],100:["2028","Artemis IV, el alunizaje"],
107:["último secreto","el polo sur de la Luna"],122:["1967","Tratado del Espacio Exterior"]}
EF={5:X,15:B,28:B,64:B,65:B,19:E,47:E}
P={k:A(L.get(k,"the Moon over a dark sea"),EF.get(k,S),T.get(k)) for k in range(1,131)}
FOTOS={1:66,2:31,3:33,7:35,8:6,20:55,21:55,32:39,33:30,38:37,39:40,40:43,41:46,42:45,49:38,50:36,51:41,59:2,60:18,62:58,66:59,68:61,70:21,
 73:3,77:10,78:8,81:31,82:64,83:65,86:16,87:7,88:11,92:66,104:56,108:48,109:64,128:17}
VIDEOS={6:[8,105],35:[9,140],36:[4,2900],37:[3,3343],45:[11,53],46:[10,84],72:[14,38],79:[5,105],80:[6,37],84:[13,750],85:[13,1200]}
