# Impérios — Vercingétorix (epico, antigo). Vercingétorix e César: pessoas reais, NUNCA em animação, só obra real (M).
# Animações: paisagens da Gália, fortificações, objetos, multidões anônimas de ÉPOCA (galos de cabelo longo e escudos redondos;
# legionários de escudo retangular e capacete com crista). Evitar navios (saem galeões) e pessoas em roupa genérica.
E='poeira'; S='estrelas'; X='nenhum'; B='brasas'; C='chuva'
A=lambda p,e=E,t=None: ('a',p,e,t) if t else ('a',p,e)
GAU="ancient Celtic warriors with long hair, moustaches, spears and round wooden shields"
LEG="ancient Roman legionaries with red rectangular shields, crested helmets and javelins"
HILL="a fortified Celtic hilltop town with wooden palisades above green valleys in ancient Gaul"
L={1:"a Celtic war horn and a Roman eagle standard facing each other",2:HILL+", summer dusk",3:"a long Roman wooden palisade with watchtowers encircling a hill, seen from above",4:"two concentric rings of Roman fortifications around a hill, aerial view",
5:LEG+" fighting on a rampart on two sides, silhouettes",6:"a Celtic gold torc necklace on a stone",7:"a broken Roman standard on a muddy field",8:"a horse with rich Celtic harness waiting at a town gate at dawn",9:"a door half open with light behind it",
10:"a golden laurel wreath on a stone pedestal",11:"a misty forest in ancient Gaul with a river",12:"a map of ancient Gaul divided among many tribes",13:"a druid's sacred oak grove with mistletoe in the moonlight",14:"a Celtic blacksmith's forge with iron tools and gold coins, no people",
15:"a Roman governor's chair and fasces in a tent",16:"a pile of gold coins and a Roman helmet",17:LEG+" marching through a Gallic valley",18:"a Roman wooden bridge across a wide river",19:"an old scroll in Latin and a stylus by an oil lamp",
20:"a quill writing on a scroll, the shadow of a victor",21:"an empty Celtic chieftain's seat by a fire",22:"the volcanic mountains of Auvergne under clouds",23:"a funeral pyre burning on a hill at night",24:"a young Celtic chieftain's helmet and spear in a hut, no person",
25:"snow falling on a Gallic village at night",26:"a burning Roman merchant warehouse in a Gallic town at night",27:"riders galloping across fields carrying torches at dusk, silhouettes",28:GAU+" gathering around a fire at night",29:GAU+" raising spears and shields",
30:"many tribal banners raised together on a hill",31:"a burning torch held over a map",32:LEG+" in tight formation in an open plain",33:"Celtic villages and granaries burning at night across the countryside",34:"a beautiful Celtic walled town by marshes",
35:"Roman siege towers and ramps against a town wall",36:"a burned town wall and smoke at dawn, no people",37:"a hilltop town in Auvergne above a plain, Romans attacking up the slope",38:"Roman centurion helmets lying on a slope after battle",
39:"a golden laurel wreath on a stone pedestal",40:"a Celtic war horn raised against the sky",41:"many tribal shields joining a line",42:"a storm cloud over a camp",43:"cavalry clashing in a plain, dust, silhouettes",44:HILL+", army camped on its slopes",
45:"a Roman officer's tent overlooking a hill at night",46:"Roman soldiers digging long trenches around a hill",47:"a deep ditch filled with water and a wooden palisade with towers",48:"sharpened stakes hidden in pits and iron spikes in the ground",
49:"a second outer Roman wall facing outward, watchtowers",50:"a city inside a double ring of walls, aerial view",51:"an empty granary with a few grains on the floor",52:"a closed town gate at dusk with a small bundle left on the ground, no people",53:"empty ground between two walls at dusk with smoke",
54:"a vast Celtic army on the horizon at dawn, banners",55:"thousands of campfires across the hills at night",56:"Gallic warriors attacking a Roman rampart from two sides, silhouettes",57:"a red cloak on a rampart in the wind",58:"a battlefield at dusk with broken shields and spears",
59:"a richly decorated Celtic horse and armor at a gate",60:"a sword and shield laid on the ground before a Roman tribunal",61:"iron chains on a stone floor",62:"a dark Roman prison cell",63:"a single candle extinguished in a dark cell",
64:"a field of graves under a grey sky",65:"an old scroll with numbers",66:"a Roman road and milestones crossing the Gallic countryside",67:"overgrown ruins of a hill fort covered by grass",68:"a bronze statue of a Celtic chieftain with a long moustache on a hilltop at sunset",
69:"a hill with a monument and a flag at sunset",70:"an Egyptian queen's crown and a Roman laurel on a table",71:"a golden laurel wreath on a stone pedestal",72:"sunset over the hills of Burgundy"}
T={2:["Alesia","52 a. C."],3:["César","más de 15 km de muralla"],12:["58 a. C.","la Galia"],19:["Julio César","Comentarios sobre la guerra de las Galias"],
26:["Cenabum (Orleans)","52 a. C."],34:["Avárico (Bourges)","40.000 → 800"],37:["Gergovia","César derrotado"],49:["segunda muralla","más de 20 km"],62:["46 a. C.","el triunfo de César"],68:["Napoleón III","excavaciones de Alesia"]}
EF={23:B,26:B,33:B,55:B,25:C,13:S,45:S,1:X,6:X,10:X,12:X,15:X,16:X,19:X,20:X,39:X,61:X,63:X,65:X,70:X,71:X}
P={k:A(L.get(k,HILL),EF.get(k,E),T.get(k)) for k in range(1,73)}
M={13:88,14:45,12:49,15:6,16:11,17:10,18:38,19:14,24:1,28:43,30:42,6:24,56:105,58:101,62:8,63:27,64:29,68:5}; M_DE='proprio'
