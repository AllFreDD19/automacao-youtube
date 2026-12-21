# Le Disciple — Sartre (melancolia). Sartre/Beauvoir: NUNCA em animação; só foto real. Animações: Paris anos 40, café, coupe-papier, salão fechado.
E='poeira'; S='estrelas'; X='nenhum'
A=lambda p,e=E,t=None: ('a',p,e,t) if t else ('a',p,e)
PA="Paris rooftops and the Seine at dusk in the 1940s, no people"
LR="a golden laurel wreath on a stone pedestal"
L={1:"a man standing alone at a crossroads of many paths, silhouette",2:"a cracked old book page with a single sentence",3:"chains turning into birds, golden light",4:"three oil lamps on a stone path",5:"a pair of hands shaping clay into a figure",6:"a man wearing a mask in a mirror, silhouette",7:"three figures sitting in a closed drawing room, silhouettes",8:LR,9:PA,
10:"a crowded lecture hall in 1945 with people standing, silhouettes",11:"a lecturer at a podium before a crowd, silhouette",12:"an old brass paper knife on a desk",13:"a craftsman at a workbench making a paper knife, silhouette",14:"a newborn's silhouette in light",15:"a figure stepping out of darkness into the world",16:"a blank page and a pen",17:"a young man between an old woman at home and a road to war, silhouettes",18:"a teacher and a student talking by a window, silhouettes",19:"an empty signpost with blank arrows",
20:"a man in chains made of light, silhouette",21:"a figure thrown onto a vast empty plain",22:"a man at the edge of a cliff looking down, vertigo",23:"a Paris café terrace in the 1940s with a waiter, silhouettes",24:"a waiter carrying a tray with exaggerated precise gestures, silhouette",25:"an actor behind a theatre mask",26:"a man shrugging in front of closed doors, silhouette",27:"a fork in a road where one path turns to stone",28:LR,
29:"three figures in a closed drawing room, silhouettes",30:"a Second Empire drawing room with three sofas and no windows",31:"eyes watching from the dark",32:"an old writer at a desk with papers, silhouette",33:"people talking in a café, silhouettes",34:"a person surrounded by judging silhouettes",35:"a man holding a key to an open cage",36:"a man at a crossroads choosing a path",37:"a road stretching to the horizon at sunrise",38:"a foot taking a first step on a path of light",39:"a person writing in a notebook by lamplight",40:"a person looking in a mirror, reflection",41:"a man at the edge of a cliff looking at the horizon",42:PA}
T={1:["Jean-Paul Sartre","« condamné à être libre »"],10:["29 octobre 1945","Paris"],23:["L'Être et le Néant","1943"],30:["Huis clos","1944"]}
EF={21:S,1:X,2:X,4:X,8:X,12:X,16:X,19:X,28:X,30:X,31:X,39:X,40:X}
P={k:A(L.get(k,PA),EF.get(k,E),T.get(k)) for k in range(1,43)}
M={9:12,33:4,23:11,32:24}; M_DE='proprio'
FOTOS={2:1,11:2}
