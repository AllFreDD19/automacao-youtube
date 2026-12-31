import json
q=lambda i,ev=None,**k:dict(img=f'arte/{i}.png',**({'ev':ev} if ev else {}),**k)
D=lambda ate,qs,**ev:dict(modelo='desenho',**({'ate':ate} if ate else {}),params=dict(quadros=qs),ev=ev)
C=[D("a battery.",[q('cheia')]),
D("a little.",[q('cheia','r',foco=[.6,.6],zoom=1.45),q('gasta','f',impacto=True)],r='resist a temptation',f='force yourself'),
D("you give in.",[q('vazia',impacto=True)]),
D("in the evening.",[q('gasta',foco=[.45,.35],zoom=1.5),q('vazia','n',foco=[.5,.5],zoom=1.5)],n='In books'),
D("it strongly.",[q('cheia',foco=[.4,.35],zoom=1.6)]),
D("repeat it carefully?",[q('zero',foco=[.5,.35],zoom=1.4)]),
D("in advance.",[q('cientistas',par=.05),q('cientistas','p',foco=[.4,.6],zoom=1.6)],p='using a protocol'),
D("people took part.",[q('cientistas',foco=[.65,.5],zoom=1.4)]),
D(None,[q('zero'),q('surpresa','z',impacto=True)],z='close to zero')]
json.dump(dict(paleta='sombra',fonte='Mont',trilha=[dict(faixa='psico/Decisions')],musica_presente=True,ganho_sfx=-5,destaques=['battery','zero'],cenas=C),open('storyboard.json','w'),indent=1)
