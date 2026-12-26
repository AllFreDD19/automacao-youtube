# Le Disciple — Bergson (aprendizado). Bergson: NUNCA em animação; só foto/retrato real. Animações: açúcar na água, relógios, melodia, riso.
E='poeira'; S='estrelas'; X='nenhum'
A=lambda p,e=E,t=None: ('a',p,e,t) if t else ('a',p,e)
SU="a sugar cube dissolving in a glass of water in soft light"
LR="a golden laurel wreath on a stone pedestal"
L={1:SU,2:"Paris at the beginning of the twentieth century with the Seine",3:"a crowded lecture hall in Paris around 1910, silhouettes",4:SU,5:"three oil lamps on a stone path",6:"a clock face melting into music notes",7:"a theatre mask laughing",8:SU,9:LR,10:"Paris at the end of the nineteenth century at dusk with gas lamps",
11:"a Paris street in 1859 with horse carriages",12:"a blackboard with mathematics and a philosophy book",13:"an old thesis book of 1889 on a desk",14:"identical clocks lined up in a row",15:"a river of light flowing",16:"a clock with a heavy dark hand and a clock with a light golden hand",17:"music notes flowing into each other like a melody",18:"a figure made of gears, silhouette",19:"a person listening to inner music with eyes closed, silhouette",
20:"an old book of 1900 on a table",21:"a puppet on strings",22:"a man slipping on a pavement, silhouette",23:"a distracted man repeating the same gesture, silhouette",24:"a mechanical puppet with human clothes",25:"people laughing together in a café, silhouettes",26:"a sprouting seed with a burst of golden energy",27:"a Nobel medal on a velvet cloth",28:LR,
29:SU,30:"an hourglass that cannot be turned faster",31:"a person waiting by a window, silhouette",32:"a flower opening slowly",33:"a scar healing and two friends walking together, silhouettes",34:"a hand that stops pushing a door",35:"a person sitting calmly in a waiting room, silhouette",36:"a cup of tea steaming by a window",37:"a person looking at the sky, silhouette",38:"an hourglass on a stone table",39:"Paris rooftops at sunset"}
T={11:["1859","Paris"],14:["le temps des horloges",""],15:["la durée",""],20:["1900","Le Rire"],27:["1927","prix Nobel"]}
EF={1:X,4:X,5:X,7:X,8:X,9:X,12:X,13:X,14:X,20:X,21:X,24:X,27:X,28:X,29:X,30:X,36:X,38:X,15:S,17:S,26:S}
P={k:A(L.get(k,SU),EF.get(k,E),T.get(k)) for k in range(1,40)}
M={}; M_DE='proprio'
FOTOS={}
