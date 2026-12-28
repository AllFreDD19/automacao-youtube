import json
P=lambda **k:k
def C(modelo,ate,params=None,ev=None,**extra):
    d={"modelo":modelo}
    if ate: d["ate"]=ate
    d["params"]=params or {}
    if ev: d["ev"]=ev
    d.update(extra);return d
R='reflexao';M='misterio';I='investigacao';A='aprendizado';E='esperanca';K='calma'
cenas=[
# ---- gancho ----
C("frase","on schedule,",{"texto":"By tomorrow morning, you'll have forgotten most of what you learned today.","destaque":"forgotten","marcador":"sublinhar"},{"destaque":"forgotten"}),
C("ano","forty years ago.",{"numero":1885,"de":2026,"antes":"measured in","sub":"and it still holds"}),
C("icones","like this one.",{"itens":[{"icone":"📖","nome":"A chapter"},{"icone":"💼","nome":"A meeting"},{"icone":"🗣️","nome":"A lesson"},{"icone":"▶️","nome":"A video"}]},{"icone0":"A chapter","icone1":"a meeting","icone2":"a language","icone3":"a video"}),
C("cena_personagem","surprisingly little left.",{"acao":"esquecer","cenario":"escritorio","roupa":"#4f6b8a","faixa":"#26364a","barba":False,"balao":"Wait... what was it?"},{"balao":"if someone asked"}),
C("pergunta","where did it go?",{"rotulo":"so why?"}),
C("cabeca","almost nobody uses what it tells us.",{"rotulo":"a curve that predicts forgetting"}),
C("lista","the part that makes learning stick.",{"cabecalho":"COMING UP","itens":["A curve nobody uses","A habit that barely works","A myth that collapsed","A twist about forgetting"],"tamanho":58},{"item0":"There's a study","item1":"There's a study habit","item2":"There's a famous","item3":"there's a twist"}),
C("frase","why do we forget?",{"texto":"So... why do we forget?","destaque":"forget","rotulo":"today"},{"destaque":"forget"}),
C("apresentacao","let's find out.",{"nome":"Brian","canal":"So Why Do We?","slogan":"The strange things your mind does, and what the science really says."},{"nome":"I'm Brian","canal":"this is So","slogan":"The channel where"}),
# ---- parte 1: Ebbinghaus ----
C("titulo","Hermann Ebbinghaus.",{"antes":"part one","titulo":"The forgetting curve","sub":"Germany, 1870s","paleta":R}),
C("cena_personagem","With numbers.",{"acao":"chegar","cenario":"escritorio","oculos":True,"roupa":"#5a4632","faixa":"#2c2218","cabelo":"#4a3a2a","paleta":R,"balao":"Measure memory?"},{"balao":"He wanted to measure"}),
C("comparacao","spoil the measurement.",{"paleta":R,"esq":{"icone":"🔥","titulo":"Fire","sub":"pictures, feelings"},"dir":{"icone":"❓","titulo":"???","sub":"nothing attached"}},{"direita":"That would spoil"}),
C("roleta","\"yat\".",{"itens":["DAX","BOK","YAT","ZIF","MUP"],"rotulo":"no meaning at all","paleta":R},{"item0":"dax","item1":"bok","item2":"yat"}),
C("ano","two thousand three hundred of them.",{"numero":2300,"de":0,"antes":"a pool of about","sub":"nonsense syllables","paleta":R}),
C("cena_personagem","became his own experiment.",{"acao":"pensar","cenario":"escritorio","oculos":True,"roupa":"#5a4632","faixa":"#2c2218","cabelo":"#4a3a2a","paleta":R,"balao":"Test subject: me"},{"balao":"He became"}),
C("cena_personagem","recite them perfectly.",{"acao":"digitar","cenario":"escritorio","oculos":True,"roupa":"#5a4632","faixa":"#2c2218","cabelo":"#4a3a2a","paleta":R,"balao":"DAX · BOK · YAT","longo":True},{"balao":"reading them aloud"}),
C("icones","what was left.",{"itens":[{"icone":"⏱️","nome":"20 minutes"},{"icone":"🕐","nome":"An hour"},{"icone":"🌙","nome":"A day"},{"icone":"📅","nome":"A month"}],"paleta":R},{"icone0":"Twenty minutes","icone1":"An hour","icone2":"A day","icone3":"A month"}),
C("pergunta","partly forgotten?",{"rotulo":"so how?","paleta":R}),
C("frase","timed how long that took.",{"texto":"He relearned it, and timed how long that took.","destaque":"timed","marcador":"circulo","paleta":R},{"destaque":"timed"}),
C("barras","even when he couldn't feel it.",{"cabecalho":"TIME TO LEARN THE LIST","itens":[{"nome":"First time","valor":2,"rotulo_valor":"100%"},{"nome":"Relearning","valor":1,"cor":"azul","rotulo_valor":"50%"}],"nota":"half the effort saved","paleta":R},{"barra0":"If the list","barra1":"in half the time"}),
C("frase","the savings method.",{"texto":"The savings method.","destaque":"savings","marcador":"marca","paleta":R},{"destaque":"savings"}),
C("livro","the numbers were brutal.",{"titulo_pagina":"Über das Gedächtnis","capitulo":"1885 · ON MEMORY","diagrama":"lago","rotulos":["","",""],"legenda_figura":"Ebbinghaus measured his own forgetting.","figura":"H. EBBINGHAUS","carimbo":"Brutal numbers","paleta":R},{"carimbo":"were brutal"}),
C("grafico_linha","around a fifth.",{"titulo":"Memory kept · days after learning","serie":[[0,100],[0.014,58],[0.042,44],[0.375,36],[1,34],[2,28],[6,25],[31,21]],"x":[0,31,5],"y":[0,100,25],"y_rotulo":"{v}%","destaque":"After one day: about a third","fonte":"Ebbinghaus, 1885","cor":"#f0b75a","duracao_linha":5,"fonte_rotulo":"Source:","sem_legenda":True,"paleta":R},{"linha":"After just twenty","destaque":"After a day"}),
C("frase","the forgetting curve.",{"texto":"The forgetting curve.","destaque":"forgetting","marcador":"sublinhar","paleta":R},{"destaque":"forgetting curve"}),
C("cena_personagem","a lot longer.",{"acao":"explicar","cenario":"nenhum","roupa":"#3d6b4f","faixa":"#1f3a2a","barba":False,"balao":"Steep first, then slow","holofote":True,"paleta":R,"longo":True},{"balao":"It drops","holofote":"Whatever survives"}),
C("pergunta","trust that?",{"rotulo":"fair question?","texto":"One man, made-up syllables, 1885. Can we trust that?","paleta":R}),
C("estudo","lists of nonsense syllables.",{"rotulo":"REPLICATION","ano":"2015","autores":"Jaap Murre & Joeri Dros","revista":"PLOS ONE","achado":"One subject, about 70 hours of learning.","paleta":A,"cita":"Murre & Dros, PLOS ONE, 2015"},{"achado":"They repeated"}),
C("frase","almost the same.",{"texto":"The curve came back almost the same.","destaque":"same","paleta":A},{"destaque":"almost the same"}),
C("cena_personagem","sleep in between.",{"acao":"deitado","cenario":"quarto","roupa":"#4a5a7a","faixa":"#22304a","barba":False,"paleta":"noite","balao":"24 h: a little better"},{"balao":"at the twenty-four"}),
C("cerebro","how hard you study.",{"rotulo":"forgetting runs on a schedule","lacos":3,"paleta":A}),
C("frase","And when.",{"texto":"It's how you study. And when.","destaque":"when","marcador":"circulo","rotulo":"the real question","paleta":A},{"destaque":"And when"}),
# ---- parte 2: reler ----
C("titulo","works badly.",{"antes":"part two","titulo":"The rereading trap","sub":"feels great, works badly","paleta":M}),
C("estudo","how do you study?",{"rotulo":"THE SURVEY","ano":"2009","autores":"Karpicke, Butler & Roediger","revista":"Memory","achado":"How do students really study?","paleta":M,"cita":"Karpicke, Butler & Roediger, Memory, 2009"},{"achado":"asked university"}),
C("ano","or their textbook.",{"numero":84,"de":0,"antes":"reread their notes","sub":"percent of students","paleta":M}),
C("barras","number one strategy.",{"cabecalho":"STUDENTS' FAVORITE STRATEGY","itens":[{"nome":"Rereading is #1","valor":55,"cor":"azul","rotulo_valor":"55%"},{"nome":"Something else","valor":45,"rotulo_valor":"45%"}],"nota":"Karpicke et al., 2009","paleta":M},{"barra0":"For more than half","barra1":"number one"}),
C("cena_personagem","you know it.",{"acao":"bandeja","cenario":"cafe","roupa":"#8a5a3c","faixa":"#3d2a1c","barba":False,"oculos":True,"paleta":M,"balao":"I know this already","expr":"sorriso"},{"balao":"It feels like"}),
C("frase","exactly the trap.",{"texto":"And that feeling is exactly the trap.","destaque":"trap","paleta":M},{"destaque":"the trap"}),
C("pergunta","why doesn't it work?",{"rotulo":"so why?","paleta":M}),
C("comparacao","more easily.",{"paleta":M,"esq":{"icone":"👀","titulo":"Familiar","sub":"I've seen this"},"dir":{"icone":"🧠","titulo":"Remembered","sub":"I can recall this"}},{"direita":"is not the same"}),
C("frase","I must know it.",{"texto":"Fluency: \"this is easy, so I must know it.\"","destaque":"Fluency","marcador":"riscar","paleta":M},{"destaque":"Psychologists call"}),
C("comparacao","the page is closed.",{"paleta":M,"esq":{"icone":"📖","titulo":"Recognize","sub":"answer in front of you"},"dir":{"icone":"📕","titulo":"Recall","sub":"page closed"}},{"direita":"pulling it out"}),
C("icones","In the conversation.",{"itens":[{"icone":"📝","nome":"The exam"},{"icone":"💼","nome":"The meeting"},{"icone":"💬","nome":"The conversation"}],"paleta":M},{"icone0":"In the exam","icone1":"In the meeting","icone2":"In the conversation"}),
C("estudo","study techniques.",{"rotulo":"THE REVIEW","ano":"2013","autores":"John Dunlosky and colleagues","revista":"Psychological Science in the Public Interest","achado":"10 popular study techniques, rated.","paleta":M,"cita":"Dunlosky et al., PSPI, 2013"},{"achado":"reviewed"}),
C("barras","than people believe.",{"cabecalho":"HOW USEFUL? (DUNLOSKY, 2013)","itens":[{"nome":"Rereading","valor":1,"rotulo_valor":"low"},{"nome":"Highlighting","valor":1,"rotulo_valor":"low"}],"nota":"the two favorites","paleta":M},{"barra0":"Rereading and","barra1":"highlighting"}),
C("cena_personagem","from now on.",{"acao":"pular","cenario":"nenhum","roupa":"#3c6e8a","faixa":"#1c3a4a","barba":True,"paleta":E,"balao":"Subscribe 🔔","holofote":True},{"balao":"good moment","pula":"subscribe"}),
# ---- parte 3: estilos ----
C("titulo","a quiz in school.",{"antes":"part three","titulo":"The learning styles myth","sub":"an idea in your head","paleta":I}),
C("icones","move and touch things.",{"itens":[{"icone":"👁️","nome":"Visual"},{"icone":"👂","nome":"Auditory"},{"icone":"✋","nome":"Hands-on"}],"paleta":I},{"icone0":"visual learners","icone1":"listening","icone2":"move and touch"}),
C("frase","you'll learn better.",{"texto":"Taught in your own style, you'll learn better?","destaque":"style","paleta":I},{"destaque":"your own style"}),
C("ano","millions of people believe it.",{"numero":1000000,"de":0,"antes":"it sounds kind","sub":"and millions believe it","paleta":I}),
C("pergunta","actually tested it?",{"rotulo":"so what happened?","paleta":I}),
C("estudo","looking for the evidence.",{"rotulo":"THE REVIEW","ano":"2008","autores":"Pashler, McDaniel, Rohrer & Bjork","revista":"Psychological Science in the Public Interest","achado":"Where is the evidence?","paleta":I,"cita":"Pashler et al., PSPI, 2008"},{"achado":"went looking"}),
C("lista","makes a difference.",{"cabecalho":"A PROPER TEST","itens":["Sort people by style","Teach in their style, or another","Does the match help?"],"tamanho":58,"paleta":I},{"item0":"Sort people","item1":"Teach some","item2":"see if the match"}),
C("livro","didn't support the idea.",{"titulo_pagina":"Learning styles","capitulo":"WHAT THE TEST NEEDED","diagrama":"estilos","rotulos":["","",""],"legenda_figura":"Visual · Auditory · Hands-on","figura":"THE CLAIM","carimbo":"Not supported","paleta":I},{"carimbo":"mostly didn't"}),
C("cena_personagem","more than podcasts.",{"acao":"sair","cenario":"escritorio","roupa":"#7a3c3c","faixa":"#3a1c1c","barba":False,"paleta":I,"balao":"I just like diagrams"},{"balao":"People do have"}),
C("frase","remember more.",{"texto":"Preference is real. The benefit isn't.","destaque":"isn't","marcador":"riscar","paleta":I},{"destaque":"isn't"},trans="corte"),
C("pergunta","what does?",{"rotulo":"so why?","texto":"If it isn't your style... what does matter?","paleta":A}),
# ---- parte 4: testes ----
C("titulo","while you're doing it.",{"antes":"part four","titulo":"The testing effect","sub":"uncomfortable, and it works","paleta":A}),
C("estudo","short passages of prose.",{"rotulo":"THE EXPERIMENT","ano":"2006","autores":"Henry Roediger & Jeffrey Karpicke","revista":"Psychological Science","achado":"Reread it, or test yourself?","paleta":A,"cita":"Roediger & Karpicke, Psychological Science, 2006"},{"achado":"ran an experiment"}),
C("comparacao","with the page closed.",{"paleta":A,"esq":{"icone":"📖","titulo":"Group A","sub":"read, then read again"},"dir":{"icone":"✍️","titulo":"Group B","sub":"read once, then recall"}},{"direita":"The other group"}),
C("barras","The text was fresh.",{"cabecalho":"AFTER 5 MINUTES","itens":[{"nome":"Reread","valor":81,"cor":"azul","rotulo_valor":"a bit better"},{"nome":"Tested","valor":75,"rotulo_valor":"a bit worse"}],"nota":"no surprise","paleta":A},{"barra0":"the rereaders","barra1":"No surprise"}),
C("barras","about forty-two.",{"cabecalho":"AFTER ONE WEEK","itens":[{"nome":"Tested","valor":56,"cor":"azul","rotulo_valor":"56%"},{"nome":"Reread","valor":42,"rotulo_valor":"42%"}],"nota":"Roediger & Karpicke, 2006","paleta":A},{"barra0":"fifty-six","barra1":"forty-two"},climax=True),
C("cena_personagem","clearly ahead.",{"acao":"pensar","cenario":"cafe","roupa":"#3d6b4f","faixa":"#1f3a2a","barba":False,"oculos":True,"paleta":A,"balao":"Harder now, better later","expr":"sorriso"},{"balao":"struggled more"}),
C("frase","retrieval practice.",{"texto":"The testing effect. Retrieval practice.","destaque":"Retrieval","marcador":"sublinhar","paleta":A},{"destaque":"retrieval practice"}),
C("cerebro","make the path to it stronger.",{"rotulo":"every recall strengthens the path","lacos":2,"paleta":A},{"fechar":"make the path"}),
C("comparacao","the road back to it.",{"paleta":A,"esq":{"icone":"👁️","titulo":"Reading","sub":"puts it in front of you"},"dir":{"icone":"🛣️","titulo":"Recalling","sub":"builds the road back"}},{"direita":"Recalling builds"}),
C("frase","best ways to learn it.",{"texto":"A test isn't just a check. It's how you learn.","destaque":"learn","marcador":"circulo","paleta":A},{"destaque":"best ways"}),
C("pergunta","should you do it?",{"rotulo":"so when?","paleta":A}),
# ---- parte 5: espaçamento ----
C("titulo","slowly flattens?",{"antes":"part five","titulo":"Spacing","sub":"back to the curve","paleta":A}),
C("grafico_linha","even flatter.",{"titulo":"Review just as it slips","serie":[[0,100],[1,45],[1.01,100],[3,70],[3.01,100],[7,85],[7.01,100],[14,92]],"x":[0,14,7],"y":[0,100,25],"y_rotulo":"{v}%","x_rotulo":"day {v}","destaque":"Each curve falls slower","fonte":"illustration","cor":"#7cc4ff","duracao_linha":6,"fonte_rotulo":"","sem_legenda":True,"paleta":A},{"linha":"Now imagine","destaque":"even flatter"}),
C("comparacao","Very different result.",{"paleta":A,"esq":{"icone":"🌙","titulo":"Cramming","sub":"5 times, one evening"},"dir":{"icone":"📆","titulo":"Spacing","sub":"5 times, over weeks"}},{"direita":"you study it five"}),
C("meta","again and again.",{"cabecalho":"CEPEDA ET AL., 2006 · HUNDREDS OF EXPERIMENTS","linhas":[{"nome":"Spaced practice","valor":0.45,"resultado":"better","dispersao_centro":90},{"nome":"Massed (cramming)","valor":-0.2,"resultado":"worse","dispersao_centro":-60}],"zero":"no difference","paleta":A,"cita":"Cepeda et al., Psychological Bulletin, 2006"},{"resumo0":"Spreading practice","resumo1":"again and again"}),
C("pergunta","the gaps be?",{"rotulo":"so how long?","paleta":A}),
C("estudo","up to a year later.",{"rotulo":"THE EXPERIMENT","ano":"2008","autores":"Nicholas Cepeda and colleagues","revista":"Psychological Science","achado":"1,350+ people, tested up to a year later.","paleta":A,"cita":"Cepeda et al., Psychological Science, 2008"},{"achado":"thirteen hundred"}),
C("tarefas","three weeks to a month.",{"cabecalho":"WHEN TO REVIEW","itens":[{"icone":"📝","nome":"Test in a week → review after 1-2 days","termina":True},{"icone":"🗓️","nome":"Need it in a year → after ~3-4 weeks","termina":True}],"paleta":A},{"interromper":99}),
C("frase","before reviewing it.",{"texto":"Keep it longer? Wait longer before you review.","destaque":"Wait","marcador":"marca","paleta":A},{"destaque":"wait before"}),
C("cena_personagem","strangest part of this whole story.",{"acao":"chegar","cenario":"nenhum","roupa":"#6b4f8a","faixa":"#2f2346","barba":True,"oculos":True,"paleta":M,"balao":"The strangest part...","holofote":True},{"balao":"Which brings us"}),
C("pergunta","when you forget?",{"rotulo":"so why?","texto":"Why would waiting help? Isn't that when you forget?","paleta":M}),
# ---- parte 6: virada ----
C("frase","that's the point.",{"texto":"Yes. And that's the point.","destaque":"point","rotulo":"the twist","paleta":E},{"destaque":"the point"}),
C("estudo","Elizabeth Bjork.",{"rotulo":"THE THEORY","ano":"1992","autores":"Robert & Elizabeth Bjork","revista":"A new theory of disuse","achado":"Every memory has two strengths.","paleta":E,"cita":"Bjork & Bjork, 1992"},{"achado":"spent decades"}),
C("barras","how deeply it is stored.",{"cabecalho":"TWO STRENGTHS","itens":[{"nome":"Easy to reach now","valor":2,"cor":"azul","rotulo_valor":"retrieval"},{"nome":"Deeply stored","valor":1.4,"rotulo_valor":"storage"}],"nota":"Bjork & Bjork","paleta":E},{"barra0":"how easy","barra1":"how deeply"}),
C("frase","strengthens it.",{"texto":"The harder it is to reach, the more recalling it strengthens it.","destaque":"harder","marcador":"sublinhar","paleta":E},{"destaque":"the harder"},climax=True),
C("comparacao","builds the memory.",{"paleta":E,"esq":{"icone":"😌","titulo":"Easy recall","sub":"5 minutes later: almost nothing gained"},"dir":{"icone":"⛏️","titulo":"Dig for it","sub":"a week later: memory built"}},{"direita":"When you have to dig"}),
C("frase","lasts longer.",{"texto":"Desirable difficulties.","destaque":"Desirable","marcador":"circulo","paleta":E},{"destaque":"desirable"}),
C("frase","gives practice its power.",{"texto":"A little forgetting gives practice its power.","destaque":"forgetting","paleta":E},{"destaque":"A little forgetting"}),
C("grafico_linha","when to come back.",{"titulo":"Not a picture of loss · a map","serie":[[0,100],[0.014,58],[0.042,44],[0.375,36],[1,34],[2,28],[6,25]],"x":[0,6,1],"y":[0,100,25],"y_rotulo":"{v}%","destaque":"Come back here","marca":{"x":1,"rotulo":"review"},"fonte":"Ebbinghaus, 1885","cor":"#ffd27a","duracao_linha":3,"fonte_rotulo":"Source:","sem_legenda":True,"paleta":E},{"linha":"The cliff","destaque":"a map"}),
# ---- prática ----
C("lista","then in a few weeks.",{"cabecalho":"TRY THIS","itens":["Close the book, write what you remember","Turn notes into questions","Tomorrow · in a few days · in a few weeks"],"tamanho":54,"paleta":K},{"item0":"Close the book","item1":"Turn your notes","item2":"Come back"}),
C("cena_personagem","the learning happening.",{"acao":"explicar","cenario":"quarto","roupa":"#4f7a6b","faixa":"#244a3c","barba":False,"paleta":K,"balao":"Hard = learning","expr":"sorriso"},{"balao":"when it feels hard"}),
C("frase","basically everyone.",{"texto":"No special learning style needed.","destaque":"everyone","paleta":K},{"destaque":"basically everyone"}),
C("tarefas","It's right here.",{"cabecalho":"NEXT VIDEO","itens":[{"icone":"🧠","nome":"Why your brain won't let go of unfinished things"}],"paleta":K},{"interromper":99}),
C("lista","it'll stay longer.",{"cabecalho":"TOMORROW, WITHOUT LOOKING","itens":["The curve","The testing effect","Why forgetting helps"],"tamanho":58,"paleta":K},{"item0":"Tomorrow","item1":"three ideas","item2":"That's the curve"}),
C("encerramento",None,{"antes":"So Why Do We?","titulo":"Forget a little. Then come back.","sub":"I'm Brian","paleta":K}),
]
sb={"paleta":"psicologia","fonte":"Mont","musica":"sereno","volume_musica":0.07,
 "destaques":["forgotten","forget","forgetting","Ebbinghaus","savings","fluency","trap","retrieval","spacing","Bjork","desirable"],"cenas":cenas}
json.dump(sb,open('storyboard.json','w'),ensure_ascii=False,indent=1)
print(len(cenas))
