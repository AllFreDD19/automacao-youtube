# Impérios — El Salvador / Bukele (epico, atual). Pessoa real nunca em animação: Bukele só em foto real (FOTOS);
# animações: lugares, objetos e multidões anônimas. FOTOS preenchido depois de ver a folha.
E='poeira'; S='estrelas'; X='nenhum'; C='chuva'; B='brasas'
A=lambda p,e=E,t=None: ('a',p,e,t) if t else ('a',p,e)
SS="a Central American capital city of low colorful houses among green volcanoes"
L={1:"a calendar page reading December 2026 on a desk with a human rights report",2:"a report with a candle and a padlock on a table",3:"an old calendar with pages flying away from March 2022",
4:"a sealed diplomatic cable stamped confidential on a desk",5:"a huge cheering crowd seen from behind at a political rally with flags",6:SS+", smoke rising, at dusk",7:SS+", calm and peaceful at sunrise",
8:"three lanterns on a road at night",9:"two rival gang graffiti symbols facing each other on a wall, no faces",10:"a calendar weekend circled in red under a lamp",11:"scales of justice weighing a padlock and a dove",
12:"a door half open with light behind it",13:"a golden laurel wreath on a stone pedestal",14:"a small green Central American country seen from above with volcanoes",15:"soldiers and guerrillas fighting in tropical mountains in the 1980s, silhouettes",
16:"a field of crosses on a hill",17:"refugee families with bags walking toward a big city skyline",18:"poor apartment blocks and alleys in a 1980s American city at night",19:"a tattooed shadow on a wall, no face",
20:"teenagers standing on a street corner at night in Los Angeles, silhouettes",21:"spray-painted letters on a wall in an alley",22:"two groups of silhouettes facing each other across a street",
23:"a deportation airplane on a runway at night",24:"a destroyed village with no jobs, young men waiting",25:"graffiti spreading across the walls of a neighborhood",26:"a frightened shopkeeper handing money through a window, shadows",
27:"an empty bus at night with its lights on",28:"an invisible line drawn across a street between two neighborhoods",29:"a child's shoe left on a dusty street",30:"police tape across a dark street",
31:"a chart of red bars rising very high on a wall",32:"a world map with one small country glowing red",33:"politicians at a table signing papers, silhouettes",34:"a broken handshake",35:"a golden laurel wreath on a stone pedestal",
36:"a spotlight on an empty stage at a rally",38:"election ballots falling into a box",39:"a baseball cap turned backwards on a podium and a smartphone",40:"a graph line going down",41:"a government building in Washington and a document",
42:"a dark weekend sky over a city",43:"a door slammed shut",44:"a city at night with police sirens lighting the streets",45:"many candles lit on a sidewalk",46:"empty streets with police tape at dawn",47:"a threatening message written on a wall",
48:"soldiers boarding trucks at dawn",49:"a parliament chamber at night with lights on",50:"a padlock closing on a book of constitutional rights",51:"a calendar with thirty days crossed out repeated many times",
52:"soldiers surrounding a neighborhood at dawn, seen from far",53:"crowded prison corridors with bars",54:"a huge modern prison complex in the countryside seen from above",55:"long rows of prisoners in white sitting on a floor, seen from far behind, faceless",
56:"a graph showing murders falling sharply",57:"families walking in a park in the evening",58:"a shopkeeper opening his store at morning",59:"faded gang graffiti being painted over",60:"voters waiting in line at a polling station",
61:"a ballot box overflowing with votes",62:"a constitution book with pages being rewritten",63:"a map of Latin America with a spotlight on Central America",64:"politicians giving speeches on many podiums",65:"an airplane landing at night and soldiers boarding a plane",
66:"scales of justice in shadow",67:"thousands of empty prison beds in rows",68:"candles beside photos without faces",69:"a mother holding a photo frame, seen from behind",70:"a confidential document with percentages",
71:"a podium with a microphone and an empty spotlight",72:"a prison door slightly open",73:"a peaceful street and a prison wall side by side",74:"children playing football in a calm street at sunset",75:"a padlock on a clock",
76:"a person standing between a dove and a padlock",77:"a hand holding a key over a locked door",78:"a Caribbean city with smoke on the horizon",79:"a golden laurel wreath on a stone pedestal",80:"a sunset over volcanoes"}
T={1:["16 de diciembre de 2026","Amnistía Internacional"],3:["desde marzo de 2022","régimen de excepción"],15:["1980–1992","guerra civil"],21:["Los Ángeles","MS-13 y Barrio 18"],
31:["2015","más de 100 homicidios por 100.000"],45:["26 de marzo de 2022","62 asesinatos en un día"],54:["2023","CECOT: 40.000 plazas"],61:["febrero de 2024","~85 % de los votos"],
67:["más de 93.000","detenidos"],70:["cable de EE. UU.","~40 % sin pruebas de pandilla"]}
EF={6:B,44:S,45:S,30:S,1:X,2:X,4:X,10:X,31:X,40:X,50:X,51:X,56:X,62:X,70:X,75:X}
P={k:A(L.get(k,SS),EF.get(k,E),T.get(k)) for k in range(1,81)}
M={}; M_DE='proprio'
FOTOS={7:8,14:9,32:11,24:5,63:1,37:4}  # fotos_reais usar (Commons/NASA)
VIDEOS={18:[7,217],17:[10,114]}  # videos_arquivo usar (Los Angeles, 1988 e anos 60)
