# Le Disciple — Russell (reflexao). Russell: NUNCA em animação; só foto/obra real. Animações: Inglaterra 1930, livros, janelas, curiosidade.
E='poeira'; S='estrelas'; X='nenhum'
A=lambda p,e=E,t=None: ('a',p,e,t) if t else ('a',p,e)
WIN="a window opening onto a bright garden and the sky"
LR="a golden laurel wreath on a stone pedestal"
L={1:"a lonely teenage boy sitting on a staircase in a Victorian house, silhouette",2:"a blackboard full of mathematical equations glowing",3:"an old book of poems closed",4:"an old book open on a desk with a pipe",5:WIN,6:"three oil lamps on a stone path",7:LR,8:"an English country landscape in the 1930s with a village",
9:"a 1930 book on a wooden table",10:"a mountain path climbing to a summit flag",11:"a book open in two halves, one dark, one bright",12:"a man yawning at an empty table, silhouette",13:"a man rubbing his temples under a lamp, silhouette",14:"a man staring at his neighbour's car over a fence, silhouette",15:"a person surrounded by whispering silhouettes",16:"a man facing a giant shadow that shrinks",17:"a shadow vanishing in the light",
18:"a man walking briskly in the morning sun, silhouette",19:"a table set for a hearty meal in morning light",20:"two friends embracing, silhouettes",21:"a carpenter building a chair, silhouette",22:"a person accepting the rain with an umbrella, calm",23:"many open windows on a wall, each showing a different world",24:LR,
25:"a man stepping out of a dark room into a garden, silhouette",26:"a mirror turning away and a window opening",27:"a man looking at stars through a telescope, silhouette",28:"a person locked in a small room with closed shutters",29:WIN,30:"a starry sky over a garden and a curious child, silhouette",31:"an old book on a desk",32:WIN}
T={9:["1930","La Conquête du bonheur"],18:["l'enthousiasme",""],23:["« des intérêts","aussi larges que possible »"]}
EF={27:S,30:S,2:X,3:X,4:X,6:X,7:X,9:X,11:X,24:X,26:X,31:X,22:'chuva'}
P={k:A(L.get(k,WIN),EF.get(k,E),T.get(k)) for k in range(1,33)}
M={4:22,2:16}; M_DE='proprio'
FOTOS={}
