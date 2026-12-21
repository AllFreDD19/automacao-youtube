# Le Disciple — Les Misérables (melancolia). Personagens fictícios (silhuetas ok). Hugo: só retrato real.
E='poeira'; S='estrelas'; X='nenhum'
A=lambda p,e=E,t=None: ('a',p,e,t) if t else ('a',p,e)
CH="two silver candlesticks on a wooden table by candlelight"
LR="a golden laurel wreath on a stone pedestal"
L={1:"a man with a bundle walking out of a prison gate at dusk, silhouette",2:"an old bishop opening a door to a traveller at night, silhouettes",3:CH,4:"an old book of 1862 on a table",5:CH,6:"a door opening onto light",7:LR,8:"a French village road in 1815 at dusk",
9:"a man taking a loaf of bread through a broken window at night, silhouette",10:"convicts in chains rowing in a galley, silhouettes",11:"a yellow passport on a table",12:"doors closing in a village street at night, a man alone, silhouette",13:"an old bishop serving soup to a traveller, silhouettes",14:"a man running away at night with a sack, silhouette",15:CH,16:"an old bishop whispering to a man, silhouettes",17:"a candle being lit in darkness",
18:"a man sitting stunned on a rock at dawn, silhouette",19:"a little chimney sweep boy losing a coin on a road, silhouettes",20:"a man weeping on a road at night, silhouette",21:"a factory town in the 1820s with a mayor walking, silhouettes",22:"a man carrying a little girl through snow, silhouettes",23:"a policeman with a top hat watching from the shadows, silhouette",24:LR,
25:CH,26:"a heavy iron chain",27:"a broken chain on the ground in morning light",28:"a man helping strangers, silhouette",29:"a barricade in Paris in 1832, silhouettes",30:"a policeman on a bridge over the Seine at night, silhouette",31:"a hand offering bread to another hand",32:CH,33:"a person writing in a notebook by lamplight",34:"a door left open with light",35:"a stone fortress on a rocky island at sunset",36:CH}
T={8:["1815",""],10:["19 ans","de bagne"],13:["monseigneur Myriel",""],23:["Javert",""]}
EF={3:X,4:X,5:X,6:X,7:X,11:X,15:X,17:X,24:X,25:X,26:X,27:X,31:X,32:X,36:X,22:'neve',12:S,14:S,20:S,30:S}
P={k:A(L.get(k,CH),EF.get(k,E),T.get(k)) for k in range(1,37)}
M={4:1}; M_DE='proprio'
FOTOS={}
