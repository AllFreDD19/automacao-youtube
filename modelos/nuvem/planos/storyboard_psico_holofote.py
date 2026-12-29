import json
def C(modelo,ate,params=None,ev=None,**extra):
    d={"modelo":modelo}
    if ate: d["ate"]=ate
    d["params"]=params or {}
    if ev: d["ev"]=ev
    d.update(extra);return d
# 2026-12-29 (dono: tom mais dark): versões escuras das paletas
A='sombra_azul';M='sombra_roxa';R='sombra_ambar';I='sombra_vermelha';E='sombra_aurora';K='sombra_verde'
cenas=[
C("frase","they actually do.",{"texto":"People notice you far less than you think.","destaque":"less","marcador":"circulo"},{"destaque":"far more than"}),
C("barras","bigger than you think.",{"cabecalho":"HOW MUCH PEOPLE NOTICE","itens":[{"nome":"What you think","valor":2,"cor":"azul","rotulo_valor":"a lot"},{"nome":"What they do","valor":1,"rotulo_valor":"much less"}],"nota":"the gap was measured"},{"barra0":"Psychologists have","barra1":"bigger"}),
C("plateia","every eye on you.",{"todos":True,"rotulo":"every eye on you?"},{"olhar":"walked into a room"}),
C("cena_personagem","anyone would remember.",{"acao":"bandeja","cenario":"cafe","roupa":"#e9e4da","faixa":"#8a5a3c","barba":False,"longo":True,"cabelo":"#5a3a22","balao":"Oh no... ☕","expr":"surpresa"},{"balao":"spilled coffee"}),
C("pergunta","bring it up?",{"rotulo":"so why?"}),
C("lista","how other people actually see them.",{"cabecalho":"COMING UP","itens":["A very embarrassing T-shirt","Why your nerves feel visible","A confidence pose that failed","How others see your worst moments"],"tamanho":56},{"item0":"There's an experiment","item1":"There's a reason","item2":"There's a famous","item3":"there's a finding"}),
C("frase","why do we feel watched?",{"texto":"So... why do we feel watched?","destaque":"watched","rotulo":"today"},{"destaque":"watched"}),
C("apresentacao","let's find out.",{"nome":"Ava","canal":"So Why Do We?","slogan":"The strange things your mind does, and what the science really says."},{"nome":"I'm Ava","canal":"this is So","slogan":"The channel where"}),
# parte 1
C("titulo","with the T-shirt.",{"antes":"part one","titulo":"The T-shirt experiment","sub":"Cornell, 2000","paleta":A}),
C("estudo","slightly cruel experiment.",{"rotulo":"THE EXPERIMENT","ano":"2000","autores":"Thomas Gilovich, Victoria Medvec & Kenneth Savitsky","revista":"Journal of Personality and Social Psychology","achado":"How many people notice your shirt?","paleta":A,"cita":"Gilovich, Medvec & Savitsky, JPSP, 2000"},{"achado":"ran a simple"}),
C("cena_personagem","on the front.",{"acao":"chegar","cenario":"escritorio","roupa":"#f2efe8","faixa":"#c9c2b4","barba":False,"paleta":A,"balao":"...this shirt?","expr":"preocupado"},{"balao":"put on a T-shirt"}),
C("frase","they could imagine.",{"texto":"About the least cool shirt they could imagine.","destaque":"least cool","marcador":"sublinhar","paleta":A},{"destaque":"least cool"}),
C("plateia","taken back out.",{"notam":0,"rotulo":"a room full of students","paleta":A},{"olhar":99}),
C("pergunta","noticed who was on your shirt?",{"rotulo":"so how many?","texto":"How many people do you think noticed your shirt?","paleta":A}),
C("plateia","Surely everyone saw it.",{"notam":0.5,"rotulo":"the wearers guessed: about half","paleta":A},{"olhar":"The students guessed"}),
C("plateia","roughly two times.",{"notam":0.25,"rotulo":"real answer: about a quarter","paleta":A},{"olhar":"Only about a quarter","apagar":"could say"},climax=True),
C("frase","the spotlight effect.",{"texto":"The spotlight effect.","destaque":"spotlight","marcador":"marca","paleta":A},{"destaque":"spotlight effect"}),
C("cena_personagem","what we do.",{"acao":"explicar","cenario":"nenhum","roupa":"#f2efe8","faixa":"#c9c2b4","barba":False,"paleta":A,"holofote":True,"balao":"Everyone sees this!"},{"holofote":"We feel as if","balao":"lighting up"}),
C("plateia","their own shirt.",{"notam":0.17,"rotulo":"they're thinking about their own shirt","paleta":A},{"olhar":"much dimmer","apagar":"much dimmer"}),
C("pergunta","from the inside?",{"rotulo":"so why?","paleta":M}),
# parte 2
C("titulo","always with you.",{"antes":"part two","titulo":"Why it feels so bright","sub":"the view from inside","paleta":M}),
C("comparacao","their own worries.",{"paleta":M,"esq":{"icone":"🎞️","titulo":"You","sub":"every second of it"},"dir":{"icone":"⏱️","titulo":"Them","sub":"a few seconds"}},{"direita":"Everyone else"}),
C("estudo","from one day to the next.",{"rotulo":"THE STUDY","ano":"2002","autores":"Thomas Gilovich, Justin Kruger & Victoria Medvec","revista":"Journal of Experimental Social Psychology","achado":"Do people notice your bad hair day?","paleta":M,"cita":"Gilovich, Kruger & Medvec, JESP, 2002"},{"achado":"In another study"}),
C("icones","far more than they actually did.",{"itens":[{"icone":"💇","nome":"Bad hair day"},{"icone":"✨","nome":"Good hair day"},{"icone":"👀","nome":"Noticed? Less than you think"}],"paleta":M},{"icone0":"A bad hair day","icone1":"A good one","icone2":"Again, people"}),
C("estudo","and then adjust.",{"rotulo":"THE STUDY","ano":"2004","autores":"Nicholas Epley, Boaz Keysar, Leaf Van Boven & Thomas Gilovich","revista":"Journal of Personality and Social Psychology","achado":"We start from our own view, then adjust.","paleta":M,"cita":"Epley et al., JPSP, 2004"},{"achado":"found a deeper"}),
C("cena_personagem","close to it.",{"acao":"digitar","cenario":"escritorio","roupa":"#6b4f8a","faixa":"#2f2346","barba":True,"oculos":True,"paleta":M,"balao":"Anchor: my own view"},{"balao":"Our own experience"}),
C("plateia","But not completely.",{"todos":True,"rotulo":"the imaginary audience · Elkind, 1967","paleta":R,"estampa":False,"roupa":"#4f6b8a","faixa":"#26364a"},{"olhar":"imaginary audience"}),
C("cena_personagem","came out of it.",{"acao":"pular","cenario":"nenhum","roupa":"#e9e4da","faixa":"#8a5a3c","barba":False,"longo":True,"cabelo":"#5a3a22","paleta":E,"holofote":True,"balao":"Subscribe 🔔"},{"balao":"good moment","pula":"subscribe"}),
# parte 3
C("titulo","you're nervous.",{"antes":"part three","titulo":"The illusion of transparency","sub":"can they see your nerves?","paleta":R}),
C("cena_personagem","how anxious you are.",{"acao":"esquecer","cenario":"escritorio","roupa":"#3c6e8a","faixa":"#1c3a4a","barba":False,"oculos":True,"paleta":R,"balao":"They can see it...","expr":"preocupado"},{"balao":"Your heart"}),
C("pergunta","But can they?",{"rotulo":"can they?","paleta":R}),
C("estudo","illusion of transparency.",{"rotulo":"THE STUDY","ano":"1998","autores":"Thomas Gilovich, Kenneth Savitsky & Victoria Medvec","revista":"Journal of Personality and Social Psychology","achado":"We think our feelings show. Mostly, they don't.","paleta":R,"cita":"Gilovich, Savitsky & Medvec, JPSP, 1998"},{"achado":"studied what"}),
C("comparacao","than they really were.",{"paleta":R,"esq":{"icone":"🤥","titulo":"Liars think","sub":"easy to spot"},"dir":{"icone":"🤷","titulo":"Observers","sub":"mostly can't tell"}},{"direita":"much easier"}),
C("frase","Mostly, observers couldn't.",{"texto":"Disgust on your face? Mostly, observers couldn't see it.","destaque":"couldn't","marcador":"riscar","paleta":R},{"destaque":"Mostly"}),
C("comparacao","surprisingly quiet.",{"paleta":R,"esq":{"icone":"📢","titulo":"Inside","sub":"loud"},"dir":{"icone":"🤫","titulo":"Outside","sub":"quiet"}},{"direita":"On the outside"}),
C("estudo","much less visible than it felt.",{"rotulo":"THE EXPERIMENT","ano":"2003","autores":"Kenneth Savitsky & Thomas Gilovich","revista":"Journal of Experimental Social Psychology","achado":"Nervous speakers, two kinds of advice.","paleta":R,"cita":"Savitsky & Gilovich, JESP, 2003"},{"achado":"gave nervous"}),
C("pergunta","change anything?",{"rotulo":"so did it?","paleta":R}),
C("barras","more composed.",{"cabecalho":"OBSERVERS RATED THE SPEECHES","itens":[{"nome":"Told about the illusion","valor":1.5,"cor":"azul","rotulo_valor":"better"},{"nome":"Told to relax","valor":1,"rotulo_valor":"worse"}],"nota":"observers didn't know who heard what","paleta":R},{"barra0":"It did","barra1":"rated their speeches"}),
C("cena_personagem","helped people perform.",{"acao":"explicar","cenario":"nenhum","roupa":"#3c6e8a","faixa":"#1c3a4a","barba":False,"oculos":True,"paleta":E,"holofote":"#9fd8ff","balao":"Less visible than it feels","expr":"sorriso"},{"balao":"Just knowing","holofote":"dimmer"}),
# parte 4
C("titulo","heard of it.",{"antes":"part four","titulo":"The power pose","sub":"a famous fix for nerves","paleta":I}),
C("estudo","something remarkable.",{"rotulo":"THE STUDY","ano":"2010","autores":"Dana Carney, Amy Cuddy & Andy Yap","revista":"Psychological Science","achado":"Two minutes of a power pose.","paleta":I,"cita":"Carney, Cuddy & Yap, Psychological Science, 2010"},{"achado":"reported"}),
C("cena_personagem","they took more risks.",{"acao":"sair","cenario":"nenhum","roupa":"#7a3c3c","faixa":"#3a1c1c","barba":True,"paleta":I,"balao":"Hormones? Risk?"},{"balao":"didn't just feel"}),
C("icones","Power posing was everywhere.",{"itens":[{"icone":"🎤","nome":"A famous talk"},{"icone":"📺","nome":"Watched by millions"},{"icone":"🦸","nome":"Everywhere"}],"paleta":I},{"icone0":"one of the most","icone1":"internet","icone2":"everywhere"}),
C("pergunta","tried it again?",{"rotulo":"so what happened?","paleta":I}),
C("estudo","about two hundred people.",{"rotulo":"REPLICATION","ano":"2015","autores":"Eva Ranehill and colleagues","revista":"Psychological Science","achado":"About 200 people. Same poses.","paleta":I,"cita":"Ranehill et al., Psychological Science, 2015"},{"achado":"repeated"}),
C("lista","that was about it.",{"cabecalho":"WHAT THEY FOUND","itens":["Hormones: no effect","Risk taking: no effect","Feeling powerful: a little"],"tamanho":58,"paleta":I},{"item0":"no effect on hormones","item1":"risk taking","item2":"People did report"}),
C("frase","effects were real.",{"texto":"\"I do not believe that 'power pose' effects are real.\"","destaque":"real","marcador":"riscar","paleta":I,"rotulo":"Dana Carney, 2016"},{"destaque":"no longer believed"}),
C("frase","didn't hold up.",{"texto":"The hormone story didn't hold up.","destaque":"didn't","marcador":"riscar","paleta":I},{"destaque":"didn't hold"}),
C("comparacao","less visible than you feel.",{"paleta":E,"esq":{"icone":"🦸","titulo":"A pose","sub":"didn't hold up"},"dir":{"icone":"💡","titulo":"Information","sub":"worked"}},{"direita":"It was information"}),
C("pergunta","when they do notice?",{"rotulo":"so what do they think?","paleta":E}),
# parte 5
C("titulo","story turns.",{"antes":"part five","titulo":"The liking gap","sub":"where the story turns","paleta":E}),
C("estudo","partner liked them.",{"rotulo":"THE STUDY","ano":"2018","autores":"Erica Boothby, Gus Cooney, Gillian Sandstrom & Margaret Clark","revista":"Psychological Science","achado":"Strangers talk. Then they guess.","paleta":E,"cita":"Boothby et al., Psychological Science, 2018"},{"achado":"paired up"}),
C("barras","the liking gap.",{"cabecalho":"HOW MUCH DID THEY LIKE YOU?","itens":[{"nome":"They actually did","valor":1.6,"cor":"azul","rotulo_valor":"more"},{"nome":"You guessed","valor":1,"rotulo_valor":"less"}],"nota":"people underestimated, again and again","paleta":E},{"barra0":"Again and again","barra1":"underestimated"}),
C("cena_personagem","It lasted for months.",{"acao":"deitado","cenario":"quarto","paleta":"noite","roupa":"#4f7a6b","faixa":"#244a3c","barba":False,"balao":"They thought: that was nice","expr":"sorriso"},{"balao":"the other person"}),
C("lista","Asking for help.",{"cabecalho":"WHAT WE OVERESTIMATE · UNDERESTIMATE","itens":["How much people notice: over","How much they like us: under","The moments we hide: ?"],"tamanho":54,"paleta":E},{"item0":"we overestimate","item1":"we underestimate","item2":"But what about"}),
C("estudo","Asking for help.",{"rotulo":"THE STUDY","ano":"2018","autores":"Anna Bruk, Sabine Scholl & Herbert Bless","revista":"Journal of Personality and Social Psychology","achado":"Imagine showing vulnerability.","paleta":E,"cita":"Bruk, Scholl & Bless, JPSP, 2018"},{"achado":"asked people"}),
C("comparacao","They saw honesty.",{"paleta":E,"esq":{"icone":"🙈","titulo":"When it's you","sub":"weakness"},"dir":{"icone":"🦁","titulo":"When it's them","sub":"courage, honesty"}},{"direita":"someone else"},climax=True),
C("frase","often looks beautiful.",{"texto":"The beautiful mess effect.","destaque":"beautiful","marcador":"circulo","paleta":E},{"destaque":"beautiful mess"}),
C("plateia","the voice in your head.",{"notam":0.5,"rotulo":"kinder than the voice in your head","paleta":E,"expr":"sorriso","cor_luz":"#ffd6a8"},{"olhar":"When it does land"}),
# prática
C("lista","doing the same thing.",{"cabecalho":"TRY THIS","itens":["Replaying a mistake? Remember the T-shirt","Nervous? It's quieter on the outside","Scared to admit it? Picture a friend"],"tamanho":52,"paleta":K},{"item0":"remember the T-shirt","item1":"Before a talk","item2":"how you'd see a friend"}),
C("moldura","It's right here.",{"imagem":"proximo.png","largura":896,"altura":504,"foco":"50% 50%","nome":"Next: why your brain won't let go","sem_filtro":True,"paleta":K}),
C("plateia","their own shirt.",{"notam":0,"rotulo":"thinking about their own shirt","paleta":K,"expr":"sorriso"},{"apagar":"remember"}),
C("encerramento",None,{"antes":"So Why Do We?","titulo":"Nobody's watching that closely.","sub":"I'm Ava","paleta":K}),
]
sb={"paleta":"sombra","fonte":"Mont","musica":"misterio","volume_musica":0.07,
 "destaques":["spotlight","watched","notice","transparency","nervous","pose","liking","beautiful","mess"],"cenas":cenas}
json.dump(sb,open('storyboard.json','w'),ensure_ascii=False,indent=1)
print(len(cenas))
