"""Atalhos para escrever storyboards em HQ (cenas hq_mesa, hq, hq_frase...). Usar de dentro de projetos/<pasta>: from hq_base import *"""
import json,os
def f(n):
    for p in ('arte/'+n,'../psico-zeigarnik/arte/'+n,'../psico-holofote/arte/'+n,'../teste-hq/arte2/'+n,'../teste-hq30/arte/'+n):
        if os.path.exists(p):return p
    FALTA.append(n);return '../teste-hq30/arte/tesoura_rec.png' if '_rec' in n else '../teste-hq/arte2/sala.png'
FALTA=[]
Q=lambda img,x,y,w,h,**k:dict(t='quadro',img=f(img),x=x,y=y,w=w,h=h,**k)
R=lambda img,x,y,alt,**k:dict(t='recorte',img=f(img),x=x,y=y,alt=alt,**({**k,'img2':f(k['img2'])} if 'img2' in k else k))
O=lambda img,x,y,alt,**k:R(img,x,y,alt,obj=True,**k)
def T(txt,x,y,tam,**k): # letra: nunca colada na borda de cima nem em cima da legenda
    return dict(t='letra',txt=txt,x=max(x,85),y=min(max(y,95),max(95,905-int(tam*1.15))),tam=tam,**k)
def X(txt,x,y,**k):
    return dict(t='caixa',txt=txt,x=max(x,70),y=min(max(y,75),885-int(k.get('tam',80)*1.25)),**k)
B=lambda txt,x,y,**k:dict(t='balao',txt=txt,x=x,y=y,**k)
RAIO=lambda x,y,**k:dict(t='energia',x=x,y=y,**{**dict(r0=200,r=800,n=6),**k})
COR=lambda c1,c2,corte,**k:dict(t='cor',c1=c1,c2=c2,corte=corte,**k)
ESQ=[[-60,-60],[1080,-60],[840,1140],[-60,1140]];DIR=[[1110,-60],[1980,-60],[1980,1140],[870,1140]]
def M(ate,cam,ev,trans=None,cita=None,seg=False,**p):return dict(modelo='hq_mesa',camera=False,params=dict(camadas=cam,**p),ev=ev,**({'ate':ate} if ate else {}),**({'trans':trans} if trans else {}),**({'cita':cita} if cita else {}),**({'segurar':True} if seg else {}))
def H(ate,img,ev,trans=None,cita=None,seg=False,**q):
    q=dict(img=f(img),x=0,y=0,w=1920,h=1080,cheio=True,rot=0,**{**dict(foco=[.5,.45],zoom=1.05,par=.06,fx={'amb':1.05,'luz':.25,'faisca':.35}),**q})
    if 'img2' in q:q['img2']=f(q['img2'])
    return dict(modelo='hq',ate=ate,camera=False,params=dict(tom=0,quadros=[q]),ev=ev,**({'trans':trans} if trans else {}),**({'cita':cita} if cita else {}),**({'segurar':True} if seg else {}))
def F(ate,texto,destaque,img,trans=None,seg=False,**p):return dict(modelo='hq_frase',ate=ate,camera=False,params=dict(texto=texto,destaque=destaque,img=f(img),sem_legenda=True,**p),**({'trans':trans} if trans else {}),**({'segurar':True} if seg else {}))
def FI(ate,ano,autores,revista,achado,img,ev,trans='fatia',**p):return dict(modelo='hq_ficha',ate=ate,camera=False,trans=trans,params=dict(rotulo=p.pop('rotulo','THE STUDY'),ano=ano,autores=autores,revista=revista,achado=achado,img=f(img),**p),ev={'achado':ev})
def ANO(ate,n,de,sub,ev,trans='reticula',cita=None,**p):return dict(modelo='hq_ano',ate=ate,camera=False,trans=trans,params=dict(numero=n,de=de,antes='THE YEAR' if 1700<=n<=2100 else 'IN TOTAL',sub=sub,**p),ev=ev,**({'cita':cita} if cita else {}))
on=lambda t,x,y,tam,ev,**k:dict(txt=t,x=max(x,130),y=max(y,120),tam=tam,ev=ev,**k)

FUNDOS=['tinta','raios','janelas','cacos','relevo','reticula','teia','velocidade','espiral','labirinto']
def salvar(C,trilha,destaques,arq='storyboard.json',cenarios=()):
    # fundo da hq_mesa: rodízio entre os cenários desenhados do vídeo e os 10 procedurais; nunca o mesmo dentro de 5 mesas
    L=[];cen=[f(c) for c in cenarios];pr=list(FUNDOS)
    while cen or pr:L+=[x.pop(0) for x in (cen,pr) if x]
    ult=[];j=0
    for c in C:
        if c['modelo']!='hq_mesa':continue
        P=c['params']
        if P.get('fundo') and P['fundo'] not in FUNDOS and '/' not in P['fundo']:P['fundo']=f(P['fundo'])
        while not P.get('fundo'):
            x=L[j%len(L)];j+=1
            if x not in ult[-5:]:P['fundo']=x
        ult.append(P['fundo'])
    json.dump({"paleta":"sombra","fonte":"Mont","trilha":trilha,"musica_presente":True,"ganho_sfx":-5,"destaques":destaques,"cenas":C},open(arq,'w'),indent=1)
    print(len(C),'cenas; imagens que faltam:',sorted(set(FALTA)))
