# Le Disciple — Rousseau, Rêveries (natureza). Rousseau: NUNCA em animação; só retrato/obra real. Animações: caminhos, lago de Bienne, barco vazio, plantas.
E='poeira'; S='estrelas'; X='nenhum'
A=lambda p,e=E,t=None: ('a',p,e,t) if t else ('a',p,e)
LK="a calm lake with a small wooded island at dawn, mountains far behind, no people"
LR="a golden laurel wreath on a stone pedestal"
L={1:"a lone walker on a country path at dusk, silhouette",2:"an old book open on a wooden table",3:"a country lane near Paris in the eighteenth century with a walker, silhouette",4:"sunlight breaking through trees on a path",5:"a door opening onto light",6:LR,7:"Paris in the eighteenth century by the Seine at dusk",
8:"a crowd cheering and a crowd shouting, two sides, silhouettes",9:"books burning in a public square",10:"eyes watching from the dark",11:"a quill pen and paper by candlelight",12:"a winding path through a meadow",13:"an unfinished page with a pen laid down",14:"a big dog running ahead of a horse carriage on a country road",15:"a man lying on the ground of a country road, silhouette",16:"a sky with a few stars above green trees at dusk",17:"a soft golden light rising over a meadow",
18:LK,19:"an empty wooden rowing boat drifting on a calm lake",20:"small waves lapping on a lake shore",21:"a calm lake reflecting the sky",22:"a single drop falling on still water",23:"a meadow with wildflowers in morning light",24:"pressed plants and flowers in an old herbarium",25:"a magnifying glass over a leaf",26:LR,
27:"clouds passing over a calm lake",28:"an empty chair by a window",29:"clouds moving over a lake",30:"a small island with poplar trees and a white tomb on a lake",31:"masks of people smiling around an empty center",32:"a small flower growing alone on a rock",33:"a window open onto a tree and a little water",34:"a calm lake at sunset",35:"a cabin by a pond in the woods",36:LK}
T={14:["24 octobre 1776","Ménilmontant"],18:["1765","l'île de Saint-Pierre"],22:["« le sentiment","de l'existence »"],30:["1778","Ermenonville"]}
EF={16:S,2:X,5:X,6:X,9:'brasas',10:X,11:X,13:X,22:X,24:X,25:X,26:X,28:X,31:X,32:X}
P={k:A(L.get(k,LK),EF.get(k,E),T.get(k)) for k in range(1,37)}
M={2:17,8:22,32:25,30:41,11:33,24:48,19:46,20:4,21:44,23:10}; M_DE='proprio'
FOTOS={}
