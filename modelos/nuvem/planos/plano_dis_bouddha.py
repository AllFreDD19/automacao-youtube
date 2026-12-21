# Le Disciple — Les quatre nobles vérités (reflexao). O Buda (pessoa histórica) NUNCA em animação: só estátuas/pinturas reais (M).
# Animações SEM pessoas nem estátuas: flecha, lótus, árvore Bodhi, tigela de arroz, chamas, rios, Himalaia.
E='poeira'; S='estrelas'; X='nenhum'
A=lambda p,e=E,t=None: ('a',p,e,t) if t else ('a',p,e)
HIM="the foothills of the Himalaya at dawn with mist, rice terraces and a river, no people"
L={1:"a single arrow stuck in the ground with dust in the air",2:"a lotus flower opening on a dark pond at dawn",3:"a healer's bowl of herbs and a clay cup",4:"an arrow with a feathered shaft lying on a path",5:"a question mark made of light over a pond",6:"three oil lamps on a stone path",
7:"four doors of an ancient palace, one open to the light",8:"an empty clay bowl with a single grain of rice",9:"four lotus flowers floating on calm water",10:"a golden laurel wreath on a stone pedestal",11:HIM,12:"an ancient garden of Lumbini with a sal tree in bloom, no people",
13:"a starry sky above an ancient palace",14:"an ancient Indian royal crown on a cushion",15:"a luxurious ancient Indian palace garden with fountains and flowers, no people",16:"palace pavilions and lotus pools in the evening",17:"a palace gate opening onto a dusty road",18:"a wooden walking stick and a worn shawl on the road",
19:"a funeral pyre smoke rising by a river at dusk",20:"falling autumn leaves on a stone path",21:"a simple ochre robe and a begging bowl on a rock",22:"a path disappearing into misty mountains",23:"a palace window at night with an empty road under the moon",24:"a lonely forest path in ancient India",
25:"a stony forest clearing in harsh sunlight",26:"a single grain of rice on a leaf",27:"a dry riverbed under a pale sky",28:"a clay bowl of rice milk on a stone by a river",29:"footprints leaving in the sand",30:"a scale perfectly balanced between gold and stones",
31:"a path running between two mountains",32:"a huge bodhi tree under the stars",33:"the bodhi tree at dawn with golden light through the leaves",34:"the morning star rising above a great tree",35:"a deer park with gazelles at dawn near an ancient city",36:"four oil lamps in a row",
37:"a golden laurel wreath on a stone pedestal",38:"a cracked clay pot",39:"a wheel of an ox cart slightly off its axis",40:"a withered flower beside a blooming one",41:"a candle flame flickering in wind",42:"hands gripping sand that runs through fingers",
43:"clouds changing shape over mountains",44:"a flame going out with a wisp of smoke",45:"a lamp flame extinguished, gentle smoke rising",46:"an eight-spoked wheel of light",47:"eight stepping stones crossing a river",48:"a lotus opening with light",
49:"an endless starry sky",50:"a dark night sky with a single star",51:"an arrow and a bow on the ground",52:"a broken arrow on a path",53:"a hand drawing an arrow out of a tree trunk",54:"two sal trees in bloom at dusk",
55:"falling petals in the evening wind",56:"three oil lamps on a stone path",57:"a pebble dropped into calm water",58:"a tight knot of rope beginning to loosen",59:"a candle and a fallen leaf on a windowsill at night",60:"an old book on a desk with a lotus",61:"a golden laurel wreath on a stone pedestal",62:HIM+", sunset"}
T={1:["Bouddha","les quatre nobles vérités"],12:["Lumbini","Népal"],25:["six ans","d'austérités"],32:["Bodh-Gaya","l'arbre de l'éveil"],38:["1","dukkha, la souffrance"],41:["2","la soif"],44:["3","le nirvana"],46:["4","la voie octuple"]}
EF={13:S,32:S,34:S,49:S,50:S,1:X,3:X,5:X,6:X,8:X,10:X,14:X,26:X,30:X,36:X,37:X,38:X,46:X,56:X,61:X}
P={k:A(L.get(k,HIM),EF.get(k,E),T.get(k)) for k in range(1,63)}
M={32:31,33:8,34:6,36:10,16:20,13:30,22:33,46:34,54:14,48:36,57:57,49:2}; M_DE='proprio'
