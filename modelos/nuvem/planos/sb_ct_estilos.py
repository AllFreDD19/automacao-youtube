import json
q=lambda i,ev=None,**k:dict(img=f'arte/{i}.png',**({'ev':ev} if ev else {}),**k)
D=lambda ate,qs,**ev:dict(modelo='desenho',**({'ate':ate} if ate else {}),params=dict(quadros=qs),ev=ev)
C=[D("a learning style.",[q('quiz')]),
D("and touch things.",[q('olhos',impacto=True),q('ouvidos','b',impacto=True),q('maos','c',impacto=True)],b='Some learn best',c='Some need'),
D("learn better.",[q('quiz',foco=[.5,.4],zoom=1.5)]),
D("tested it?",[q('teste',foco=[.5,.35],zoom=1.5)]),
D("the evidence.",[q('teste')]),
D("would need.",[q('teste',foco=[.65,.4],zoom=1.6)]),
D("a difference.",[q('olhos',foco=[.45,.4],zoom=1.4),q('ouvidos','t',foco=[.5,.4],zoom=1.4),q('igual','m')],t='Teach some',m='if the match'),
D("used that design.",[q('teste',foco=[.4,.5],zoom=1.4)]),
D("support the idea.",[q('igual',impacto=True)]),
D(None,[q('igual',foco=[.5,.55],zoom=1.5),q('quiz','r',foco=[.5,.4],zoom=1.3)],r='did not reliably')]
json.dump(dict(paleta='sombra',fonte='Mont',trilha=[dict(faixa='psico/Decisions')],musica_presente=True,ganho_sfx=-5,destaques=['style','tested'],cenas=C),open('storyboard.json','w'),indent=1)
