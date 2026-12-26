# Le Disciple — Augustin (misterio). Augustin, Monique: NUNCA em animação; só obra real (M). Animações: Thagaste, figueira, livro, ampulheta, pêras.
E='poeira'; S='estrelas'; X='nenhum'
A=lambda p,e=E,t=None: ('a',p,e,t) if t else ('a',p,e)
HG="an hourglass on a stone table in the night with stars through a window"
LR="a golden laurel wreath on a stone pedestal"
L={1:HG,2:"sand slipping between fingers",3:"an old manuscript on a desk in a Roman North African house by lamplight",4:"three doors: one dark, one open, one glowing",5:"three oil lamps on a stone path",6:"pears hanging in an orchard at night",7:"a fig tree in a Roman garden with a house behind",8:"a heart-shaped light inside a dark sky",9:LR,10:"hills of Roman North Africa with olive trees and a small town at dawn",
11:"a small Roman town in the hills of North Africa",12:"a candle burning in a Roman house at night",13:"boys climbing a pear tree at night, silhouettes",14:"pears thrown to pigs in a farmyard",15:"a man looking at his reflection in a fountain",16:"boys running away laughing at night, silhouettes",17:"the Roman port of Carthage with ships and columns",18:"scrolls and books piled in a Roman library",19:"the city of Milan in Roman times",20:"a man with his head in his hands, silhouette",
21:"a fig tree in a Roman garden at dusk",22:"a child singing in a courtyard, silhouette",23:"an open book on a stone bench under a fig tree",24:"an ancient basilica in a North African town by the sea",25:"a winding path climbing a mountain",26:"a restless heart of light finding a calm sky",27:LR,28:HG,29:"a river flowing in the night",30:"a clock without hands",31:"a head silhouette full of stars",32:"a memory as old photographs floating in light",33:"an eye of light looking forward",34:"a person standing between two fading paths",35:"a lamp lit in a window at dawn",36:"clouds inside a head silhouette clearing",37:"hands opening a cage of light",38:"a person writing in a notebook by lamplight",39:"an old book on a desk",40:"hills of Roman North Africa at sunset"}
T={11:["354","Thagaste"],21:["386","Milan"],24:["Les Confessions",""],32:["la mémoire · l'attention","l'attente"]}
EF={1:S,28:S,29:S,31:S,2:X,4:X,5:X,8:X,9:X,23:X,27:X,30:X,32:X,33:X,39:X}
P={k:A(L.get(k,HG),EF.get(k,E),T.get(k)) for k in range(1,41)}
M={3:17,24:10,25:12,12:26,6:31,19:2,38:5}; M_DE='proprio'
FOTOS={}
