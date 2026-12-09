E='poeira'; S='estrelas'; B='brasas'; C='chuva'; N='neve'; X='nenhum'
A=lambda p,e=E,t=None: ('a',p,e,t) if t else ('a',p,e)
L={1:"prisoners chained by the legs and neck deep in a dark cave",2:"a fire burning behind a low wall in a cave, people carrying statues",3:"shadows of animals and statues projected on a cave wall",4:"ancient scrolls of Plato's Republic",
5:"an old book open at a famous page",6:"a mirror in a dark cave",7:"a man walking down steep stairs into darkness",8:"lanterns",9:"ancient Athens with the Acropolis at dawn",
10:"an agora with young men gathered around a barefoot old man, seen from far away",11:"a general, a judge and a poet each holding a question mark",12:"a courtroom of ancient Athens with jurors and voting pebbles",13:"the temple of Delphi on a mountain",
14:"a cup of hemlock on a stone table",15:"a city wall casting a long shadow",16:"ancient ships sailing to Sicily and Egypt",17:"a slave market in an ancient port",18:"a tyrant's palace in Syracuse",
19:"an ancient letter on papyrus",20:"a crown and a scroll on the same table",21:"an olive grove with students around a stone bench, the Academy",22:"scrolls of dialogues in an ancient library",23:"an ideal city drawn on papyrus",
24:"the sun illuminating the world, an eye seeing",25:"a line divided into four parts glowing",26:"a path climbing out of a cave toward light",27:"a prisoner freed from chains turning around toward the fire",28:"a man shielding his eyes from a fire",
29:"a man dragged up a steep rocky path toward a cave exit",30:"a man blinded by sunlight at a cave entrance",31:"reflections of trees in a pool, then the moon and stars",32:"stairs of light rising to the sun",33:"a sun ruling over seasons and fields",
34:"a cave seen as a map of the world of the senses",35:"a soul climbing a mountain toward a radiant sun",36:"a glowing door",37:"a mirror showing chained people",38:"a man dreaming of a deceptive demon",39:"people in a modern room watching shadows",
40:"rows of faces lit by glowing screens in a dark room",41:"a person seeing a monstrous shadow on a wall made by a small object",42:"a person looking at their own shadow on a wall",43:"a chained man resisting being freed",44:"a man running back toward the shadows",
45:"a heavy truth like a bright light hurting the eyes",46:"a dawn breaking through dark clouds",47:"geometry diagrams carved in marble with compass and ruler",48:"a man turning his head away from shadows toward stars",49:"an ancient gate with an inscription",
50:"a teacher turning a student's whole body toward a window of light",51:"an empty vase and a turning head toward the sun",52:"a man at the top of a hill looking down at a cave",53:"a man feeling pity looking at a cave",54:"a farm servant working in sunny fields",
55:"a man stumbling in darkness back inside a cave",56:"prisoners laughing at a man in a cave",57:"prisoners turning angrily toward a man who wants to free them",58:"two people with eyes troubled, one coming from light, one from darkness",59:"a wise man offering a hand to someone lost",
60:"a man walking back down into a valley",61:"a lantern carried into a dark cave",62:"a calm lake at dawn",63:"a question floating over a sleeping town",64:"a head turning toward a light",65:"a person standing up and turning toward a bright light",
66:"a person standing in front of the sun with open arms",67:"a balance with two opinions",68:"a person writing in a notebook",69:"a tree and the sky seen through a window",70:"broken chains on the ground",
71:"an ancient wedding feast with lamps at night",72:"an ancient library with countless scrolls",73:"a path from a cave to the sun",74:"a cave with modern glowing walls",75:"lanterns over a valley"}
T={1:["La République, livre VII","LA CAVERNE"],9:["vers 427 av. J.-C.","ATHÈNES"],14:["399 av. J.-C.","LA CIGUË"],21:["vers 387 av. J.-C.","L'ACADÉMIE"],25:["","LA LIGNE DIVISÉE"],
37:["Socrate","« ILS NOUS RESSEMBLENT »"],57:["","LA REDESCENTE"],71:["vers 347 av. J.-C.","PLATON"]}
EF={2:B,8:S,75:S,31:S,14:X,55:X}
P={k:A(v,EF.get(k,E),T.get(k)) for k,v in L.items()}
