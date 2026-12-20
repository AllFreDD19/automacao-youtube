# Impérios — Sudán (epico, atual). Pessoa real nunca em animação: Burhan, Hemedti, Bashir só em foto real (FOTOS).
E='poeira'; S='estrelas'; X='nenhum'; B='brasas'
A=lambda p,e=E,t=None: ('a',p,e,t) if t else ('a',p,e)
DS="a vast Sahel desert landscape with acacia trees and a dusty horizon"
KH="a big African city at the meeting of two rivers, the Blue and White Nile, low buildings and minarets"
L={1:"a long line of displaced families walking across a desert with bundles, seen from behind",2:"a calendar page reading December 2026 beside a news agency report",3:"a desert town of mud-brick walls at dusk, smoke in the distance",
4:"a row of national flags on a long diplomatic table, empty chairs",5:"a calendar page for April 2023 with smoke rising behind it",6:"a huge camp of white refugee tents on sand stretching to the horizon",7:"a world map with Sudan glowing red",
8:"two crowds of different people standing peacefully side by side, silhouettes",9:"two military caps facing each other on a table, a cracked map of Sudan between them",10:"armed pickup trucks with mounted guns crossing a desert, silhouettes",
11:"a city skyline at dawn with columns of smoke",12:"an hourglass on a map of Sudan",13:"a golden laurel wreath on a stone pedestal",14:DS+", horsemen on the horizon",
15:"a government building in shadow and a rider on horseback",16:"rebels with rifles on camels in the desert, 2003, silhouettes",17:"horsemen with rifles galloping through dust at dusk, silhouettes, faceless",
18:"a burning village of round straw huts at night",19:"a field of small stone graves in the desert",20:"a courtroom with a judge's bench and scales of justice",21:"horsemen riding into a sandstorm",
22:"soldiers in new uniforms lined up beside pickup trucks, faceless",23:"a camel caravan crossing dunes at sunset",24:"gold nuggets and a gold mine in a desert mountain",25:"stacks of money, rifles and loyal soldiers in shadow",
26:"a palace guarded by armed trucks",27:"a statue toppling",28:"loaves of bread with a price tag soaring",29:"a huge crowd of protesters with flags in a city street at night, silhouettes",30:"protesters gathered in front of a military headquarters wall",
31:"a crowd celebrating with flags under fireworks",32:"two generals' shadows on a wall, one larger than the other",33:"a dove flying over a crowd",34:"an empty protest camp at dawn with burned tents",35:"candles and flowers on a street",
36:"a handshake over a table with a document",37:"a torn document",38:"tanks in front of a government building at night",39:"two chess kings side by side, one casting a long shadow",40:"two hands reaching for the same rifle",
41:"diplomats signing a framework agreement, silhouettes",42:"two armies merging lines on a map",43:"a calendar with two years circled and another with ten",44:"an empty command chair",45:"gold, rifles and a crown on a table",46:"a rival soldier standing inside a house doorway, shadow",
47:"military trucks moving through city streets at night",48:"diplomats on telephones in a dark office",49:KH+", explosions and smoke at dawn",50:KH+", burning, columns of black smoke",
51:"a golden laurel wreath on a stone pedestal",52:"a candle in a dark room",53:"armed pickup trucks in empty city streets",54:"a port on the Red Sea with cranes and ships",55:"a desert town under a red sky",
56:"burned mud-brick houses in a desert town, no people",57:"a long row of small graves",58:"an empty food bowl in a refugee camp",59:"a government building with flags and a document stamped",60:"a road turning at a crossroads in the desert",
61:"soldiers raising a flag over a ruined palace, silhouettes",62:"families carrying bundles walking home along a road",63:"a returning family standing before their damaged house",64:"a map of Sudan torn into two halves",
65:"a map of Sudan with the north and east shaded",66:"a map of Sudan with the west shaded",67:"a walled desert city under siege, seen from afar at dusk",68:"a sack of animal fodder in an empty market",
69:"a city gate open with smoke behind it",70:"an empty street after a battle, smoke, no people",71:"a satellite photograph of a town with dark spots",72:"a candle and a list of names",73:"a microphone in an empty press room",
74:"a barred window in a mud-brick building",75:"a damaged hospital building at dusk",76:"gold bars on a table beside rifles",77:"gold being weighed on a scale in the desert",78:"cargo planes on a desert runway at night",
79:"military supplies being unloaded from a ship",80:"a military drone flying over a desert city at night",81:"a market and a power station hit by distant explosions at night",82:DS+", armored trucks on the horizon",
83:"a city surrounded by distant fires at night",84:"soldiers walking away from a camp at night, silhouettes",85:"two flags torn in the wind",86:"diplomats around a round table with four flags",87:"a hand pushing away a document",
88:"a peace conference room with a lake and mountains outside the window",89:"a blank ceasefire agreement with no signatures",90:"a scale balancing gold and a dove",91:"two shadows of generals over a burning map",92:"a long line of people waiting for food aid at a truck",
93:"a desert at dusk with a lone tree",94:"a golden laurel wreath on a stone pedestal",95:"a sunset over the Nile river"}
T={2:["10 de diciembre de 2026","investigación de AP"],6:["según la ONU","más de 13 millones de desplazados"],16:["2003","guerra de Darfur"],22:["2013","Fuerzas de Apoyo Rápido"],
31:["11 de abril de 2019","cae Omar al Bashir"],38:["25 de octubre de 2021","golpe de Estado"],49:["15 de abril de 2023","empieza la guerra"],57:["ONU, 2023","10.000–15.000 muertos en El Geneina"],
69:["26 de octubre de 2025","cae El Fasher"],89:["hasta diciembre de 2026","sin alto el fuego"]}
EF={18:B,49:B,50:B,81:B,80:S,83:B,11:B,2:X,7:X,9:X,12:X,13:X,20:X,28:X,37:X,43:X,51:X,64:X,65:X,66:X,71:X,72:X,89:X,94:X}
P={k:A(L.get(k,DS),EF.get(k,E),T.get(k)) for k in range(1,96)}
M={}; M_DE='proprio'
FOTOS={23:25,45:25,1:19,3:20,6:16,14:13,16:14,29:15,30:18,36:18,47:6,50:22,61:21,62:17,65:3,66:12,82:7}  # fotos_reais usar (Commons/NASA); Burhan e Hemedti quando chegarem
VIDEOS={}
