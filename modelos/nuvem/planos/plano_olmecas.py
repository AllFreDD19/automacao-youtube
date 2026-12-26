# Impérios — Olmecas (epico, antigo). Sem pessoas reais; cabeças colossais só por foto/obra real quando houver; animações: pântanos, selva, rios, cabeças em silhueta.
E='poeira'; S='estrelas'; X='nenhum'
A=lambda p,e=E,t=None: ('a',p,e,t) if t else ('a',p,e)
SE="humid tropical lowlands with rivers, swamps and jungle on the Gulf coast at golden hour, no people"
LR="a golden laurel wreath on a stone pedestal"
L={1:"a farmer digging in a field and finding a round dark stone, silhouette, 1862",2:"a colossal stone head emerging from the earth in a field",3:"a colossal stone head with a helmet in the jungle at dawn",4:"a map of Mesoamerica glowing",5:"giant stone blocks dragged on logs by many people, silhouettes",6:"a door opening onto light",7:LR,8:SE,
9:SE,10:"an ancient earthen plateau with platforms in the jungle, silhouettes of people",11:"an ancient earthen pyramid on an island surrounded by swamps at dusk",12:"rubber trees with white latex dripping",13:"rubber trees with white latex dripping",14:"rubber balls offered in a sacred swamp",15:LR,
16:"a row of colossal stone heads with helmets at sunset",17:"a colossal stone head towering over people, silhouettes",18:"colossal stone heads with different helmets",19:"a ruler in a feathered headdress on a throne, silhouette",20:"volcanic mountains with basalt boulders",21:"stone blocks floated on rafts along a river, silhouettes",22:"a small jade figure of a jaguar-baby",23:"an ancient ball game court with players, silhouettes",
24:"an abandoned ceremonial center overgrown by jungle",25:"an abandoned ceremonial center overgrown by jungle",26:"a door opening onto light",27:"a river changing course and a volcano smoking",28:"warriors fighting in the jungle, silhouettes",29:"Mayan pyramids in the jungle at dawn",30:"a colossal stone head in the jungle at night",31:"a great Aztec city on a lake at sunset",32:LR}
T={1:["1862","Veracruz"],10:["~1200 a.C.","San Lorenzo"],16:["17","cabezas colosales"],25:["~400 a.C.","La Venta"]}
EF={4:X,6:X,7:X,15:X,22:X,26:X,32:X,30:S}
P={k:A(L.get(k,SE),EF.get(k,E),T.get(k)) for k in range(1,33)}
M={22:20,19:18,18:4,23:22,4:6}; M_DE='proprio'
FOTOS={2:1,16:1,30:1,3:1,11:3,25:3,20:2}
