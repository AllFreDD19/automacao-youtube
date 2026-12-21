# Le Disciple — La Bruyère (reflexao). La Bruyère: NUNCA em animação; só retrato real. Giton/Phédon: personagens fictícios (silhuetas ok).
E='poeira'; S='estrelas'; X='nenhum'
A=lambda p,e=E,t=None: ('a',p,e,t) if t else ('a',p,e)
SAL="a seventeenth-century Paris salon with candles, mirrors and whispering guests, silhouettes"
LR="a golden laurel wreath on a stone pedestal"
L={1:"an old book of 1688 open on a desk with a quill",2:"an old book of 1688 open on a desk with a quill",3:SAL,4:"an old book with a mirror beside it",5:"a door opening onto light",6:LR,7:"the palace of Versailles at dusk with gardens",
8:"a quiet man writing at a window, silhouette",9:"a French château with water gardens and swans",10:"courtiers bowing in a gilded hall, silhouettes",11:"a quill writing notes in a small notebook",12:"an ancient Greek scroll beside a French printed book",13:"readers in a salon laughing and pointing at a book, silhouettes",14:"a stack of books growing taller",
15:"two portraits side by side, one proud man, one timid man, silhouettes",16:"a confident rich man walking proudly with a cane, silhouette",17:"guests listening admiringly to a loud man at a dinner, silhouettes",18:"a thin poor man walking quietly along a wall, silhouette",19:"a timid man with lowered eyes in a crowded room, silhouette",20:"gold coins on a table and an empty purse",21:"a scale with gold on one side and a person on the other",22:"a distracted man wandering lost in a big house, silhouette",23:"masks with Greek letters hanging on a wall",24:LR,
25:"an old book with a mirror beside it",26:"wigs and fans in a shop window",27:"masks of vanity, envy and flattery on a wall",28:"a dusty wig on a forgotten chair",29:"a loud man on a big screen and a quiet man in the audience, silhouettes",30:"a person speaking quietly while others listen, silhouettes",31:"a person looking into a mirror",32:"a mirror reflecting two faces, one proud, one shy",33:"an old book of maxims on a desk",34:"Paris rooftops at sunset"}
T={9:["1684","Chantilly"],12:["1688","Les Caractères"],15:["Giton et Phédon",""],22:["Ménalque","le distrait"]}
EF={1:X,2:X,4:X,5:X,6:X,11:X,12:X,14:X,20:X,21:X,23:X,24:X,25:X,26:X,27:X,28:X,33:X}
P={k:A(L.get(k,SAL),EF.get(k,E),T.get(k)) for k in range(1,35)}
M={7:73,3:92,13:86}; M_DE='proprio'
FOTOS={2:1,8:1,12:2}
