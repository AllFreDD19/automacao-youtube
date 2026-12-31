import json
q=lambda i,ev=None,**k:dict(img=f'arte/{i}.png',**({'ev':ev} if ev else {}),**k)
D=lambda ate,qs,seg=False,**ev:dict(modelo='desenho',**({'ate':ate} if ate else {}),**({'segurar':'exato'} if seg else {}),params=dict(quadros=qs),ev=ev)
C=[D("Listen.",[q('ladrao'),q('escuta','l',impacto=True)],l='Listen'),
D("Tired.",[q('cama'),q('cama','b',foco=[.5,.4],zoom=1.5)],b='Awake'),
D("Blanket.",[q('escuta',foco=[.5,.45],zoom=1.3),q('cama','b',foco=[.5,.6],zoom=1.7)],b='Blanket'),
D("Nap.",[q('cama',foco=[.6,.35],zoom=1.3)]),
D("did I say?",[q('prova',impacto=True)]),
D("Sleep?",[q('cama',foco=[.5,.6],zoom=1.7),q('album','w'),q('escuta','s',impacto=True)],seg=True,w='Window',s='Sleep'),
D("And sleep?",[q('prova',foco=[.5,.4],zoom=1.4)]),
D("never said it.",[q('choque',impacto=True),q('choque','n',foco=[.5,.4],zoom=1.5)],n='I never'),
D("missing word.",[q('ladrao'),q('ladrao','f',foco=[.55,.4],zoom=1.6)],f='quietly filled'),
D("of the time.",[q('prova'),q('prova','p',foco=[.5,.55],zoom=1.5)],p='fifty-five'),
D(None,[q('album'),q('ladrao','f',foco=[.5,.4],zoom=1.4)],f='did your brain')]
json.dump(dict(paleta='sombra',fonte='Mont',trilha=[dict(faixa='psico/Decisions')],musica_presente=True,ganho_sfx=-5,destaques=['fake','never','sleep','memory'],cenas=C),open('storyboard.json','w'),indent=1)
