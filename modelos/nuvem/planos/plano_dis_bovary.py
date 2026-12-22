# Le Disciple — Madame Bovary (melancolia). Personagens fictícios (silhuetas ok). Flaubert: só retrato real.
E='poeira'; S='estrelas'; X='nenhum'
A=lambda p,e=E,t=None: ('a',p,e,t) if t else ('a',p,e)
NO="a quiet Normandy village in the nineteenth century with an old church and apple trees at dusk"
LR="a golden laurel wreath on a stone pedestal"
L={1:"a Paris courtroom of 1857 with judges, silhouettes",2:"an old novel on a judge's table",3:"a gavel on a desk",4:"an old book of 1857 on a table",5:"a woman looking out of a window at the rain, silhouette",6:"a door opening onto light",7:LR,8:NO,
9:"a convent dormitory with girls reading by candlelight, silhouettes",10:"romantic novels with castles and moonlight on the covers",11:"a country doctor's house with a horse at the door",12:"a woman yawning at a dinner table with her husband, silhouettes",13:"a grand ball in a château with dancers, silhouettes",14:"a woman dancing a waltz under chandeliers, silhouette",15:"a faded dried flower in a book",
16:"a woman meeting a rider in the woods, silhouettes",17:"a carriage leaving at night without her",18:"a man turning away, silhouette",19:"a shop full of silk dresses and luxury goods",20:"a pile of unpaid bills",21:"bailiffs entering a house, silhouettes",22:"a dark pharmacy shelf with jars",23:LR,
24:"a woman looking out of a window at the rain, silhouette",25:"a woman holding a book of dreams, silhouette",26:"a real grey room and a golden imaginary ballroom side by side",27:"a scale tilting toward a dream",28:"an old philosophy book",29:"a woman looking at a distorted reflection in a mirror",30:"a phone screen showing a glittering ballroom",31:"a dreamer with feet on the ground, silhouette",32:"a simple breakfast table in morning light",33:"a person writing in a notebook by lamplight",34:"a smiling person under a tree, silhouette",35:NO}
T={1:["1857","le procès"],13:["la Vaubyessard",""],28:["le bovarysme",""]}
EF={2:X,3:X,4:X,6:X,7:X,10:X,15:X,19:X,20:X,22:X,23:X,27:X,28:X,30:X,5:'chuva',24:'chuva'}
P={k:A(L.get(k,NO),EF.get(k,E),T.get(k)) for k in range(1,36)}
M={10:3,12:5,25:6,22:9}; M_DE='proprio'
FOTOS={}
