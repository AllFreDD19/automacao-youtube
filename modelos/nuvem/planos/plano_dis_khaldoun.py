# Le Disciple — Ibn Khaldoun (epico). Ibn Khaldoun/Tamerlan: NUNCA em animação; só obra real. Animações: Tunis medieval, deserto, dinastias, Damasco sitiada.
E='poeira'; S='estrelas'; X='nenhum'
A=lambda p,e=E,t=None: ('a',p,e,t) if t else ('a',p,e)
TU="a medieval North African city with white walls, a mosque and the sea at golden hour"
LR="a golden laurel wreath on a stone pedestal"
L={1:"four thrones in a row, the last one broken",2:"an old Arabic manuscript open by candlelight",3:"an old Arabic manuscript open by candlelight",4:"a library of ancient books",5:"an army camp outside a walled city at night",6:"an empire's palace crumbling into sand",7:"three oil lamps on a stone path",8:"a dark cloud over a medieval city",9:"desert riders united around a fire, silhouettes",10:"a family around a table, silhouettes",11:LR,12:TU,
13:TU,14:"an empty street in a medieval city during a plague, silhouettes",15:"a scribe at a royal court writing, silhouette",16:"a dark prison cell and a horseman fleeing at night",17:"an isolated fortress on a rocky hill in the Algerian highlands",18:"a scholar writing by lamplight in a fortress room, silhouette",19:"a pile of manuscripts growing",
20:"desert riders holding hands in a circle, silhouettes",21:"many hands joined together",22:"nomads in the desert sharing water, silhouettes",23:"riders helping each other cross dunes, silhouettes",24:"desert riders entering a rich city through the gates, silhouettes",25:"a luxurious palace with silk and gold, a lazy ruler, silhouette",26:"young princes feasting while the walls crack",27:"a new band of riders approaching a decadent city, silhouettes",28:"three generations of rulers fading into dust, silhouettes",29:LR,
30:"an army besieging a walled city of Damascus with domes",31:"ropes hanging from high city walls at night",32:"two men talking in a tent by lamplight, silhouettes",33:"an empire's palace crumbling into sand",34:"a hammock in a palace while the walls crack",35:"many hands joined together",36:"a lamp lit in a window",37:"a family working together in a field, silhouettes",38:"a garden left untended going wild",39:"a person writing in a notebook by lamplight",40:"two hands repairing a bridge",41:"a crown on a chessboard",42:TU}
T={13:["1332","Tunis"],14:["1348","la peste noire"],18:["la Muqaddima",""],20:["l'asabiyya",""],30:["1401","Damas"]}
EF={1:X,2:X,3:X,6:X,7:X,11:X,19:X,21:X,29:X,33:X,35:X,40:X,41:X,5:S,16:S,31:S,32:S}
P={k:A(L.get(k,TU),EF.get(k,E),T.get(k)) for k in range(1,43)}
M={5:9,30:24,32:23,18:13,2:2,15:4}; M_DE='proprio'
FOTOS={}
