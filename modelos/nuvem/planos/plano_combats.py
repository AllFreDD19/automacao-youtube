# Le Disciple — 7 combats (reflexao; teste do formato "filosofia prática em 2a pessoa", 2026-12-23).
# Sénèque, Épictète, Marc Aurèle: só em obras reais (museus). Cenas do dia a dia: animação em silhueta, sem rosto real.
E='poeira'; S='estrelas'; X='nenhum'; B='brasas'; C='chuva'
A=lambda p,e=E,t=None: ('a',p,e,t) if t else ('a',p,e)
EST="a quiet study with scrolls, an oil lamp and a window at dusk, warm amber light"
L={
2:"an hourglass with golden sand falling slowly",3:"three paths meeting at one point at dawn",4:"a rich Roman villa and a chained slave's hands, contrast",
7:"three different lives as three silhouettes walking toward the same light",8:"seven stone doors in a row, light behind them",9:"a person carrying invisible heavy weights, silhouette",10:"the seventh door glowing brighter than the others",
11:"broken chains on the floor in morning light",13:"a person breathing calmly by an open window at dawn, silhouette",15:"a person arguing alone in an empty room, silhouette",
17:"people whispering behind someone's back in an office, silhouettes",18:"colleagues, family and a neighbor talking, silhouettes",19:"a person judged by pointing fingers, silhouette",20:"a person lying awake at night replaying a conversation, silhouette",
21:"an alarm clock at 3 a.m. by a bed, dark room",22:"a trap made of words",24:"a slave market in ancient Rome, chains, silhouettes",25:"a Roman house of a rich freedman with columns",26:"a cruel master and a slave, silhouettes, dramatic shadows",
27:"a calm man sitting while a shadow twists his leg, silhouettes",28:"a broken stick on the ground",29:"a question mark of light over an old manuscript",30:"a teacher speaking to students under a Greek portico, silhouettes",31:"a student writing notes on a scroll",
34:"a person reading a sentence again on a page",35:"a bird flying out of an open cage",36:"two signs with arrows pointing in opposite directions",37:"another person's thought bubble that does not belong to you",38:"hands letting go of a rope",39:"handing over a set of keys to a stranger",
40:"a young man shouting to convince a crowd, silhouette",41:"a thirty year old man waiting to be understood, silhouette",43:"a person at a crossroads thinking",44:"a person reading a critical letter, silhouette",45:"a cloud passing in a blue sky",46:"a calm lake",47:"a scale balanced",48:"a door opening onto a larger room",49:"the first page of an old book glowing",
55:"a mirror reflecting a life",56:"a person exhausted carrying many boxes labeled with worries, silhouette",57:"grown up children leaving home, a parent watching, silhouettes",58:"a television showing news, a person in an armchair, silhouette",59:"a doctor's stethoscope and medicine on a table",
60:"a calm person among moving crowds",61:"energy as light flowing into a seed",62:"an ancient archer aiming at a target, silhouette",63:"an archer drawing a bow carefully",64:"an arrow deviated by the wind",65:"an arrow flying beautifully, target far away",
66:"a parent and adult children at a table, silhouettes",67:"a parent giving advice, silhouettes",68:"a bow and an arrow on a table",69:"wind blowing leaves away",70:"a person whose happiness is held by strings by others, silhouette",
71:"an old book opened gently",72:"a hand returning a key",73:"an empty field returned to its owner",74:"a hand taking back a lent object",75:"travellers resting at an ancient inn",76:"loved ones as silhouettes in warm light",77:"a person at a grave with flowers, silhouette",78:"hands opening to release a bird",79:"a family meal in warm light, silhouettes",
80:"a dizzying spiral staircase",82:"a pair of glasses changing the view of the world",83:"a train platform with a delayed train board",84:"an angry person checking a watch, silhouette",85:"a person rewriting a sentence",86:"a sheet of paper with a line drawn in the middle",
89:"a long column on a page",90:"a tired person resting head on hands",91:"a trap in a forest path",92:"a person letting go of a balloon",93:"a person chained between two shadows, past and future",94:"a third door",
97:"Cordoba in ancient times, Roman Spain, river and bridge",98:"a rich Roman villa with gardens",99:"a rocky island coast of Corsica, an exile alone, silhouette",100:"a Roman imperial palace at night, threatening shadows",101:"an uncertain dark road ahead",
102:"a Roman writing a letter by an oil lamp",104:"catastrophes imagined as storm clouds in a thought bubble",105:"a hospital waiting room, empty chair",106:"two people talking calmly instead of arguing",107:"a person enjoying a cup of tea alone, peaceful",108:"a person suffering twice, shadow doubled",
109:"a hand stopping a falling domino",111:"a strange key",112:"a prisoner chained to his guard, silhouettes",113:"a mind floating away from the present toward the horizon",114:"a second chain on the floor",115:"a person looking at old photographs, regret",116:"a heavy backpack of memories",
117:"turning a stone to see the other side",118:"a treasure chest locked safely",119:"golden memories in a jar",120:"an old tree that survived storms",121:"a philosopher thinking of storms calmly",122:"a person imagining a storm, then calm sea",123:"a person facing a dark shadow calmly",124:"empty wallet and a bed of illness",
125:"a person standing upright in a storm",126:"a shadow shrinking under light",128:"a long road of life seen all at once, overwhelming",129:"many mountains to climb seen at once",130:"one small step on a path",131:"a smile of embarrassment",132:"only today's stone to carry",133:"a light feather",
134:"a comment written on paper",135:"a person setting down a burden",136:"a fire fed by two winds",137:"a fourth door",139:"a Roman writing a treatise",140:"a flash of madness, lightning in a mind",141:"an angry face as a mask, dramatic shadows",142:"a person losing control, broken cup",
143:"an angry man raising his hand over a slave, silhouettes",144:"a raised hand frozen in the air",145:"a friend passing by a courtyard",147:"a medicine bottle labeled time",149:"a hand stopping before sending a message on a phone",150:"a fire going out without wood",151:"an explosion of anger fading",
152:"embers that never go out",153:"two brothers turning their backs, silhouettes",154:"a parent and a child far apart, silhouettes",155:"stones in a backpack",156:"a person walking bent under weight",157:"intrigues in a Roman imperial court, whispering shadows",
159:"a sunrise from a tent in a military camp",161:"a crowd of difficult people at dawn, silhouettes",162:"a vaccine bottle and a shield",163:"a person calmly meeting rude people",164:"lost travellers in a fog",165:"a lost person, not a monster",166:"a lost traveller being helped",
167:"a Roman philosopher by an oil lamp in the evening",168:"a lamp being blown out, a man reflecting in the dark",170:"a person standing taller",171:"a person forgiving himself",172:"an open hand",173:"a sunrise over a new day",174:"expectations as strings tied to others",175:"a fifth door",
177:"school grades, a promotion and family comparisons as papers",178:"a family dinner with comparisons, silhouettes",179:"a person seeing himself through others' eyes",180:"a report card waiting",181:"a person waiting for applause, silhouette",
184:"an emperor writing at night in a tent by lamplight, silhouette from behind",185:"names fading on a wall",186:"an emperor's tent at night on the frontier",187:"a bird released from a cage",188:"a family meal with a critical brother-in-law, silhouettes",189:"a direct pointing finger",
190:"a fool's cap on a philosopher",191:"a silent person among loud know-it-alls",192:"a price tag on freedom",193:"aging hands holding a cup",194:"fashions passing like leaves",195:"a statue built and smashed",196:"coins changing value",197:"an inner judge as a light inside a person",
198:"a wise man watching from a distance as a reference",199:"a compass",200:"a person acting rightly in silence",201:"an old book opening at the first page",202:"a list of gratitude written on parchment",206:"a surprise name on a page",208:"an exclamation of light",209:"a former slave's book in an emperor's hands",
210:"a friend lending a book to another",211:"a sheet of paper and a pen",212:"writing names of loved ones",213:"gifts received",214:"a cup filling with light",215:"a rich man of gratitude with empty hands",216:"a calendar week",217:"a person doing a good deed unseen",218:"a broken chain",
219:"two remaining doors",220:"a treasure thought to be endless",222:"an old book surviving two thousand years",223:"people complaining that life is short",224:"a short candle",226:"a long road generously given",227:"a question mark",228:"a person defending a wallet",229:"a garden fence moved by a neighbor",
230:"a thief taking an hourglass",231:"screens, empty talk and obligations",232:"sand that cannot go back into an hourglass",233:"a Roman letter sealed",235:"life passing while a person waits",236:"waiting for tomorrow, today lost",237:"a Roman philosopher admitting his faults",238:"a person counting coins of time",
239:"an account book of time",240:"a ruined man who never looks at his accounts",241:"a person looking honestly in a mirror",242:"an older person looking at a sunset",243:"a road whose end is hidden",244:"lost time as an empty chair",245:"years passing in a blink",246:"a retirement party and an empty chair",
247:"an inventory list",249:"a person waiting at a window",250:"loved ones, a book and a garden",251:"a choice between two paths",252:"time given back as light",253:"a morning walk and a book",254:"a phone call to a loved one",255:"the seventh door",256:"a closed door that many refuse to open",257:"chains falling",258:"a listener by a window",
259:"a community gathered around a fire, silhouettes",261:"anti-aging creams and diet advertisements",262:"a mirror reflecting wrinkles",263:"a slow defeat as a sunset",264:"birthday candles and a gray hair",266:"a Roman country house in the hills near Rome",267:"a villa in disrepair and leafless plane trees",
268:"old trees with bare branches",269:"a young man planting a sapling long ago",270:"a toothless old man at a door, silhouette",271:"an old man recognizing an old friend",272:"small clay figurines given to a child",273:"two children playing long ago",274:"a philosopher smiling at old age",
276:"ripe fruits at the end of autumn",277:"a gentle downhill path at sunset",278:"a question mark",279:"roots of all fears",280:"a person posing for others",281:"hands grasping too much",282:"a clock threatening",283:"a long grudge",284:"footprints left behind",285:"an endless reserve of days, illusion",
286:"facing a shadow with calm",288:"everything put in its place",289:"a door to leave life, open, calm",290:"a guiding light over actions and words",291:"a revelation of light",292:"not a quiet palace",293:"a cold military camp by the Danube at night, soldiers' tents",295:"war, plague and fatigue",296:"a private notebook written in Greek",
298:"not lessons to impress",299:"a person becoming free each evening",300:"words still glowing after centuries",301:"a morning practice",302:"a phone turned face down on a table",303:"a person sitting by a window at dawn, silhouette",307:"a lamp being turned off at night",308:"a day reviewed as a scroll",
309:"seven doors, some open",310:"a person regaining himself",311:"freedom as a bird over the sea",312:"an emperor's notebook",313:"a community around a light",314:"an hourglass with the last golden grains",
}
EF={2:X,11:X,21:X,28:X,49:X,68:X,72:X,86:X,89:X,111:X,147:X,149:X,162:X,192:X,196:X,199:X,202:X,211:X,224:X,230:X,232:X,233:X,239:X,247:X,302:X,312:X,314:X,159:S,186:S,293:S,20:S,168:S,307:S}
P={k:A(L.get(k,EST),EF.get(k,E)) for k in range(1,315)}
# Obras de museu (museus_folha_N do próprio projeto)
M={5:6,12:8,14:241,22:242,23:253,30:263,32:244,51:50,53:250,54:251,62:52,87:256,96:37,97:4,103:31,110:257,116:126,118:198,120:122,127:5,
 139:29,146:64,143:55,157:15,160:20,167:192,182:19,183:5,193:127,194:205,203:132,204:83,205:254,207:1,214:126,222:38,225:214,226:223,
 234:226,242:134,245:219,265:33,266:18,267:165,268:176,270:144,271:122,275:257,276:198,286:203,287:205,293:110,294:115,296:239,297:226,303:145,
 305:151,306:159,311:155,183:16,184:7,186:117,123:204,77:218,262:224,176:249,190:258,191:139,198:28,92:173,306:162}
M_DE='proprio'
MOTION={
 1:("frase",{"linhas":["APRÈS 50 ANS","ARRÊTE CES 7 COMBATS"],"destaque":["50","7"],"pequeno":"La sagesse des stoïciens"}),
 6:("arcos",{"rotulos":["SÉNÈQUE","ÉPICTÈTE","MARC AURÈLE"],"titulo":"TROIS VIES, UNE MÊME LIBERTÉ"}),
 16:("capitulo",{"numero":"I","nome":"SE JUSTIFIER","parte":"COMBAT 1 SUR 7"}),
 33:("frase",{"linhas":["IL NE CONNAISSAIT PAS","MES AUTRES DÉFAUTS"],"destaque":["AUTRES"],"pequeno":"Épictète · Manuel, 33"}),
 50:("capitulo",{"numero":"II","nome":"TOUT CONTRÔLER","parte":"COMBAT 2 SUR 7"}),
 52:("cartoes",{"titulo":"CE QUI DÉPEND DE NOUS","itens":["NOS JUGEMENTS","NOS DÉSIRS","NOS INTENTIONS"]}),
 81:("frase",{"linhas":["CE NE SONT PAS LES CHOSES","MAIS NOS JUGEMENTS"],"destaque":["JUGEMENTS"],"pequeno":"Épictète · Manuel, 5"}),
 88:("arcos",{"rotulos":["DÉPEND DE MOI","NE DÉPEND PAS DE MOI"],"titulo":"LA FEUILLE EN DEUX COLONNES"}),
 95:("capitulo",{"numero":"III","nome":"LE PASSÉ ET L'AVENIR","parte":"COMBAT 3 SUR 7"}),
 103:("frase",{"linhas":["NOUS SOUFFRONS PLUS SOUVENT","EN IMAGINATION QU'EN RÉALITÉ"],"destaque":["IMAGINATION"],"pequeno":"Sénèque · Lettres à Lucilius, 13"}),
 110:("frase",{"linhas":["TU CESSERAS DE CRAINDRE","SI TU CESSES D'ESPÉRER"],"destaque":["CRAINDRE","ESPÉRER"],"pequeno":"Hécaton, cité par Sénèque · Lettre 5"}),
 138:("capitulo",{"numero":"IV","nome":"LA COLÈRE","parte":"COMBAT 4 SUR 7"}),
 148:("frase",{"linhas":["LE PLUS GRAND REMÈDE","À LA COLÈRE : LE DÉLAI"],"destaque":["DÉLAI"],"pequeno":"Sénèque · De la colère"}),
 158:("frase",{"linhas":["LA MEILLEURE VENGEANCE","NE PAS LUI RESSEMBLER"],"destaque":["RESSEMBLER"],"pequeno":"Marc Aurèle · Pensées, VI, 6"}),
 169:("cartoes",{"titulo":"L'EXAMEN DU SOIR","itens":["QUEL DÉFAUT AS-TU SOIGNÉ ?","À QUOI AS-TU RÉSISTÉ ?","EN QUOI ES-TU MEILLEUR ?"]}),
 176:("capitulo",{"numero":"V","nome":"L'APPROBATION","parte":"COMBAT 5 SUR 7"}),
 202:("cartoes",{"titulo":"CE QUE JE DOIS AUX AUTRES","itens":["MON GRAND-PÈRE : LA DOUCEUR","MA MÈRE : LA SIMPLICITÉ","MES MAÎTRES : LA PATIENCE"]}),
 221:("capitulo",{"numero":"VI","nome":"LE TEMPS PERDU","parte":"COMBAT 6 SUR 7"}),
 225:("frase",{"linhas":["NOUS N'AVONS PAS PEU DE TEMPS","NOUS EN PERDONS BEAUCOUP"],"destaque":["PERDONS"],"pequeno":"Sénèque · De la brièveté de la vie"}),
 234:("frase",{"linhas":["VINDICA TE TIBI"],"destaque":["TIBI"],"pequeno":"Revendique-toi pour toi-même · Sénèque, Lettre 1"}),
 248:("cartoes",{"titulo":"L'INVENTAIRE DU TEMPS","itens":["CE QUE TU N'AS PAS CHOISI","LES DISPUTES","L'ATTENTE","CE QUI COMPTE"]}),
 260:("capitulo",{"numero":"VII","nome":"LA VIEILLESSE ET LA MORT","parte":"COMBAT 7 SUR 7"}),
 275:("frase",{"linhas":["EMBRASSONS LA VIEILLESSE","ET AIMONS-LA"],"destaque":["AIMONS-LA"],"pequeno":"Sénèque · Lettres à Lucilius, 12"}),
 287:("frase",{"linhas":["MEMENTO MORI"],"destaque":["MORI"],"pequeno":"Souviens-toi que tu vas mourir"}),
 294:("frase",{"linhas":["ÉCRIT CHEZ LES QUADES","AU BORD DU GRANUA"],"destaque":["QUADES"],"pequeno":"Marc Aurèle · Pensées, fin du livre I"}),
 297:("frase",{"linhas":["À SOI-MÊME"],"destaque":["SOI-MÊME"],"pequeno":"Le titre des Pensées dans les manuscrits"}),
 304:("arcos",{"rotulos":["LES GENS DIFFICILES","CE QUI DÉPEND DE MOI","UN CADEAU"],"titulo":"LA PRATIQUE DU MATIN"}),
 96:("quadro",{"imagem":"museus_acervo/037.jpg","legenda":"SÉNÈQUE","sub":"PORTRAIT GRAVÉ D'APRÈS UN BUSTE ANTIQUE"}),
 182:("quadro",{"imagem":"museus_acervo/005.jpg","legenda":"MARC AURÈLE","sub":"EMPEREUR DE 161 À 180 · AUREUS EN OR"}),
}
for k in MOTION: M.pop(k, None)
# revisão: tirar obras que poderiam ser lidas como outra pessoa (Diógenes, Heráclito, Platão na caverna...) ou lugar errado
for k in (143,62,190,191,204,97,266,157,186,296,214,92,118,276,120,53,22,23,110,275,225,234,297,176,287,294):
    M.pop(k, None)
M.update({233:226,237:214,288:205,191:249,269:173,134:122,274:257,31:50})
for k in MOTION: M.pop(k, None)
