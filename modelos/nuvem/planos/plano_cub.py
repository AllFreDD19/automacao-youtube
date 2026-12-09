E='poeira'; S='estrelas'; B='brasas'; C='chuva'; N='neve'; X='nenhum'
A=lambda p,e=E,t=None: ('a',p,e,t) if t else ('a',p,e)
L={1:"a colonial city by the sea at night with almost no lights, old cars in the street",2:"a woman climbing a dark staircase carrying two buckets of water",3:"a stopped elevator door in a dark apartment building",
4:"piles of garbage in a dark colonial street, a garbage truck parked",5:"a dark city skyline under the moon",6:"a power control room with red warning lights",7:"an electricity meter needle falling to the bottom",
8:"a power grid map going dark piece by piece",9:"an island seen from space at night with no lights",10:"a single candle on a windowsill over a dark city",11:"three candles",12:"an oil barrel and a broken power plant",
13:"a negotiation table with two empty chairs",14:"a clock on a dark wall",15:"a door with light under it",16:"lanterns",17:"an old calendar showing 1959",18:"bearded guerrillas with rifles riding on trucks into a cheering city",
19:"an oil refinery and a power company building with new flags",20:"a chain across a harbor and ships turning away",21:"a cargo ship arriving at a tropical port with oil drums",22:"sugar cane fields and oil tankers",
23:"a large old thermoelectric power plant with tall chimneys by the sea",24:"a crumbling red star",25:"an empty fuel station",26:"crowded bicycles in a dark street, empty shelves",27:"old people remembering by candlelight",
28:"an oil tanker arriving at dawn",29:"two flags and a handshake over an oil barrel",30:"oil tankers crossing the Caribbean sea",31:"oil pumps stopping in a desert field",32:"rusted machinery in an old power plant",
33:"broken turbines with workers looking at them",34:"crowds marching in a colonial street with raised hands",35:"police vans and a courthouse",36:"people leaving with suitcases at an airport, families saying goodbye",
37:"a huge power plant with smoke and sparks, an explosion of light",38:"dominoes falling one after another",39:"helicopters over a coastal city at night",40:"flags at half mast and candles",41:"storm clouds over an island",
42:"a tap closing over an oil pipeline",43:"a tanker turning back at sea",44:"a signed document with a heavy seal",45:"boxes of food aid with milk, rice and medicine on a dock",46:"a ship loaded with humanitarian aid leaving port",
47:"an empty airport with grounded airplanes",48:"departure board with cancelled flights",49:"an airplane leaving a tropical airport",50:"a long queue of cars at a closed fuel station",51:"an oil refinery on fire at night",
52:"a small speedboat near mangrove keys at night with searchlights",53:"a small oil tanker approaching a harbor",54:"a single barrel on a dock",55:"high voltage power lines across fields",56:"a balance scale with lightning bolts on both sides",
57:"power plants switching off one after another like dominoes",58:"technicians working by flashlight in a control room",59:"a fragile power line about to break",60:"lanterns",61:"many hands raised",
62:"a dark island under storm clouds",63:"a city skyline going dark from west to east",64:"a building with burning windows and a crowd in the street at night",65:"police lights in a small town street",66:"an entire island map going black",
67:"two flags on a negotiation table",68:"a white house with columns at night",69:"a ship from the north across a cold sea",70:"an oil tanker arriving at a tropical harbor at dawn",71:"a fuel gauge falling",
72:"an empty oil tank",73:"empty diesel barrels in a warehouse",74:"an old archive with documents",75:"two small airplanes over the sea and a courtroom",76:"an empty beach with closed umbrellas",
77:"an empty hotel lobby with covered furniture",78:"a frozen bank account and a seal",79:"a door slowly opening",80:"emigrants returning with suitcases to open small shops",81:"a prison gate opening",
82:"small private shops opening in a colonial street",83:"power lines in the dark",84:"three blackouts on a calendar",85:"a calendar with dark days",86:"a power meter in the red",
87:"a door of light opening",88:"broken boilers in an old power plant",89:"piles of money too small for a broken machine",90:"a hand closing around a pipeline",91:"an official report on a desk",
92:"an old machine with an empty fuel tank",93:"a question mark between two flags",94:"newspapers on a table",95:"a torn energy agreement",96:"a firm hand on a table",
97:"pressure gauges in the red",98:"doctors packing their bags in a hospital",99:"an embassy with its flag being lowered",100:"a small plane dropping leaflets over a city at night",
101:"a glowing door",102:"two people pulling a rope in opposite directions",103:"a heavy hand pressing on an island",104:"an old revolutionary monument at night",105:"a wall with a tired face of the city",
106:"an hourglass with a dark island inside",107:"a hospital corridor lit by a generator",108:"a humanitarian warning sign",109:"solar panels on colonial rooftops",110:"solar panels under the night sky",
111:"a calendar showing December 2026 by candlelight",112:"an old book of history",113:"a small island holding the hand of a giant that falls",114:"a single light bulb turning off",115:"lanterns",116:"sunset over the sea"}
T={1:["marzo de 2026","LA HABANA"],6:["4 de noviembre de 2026","2.850 MW"],7:["disponibles","MENOS DE 1.000 MW"],18:["1 de enero de 1959","LA REVOLUCIÓN"],24:["1991","FIN DE LA URSS"],
29:["2000","PETRÓLEO VENEZOLANO"],34:["11 de julio de 2021","11J"],37:["octubre de 2024","APAGÓN TOTAL"],39:["3 de enero de 2026","VENEZUELA"],44:["29 de enero de 2026","ORDEN EJECUTIVA"],
64:["14 de marzo de 2026","MORÓN"],66:["16 de marzo de 2026","COLAPSO NACIONAL"],77:["2026","15 DE 34 HOTELES"],82:["junio de 2026","REFORMAS"],88:["marzo de 2026","9 DE 16 UNIDADES"],
89:["costo de la reparación","8.000-10.000 MILLONES"],91:["2 de diciembre de 2026","CONGRESO DE EE. UU."],100:["4 de diciembre de 2026","PANFLETOS"],111:["hasta diciembre de 2026","SIN ACUERDO"]}
EF={10:X,11:X,16:S,60:S,115:S,51:B,64:B,37:B,41:C,62:C,6:X,7:X}
P={k:A(v,EF.get(k,E),T.get(k)) for k,v in L.items()}
