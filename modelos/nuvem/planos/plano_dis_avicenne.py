# Le Disciple — Avicenne (misterio). Avicenne/al-Farabi: NUNCA em animação; só obra real. Animações: homem flutuando anônimo, Bukhara, biblioteca, mercado de livros.
E='poeira'; S='estrelas'; X='nenhum'
A=lambda p,e=E,t=None: ('a',p,e,t) if t else ('a',p,e)
FL="a human silhouette floating in empty air surrounded by soft light, eyes covered"
LR="a golden laurel wreath on a stone pedestal"
L={1:FL,2:FL,3:"a question mark of light in the dark",4:"an old Persian manuscript open by candlelight",5:"a door opening onto light",6:"three oil lamps on a stone path",7:"a boy reading a large book by lamplight, silhouette",8:"a book read forty times with worn pages",9:FL,10:LR,11:"the city of Bukhara with domes and mud brick walls in the tenth century at dusk",
12:"the city of Bukhara with domes and mud brick walls in the tenth century at dusk",13:"a young boy reciting from a book in a courtyard, silhouette",14:"a young healer with medicinal herbs and a patient, silhouettes",15:"a palace with a sick prince in bed and a young doctor, silhouettes",16:"a vast library with many shelves and lanterns",17:"a person surrounded by flying books",18:"a large encyclopedic book of medicine",19:"a medieval European university hall with students, silhouettes",
20:"a closed old book with a lock",21:"a person reading the same book over and over at night, silhouette",22:"a person with head in hands among books, silhouette",23:"a booksellers' market in an old Persian city with stalls, silhouettes",24:"a small old book handed over in a market",25:"a lamp lighting up the pages of a book",26:"a key of light in a dark keyhole",27:"a stranger at a street corner holding out a book, silhouette",28:LR,
29:FL,30:FL,31:"a glowing heart of light inside a floating silhouette",32:"a silhouette made of stars",33:"a candle flame separate from its candle",34:"a quill writing on paper by candlelight",35:"a calm lake at night",36:"a calm presence of light inside a busy crowd",37:"a person sitting with eyes closed in silence, silhouette",38:"a soft light shining in darkness",39:"an old book on a desk",40:"the city of Bukhara at sunset"}
T={12:["~980","Boukhara"],18:["le Canon de la médecine",""],23:["al-Farabi","3 dirhams"],29:["l'homme volant",""]}
EF={1:S,2:S,9:S,29:S,30:S,31:S,32:S,3:X,4:X,5:X,6:X,8:X,10:X,18:X,20:X,24:X,25:X,26:X,28:X,33:X,39:X}
P={k:A(L.get(k,FL),EF.get(k,E),T.get(k)) for k in range(1,41)}
M={18:14,14:8,4:17,15:18,13:22,24:19}; M_DE='proprio'
FOTOS={}
