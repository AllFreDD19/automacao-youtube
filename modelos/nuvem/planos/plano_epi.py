E='poeira'; S='estrelas'; B='brasas'; C='chuva'; N='neve'; X='nenhum'
A=lambda p,e=E,t=None: ('a',p,e,t) if t else ('a',p,e)
L={1:"a Roman villa dining hall with oil lamps and a servant carrying a tray, first century",2:"a cruel master and a calm servant in a Roman room, shadows on a wall",3:"a broken wooden crutch on a marble floor",
4:"an old scroll unrolling with Greek letters",5:"three oil lamps on a stone table",6:"a prison window with light at dawn",7:"white travertine terraces with warm pools in Phrygia at sunrise",
8:"a slave market in an ancient city",9:"a palace in Rome with columns and guards",10:"a philosopher teaching young men in a Roman courtyard",11:"an emperor's palace burning at night",
12:"golden coins falling into dust",13:"a painted portico with columns in Athens",14:"a merchant ship wrecked on rocks in a storm",15:"a bookshop in ancient Athens with scrolls",
16:"a stern teacher and silent students",17:"broken chains on a stone floor",18:"a small Greek town by the Ionian sea",19:"a simple room with a mat, a bed and one iron lamp",
20:"an old man speaking to students under a tree",21:"a young scribe writing on wax tablets",22:"a small handbook glowing on a table",23:"two piles: a heart and mind on one side, a house, coins and a crown on the other",
24:"a bird flying free from an open cage",25:"a man pulling at chains attached to clouds",26:"a calm man alone on a hill",27:"three stone steps leading up",28:"a man helping his old father and a friend",
29:"a guard at a gate questioning a traveler",30:"storm clouds over a wedding party",31:"a man looking at a storm through a window calmly",32:"a calm old man holding a cup of poison",
33:"a man rolling up his sleeves to work",34:"an archer releasing an arrow, wind in the grass",35:"a hand opening to release sand",36:"a traveler leaving an inn at dawn",
37:"a parent holding a child's hand at sunset",38:"a theater stage with masks",39:"an actor playing a beggar with dignity",40:"an iron lamp on an altar",41:"a thief running in a dark street at night",
42:"a clay lamp glowing",43:"a buyer counting silver coins for a clay lamp",44:"a small clay lamp alone on a table",45:"a stern teacher pointing at students",
46:"a child's hand stuck in a narrow jar full of figs",47:"a young man reading notes by lamplight",48:"an emperor writing in a tent at night",49:"a palace and a humble lamp",
50:"a small soul of light carrying a heavy body",51:"a jet plane over a jungle at sunset, a parachute",52:"a parachute descending over a jungle",53:"a prison cell with a small window",
54:"a man sitting upright in a cell",55:"prisoners tapping messages on a wall",56:"a man walking out of a gate into sunlight",57:"a calendar with Christmas and Easter crossed out",
58:"a lighthouse in a storm",59:"a parent kissing a sleeping child",60:"a candle and a hand protecting the flame",61:"two people embracing",62:"a calm man looking at the horizon",
63:"a person breathing calmly with closed eyes",64:"two open hands",65:"one hand holding a seed, the other open",66:"an open hand releasing a leaf",67:"a sheet of paper with two columns",
68:"a clay lamp on a desk",69:"a person thinking at a window",70:"sunrise over a sleeping town",71:"a hand writing a note",72:"a free man walking on a road at dawn",73:"two hands passing a lamp",74:"lanterns over the sea"}
T={1:["Rome, vers 70","ÉPICTÈTE"],18:["vers 93","NICOPOLIS"],22:["le Manuel","CE QUI DÉPEND DE NOUS"],31:["Manuel, 5","NOS JUGEMENTS"],
40:["Entretiens, I, 18","LA LAMPE"],48:["Pensées, I","MARC AURÈLE"],51:["9 septembre 1965","STOCKDALE"]}
EF={11:B,14:C,19:B,32:B,41:B,58:C,74:S,53:X}
P={k:A(v,EF.get(k,E),T.get(k)) for k,v in L.items()}
