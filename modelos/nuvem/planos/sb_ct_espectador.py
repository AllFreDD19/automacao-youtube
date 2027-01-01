"""Short em cartoon do vídeo 6. Rodar de dentro de projetos/psico-espectador-ct"""
import json
q=lambda i,ev=None,**k:dict(img=f'arte/{i}.png',**({'ev':ev} if ev else {}),**k)
D=lambda ate,qs,seg=False,**ev:dict(modelo='desenho',**({'ate':ate} if ate else {}),**({'segurar':'exato'} if seg else {}),params=dict(quadros=qs),ev=ev)
C=[D("nobody moves.",[q('sala',impacto=True),q('sala','n',foco=[.5,.55],zoom=1.5)],n='nobody'),
D("of the wall.",[q('todos'),q('sala','s',foco=[.5,.25],zoom=1.6,impacto=True)],s='And smoke'),
D("must be nothing.",[q('olha'),q('calmo','c'),q('olha','n',foco=[.35,.4],zoom=1.5)],c='He looks calm',n='So it must'),
D("third one looks calm.",[q('calmo'),q('calmo','t',foco=[.7,.5],zoom=1.5)],t='because the'),
D("on the inside.",[q('calmo',foco=[.75,.5],zoom=1.8),q('grito','s',impacto=True)],seg=True,s="He's screaming"),
D("with smoke.",[q('fumaca'),q('sala','n',foco=[.5,.4],zoom=1.3)],n='In nineteen'),
D("went for help.",[q('sozinho',impacto=True),q('sozinho','t',foco=[.5,.4],zoom=1.5)],t='three out of'),
D("one in ten did.",[q('olha',foco=[.5,.45],zoom=1.2),q('fumaca','o',impacto=True)],o='only one'),
D("kept writing.",[q('fumaca',foco=[.3,.5],zoom=1.5),q('fumaca','k',foco=[.7,.5],zoom=1.5)],k='and kept'),
D("to panic first.",[q('todos'),q('grito','p',foco=[.5,.35],zoom=1.3)],p='to panic'),
D("looks calm.",[q('sala',foco=[.4,.5],zoom=1.3),q('todos','e')],e='everyone looks'),
D(None,[q('todos',foco=[.5,.45],zoom=1.5,impacto=True)])]
json.dump(dict(paleta='sombra',fonte='Mont',trilha=[dict(faixa='psico/Spy Glass')],musica_presente=True,ganho_sfx=-5,destaques=['smoke','nobody','calm','screaming','panic','alone'],cenas=C),open('storyboard.json','w'),indent=1)
