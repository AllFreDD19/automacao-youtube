// ARTE (2026-12-29, dono: "tá se prendendo muito a este estilo", quer HQ e cartoon): cenas feitas com DESENHOS (gerados por
// automacao/arte_ia.py) em vez de bonecos geométricos. Cada quadro tem profundidade (paralaxe por pixel), traço vivo (a
// linha treme de leve, ~8x/s, como animação desenhada à mão) e TROCA DE POSE (imagem2 no evento).
//  hq      = página de quadrinhos: a câmera voa de quadro em quadro; cada quadro "bate" na página quando é falado.
//  desenho = tela cheia (cartoon): troca de pose com esmaga-e-estica, câmera de cinema.
// params.quadros: [{img, img2, d, d2 (profundidade, o render cria), x,y,w,h (na página), corte:[[x,y]..] 0..1, foco:[x,y], zoom,
//   LUZ E VENTO (2026-12-30, referência do dono: edit de HQ com clarão): fx:{amb, luz, luzx, luzy, raio, sombra, faisca, raios, brasa, vento} e
//   estouro:'ev'. Cada valor de fx é um número ou uma lista [[momento, valor], ...] (momento = segundos da cena, 'ev' ou 'ev+0.5').
//   ventos:[{c:[x,y], r:[rx,ry], dir:[dx,dy], ancora:0..}] = regiões do desenho que ondulam (cabelo, roupa), em 0..1 da imagem.
//   estouro = a luz cresce ~0,9 s, a tela fica branca no evento e a 2a imagem aparece queimada de luz e assenta.
//   ev:'q0' (quando entra), ev2:'p0' (troca de pose), onom:{txt,x,y,ev,cor,tam,rot}, balao:{txt,x,y,ev,pensa}, linhas:true, impacto}]
(()=>{
const st=document.createElement('style');st.textContent=`@font-face{font-family:Bangers;src:url('../../fontes/Bangers-Regular.ttf')}
@font-face{font-family:Bangers;src:url('../../fontes/Quadrinho-Um.ttf');unicode-range:U+31,U+37}
@font-face{font-family:ComicN;src:url('../../fontes/ComicNeue-Bold.ttf')}
body.hq #leg:not(:empty){left:50%;right:auto;transform:translateX(-50%) rotate(-.6deg);background:#fff3c9;color:#17130c;border:4px solid #0a0a0a;
 padding:8px 26px 10px;font-family:ComicN;font-size:42px;text-shadow:none;box-shadow:7px 7px 0 rgba(0,0,0,.75);white-space:nowrap;bottom:52px}
body.hq #leg b{color:#b3201b}`;document.head.appendChild(st);
const VS=`attribute vec2 a;varying vec2 v;void main(){v=vec2(a.x*.5+.5,.5-a.y*.5);gl_Position=vec4(a,0.,1.);}`;
const VIDA=`uniform vec4 o0,o1,o2,o3;uniform vec4 cab;uniform float asi;
// VIDA (2026-12-30): cab = [x,y,raio,ângulo]; o0..o3 = [x,y,meia-largura,fechado 0..1]
vec2 gira(vec2 u){if(cab.z<=0.)return u;vec2 q=(u-cab.xy)*vec2(asi,1.);float R=cab.z*asi;float w=smoothstep(2.0,.7,length(q)/R);float a=cab.w*w;vec2 piv=vec2(0.,R*1.1);q-=piv;q=mat2(cos(a),-sin(a),sin(a),cos(a))*q;q+=piv;return cab.xy+q/vec2(asi,1.);}
// pálpebra (2027-01-01): cor da pele logo abaixo do olho (média de 10 pontos, sem listras), só na altura do olho (não cobre a sobrancelha)
void palp(sampler2D T,vec2 u,vec4 o,inout vec3 c){
  if(o.z<=0.||o.w<=0.)return;vec2 d=(u-o.xy)*vec2(asi,1.)/(o.z*asi*vec2(1.2,.66));float r=length(d);if(r>1.1)return;float w=smoothstep(1.1,.78,r);
  float yl=mix(-1.1,.5,o.w)-d.x*d.x*.34;vec3 p=vec3(0.);
  for(int i=0;i<5;i++){float x=o.x+o.z*((float(i)-2.)*.3+clamp(d.x,-1.,1.)*.45);p+=texture2D(T,vec2(x,o.y+o.z*asi*.92)).rgb+texture2D(T,vec2(x,o.y+o.z*asi*1.2)).rgb;}
  p*=.1*mix(.78,1.,smoothstep(-.9,.3,d.y));c=mix(c,p,w*smoothstep(.07,-.07,d.y-yl));
  c*=1.-.85*smoothstep(1.02,.85,abs(d.x))*w*smoothstep(.2,.06,abs(d.y-yl));}
`;
const FS=`precision highp float;varying vec2 v;uniform sampler2D A,B,DA,DB;uniform vec2 par,of,sc,px;uniform float m,boil,sd,tom,flash,tp,amb,luz,raio,sombra,faisca,raios,brasa,vento,expo;uniform vec2 lp,ec;uniform vec4 v0,v1,d0,d1;uniform vec3 lcor;
float h(vec2 p){return fract(sin(dot(p,vec2(127.1,311.7))+sd*17.3)*43758.5453);}
float n(vec2 p){vec2 i=floor(p),f=fract(p);f=f*f*(3.-2.*f);return mix(mix(h(i),h(i+vec2(1,0)),f.x),mix(h(i+vec2(0,1)),h(i+vec2(1,1)),f.x),f.y);}
vec3 am(sampler2D T,sampler2D D,vec2 u){ // anda contra a profundidade (3 passos: o que está perto cobre o fundo)
  vec2 q=u;for(int i=0;i<3;i++){q=u-par*(texture2D(D,q).r-.45);}return texture2D(T,clamp(q,.002,.998)).rgb;}
`+VIDA+`float h2(vec2 p){return fract(sin(dot(p,vec2(41.3,289.1)))*45758.5);}
float n2(vec2 p){vec2 i=floor(p),f=fract(p);f=f*f*(3.-2.*f);return mix(mix(h2(i),h2(i+vec2(1,0)),f.x),mix(h2(i+vec2(0,1)),h2(i+vec2(1,1)),f.x),f.y);}
vec2 ond(vec2 u,vec4 e,vec4 d){ // pano/cabelo: onda que corre na direção do vento e cresce longe da raiz
  if(e.z<=0.)return vec2(0.);vec2 q=(u-e.xy)/e.zw;float k=smoothstep(1.,.45,length(q));float a=max(0.,dot(u-e.xy,d.xy)/e.z+d.z);a=min(1.4,a);
  vec2 o=vec2(-d.y,d.x);float f=dot(u,d.xy)*17.-tp*7.5+n2(u*7.)*4.;return k*a*vento*(o*(sin(f)*.011+sin(f*1.9+1.3)*.005)+d.xy*sin(f*.6+tp*1.3)*.007);}
float vulto(vec2 p){float c=length((p-vec2(0.,-.2))*vec2(1.12,.9))-.115;float o=(length((p-vec2(0.,.34))/vec2(.27,.4))-1.)*.27;float k=.05,h3=clamp(.5+.5*(o-c)/k,0.,1.);return mix(o,c,h3)-k*h3*(1.-h3);}
void main(){vec2 w=(vec2(n(v*26.),n(v*26.+9.))-.5)*boil;vec2 u=of+v*sc+w;if(vento>0.)u+=ond(u,v0,d0)+ond(u,v1,d1);
  u=gira(u);
  vec3 c=m<.001?am(A,DA,u):m>.999?am(B,DB,u):mix(am(A,DA,u),am(B,DB,u),m);
  if(o0.w+o1.w+o2.w+o3.w>0.){vec2 q=u;if(m>.5){for(int i=0;i<3;i++)q=u-par*(texture2D(DB,q).r-.45);palp(B,q,o0,c);palp(B,q,o1,c);palp(B,q,o2,c);palp(B,q,o3,c);}
    else{for(int i=0;i<3;i++)q=u-par*(texture2D(DA,q).r-.45);palp(A,q,o0,c);palp(A,q,o1,c);palp(A,q,o2,c);palp(A,q,o3,c);}}
  if(brasa>0.){float q=smoothstep(.12,.45,c.r-c.b)*smoothstep(.18,.5,c.r);c+=c*q*brasa*(1.6+.5*sin(tp*5.+u.x*30.+u.y*17.))*vec3(1.5,.8,.35);}
  float asp=px.x/px.y;
  if(amb<1.||luz>0.){float e=.006;float z=texture2D(DA,u).r;if(m>.5)z=texture2D(DB,u).r;
    vec2 g=m>.5?vec2(texture2D(DB,u+vec2(e,0.)).r-texture2D(DB,u-vec2(e,0.)).r,texture2D(DB,u+vec2(0.,e)).r-texture2D(DB,u-vec2(0.,e)).r)
               :vec2(texture2D(DA,u+vec2(e,0.)).r-texture2D(DA,u-vec2(e,0.)).r,texture2D(DA,u+vec2(0.,e)).r-texture2D(DA,u-vec2(0.,e)).r);
    vec3 N=normalize(vec3(-g*9.,1.)),Lv=vec3((lp-v)*vec2(asp,1.),.38);float dl=length(Lv.xy);float nl=max(0.,dot(N,normalize(Lv)));
    float q=luz*(.35+1.1*nl)*exp(-dl*dl/(raio*raio));
    if(sombra>-1.){vec2 sp=(v-vec2(sombra,.52))*vec2(asp,1.)*.8;q*=mix(.1,1.,smoothstep(-.012,.05,vulto(sp+vec2((z-.5)*.09,0.))));}
    c=c*(amb+q*lcor)+pow(max(c-.35,0.),vec3(1.6))*q*lcor*.7;}
  if(raios>0.){vec2 a=(v-lp)*vec2(asp,1.);float an=atan(a.y,a.x);float q=n2(vec2(an*9.,tp*.35))*.6+n2(vec2(an*23.+4.,tp*.6))*.4;c+=lcor*raios*smoothstep(.45,.95,q)*exp(-length(a)*1.1)*.55;}
  if(faisca>0.)for(int i=0;i<3;i++){float fi=float(i);float es=9.+fi*6.;vec2 a=v*vec2(asp,1.)*es+vec2(tp*(1.7+fi*.6)*d0.x*.9+fi*3.1,tp*(1.+fi*.45));a.x+=sin(tp*1.4+a.y)*.25;vec2 ce=floor(a),f=fract(a)-.5;
    float s1=h2(ce+fi*13.);vec2 o=vec2(h2(ce+7.),h2(ce+3.))-.5;float br=smoothstep(.1,.0,length(f-o*.7))*step(.8,s1);c+=vec3(1.,.55,.16)*br*faisca*(.55+.45*sin(tp*9.+s1*50.))*2.2;}
  if(expo>0.){c*=1.+5.*expo;c=1.-(1.-min(c,1.))*(1.-smoothstep(0.,1.,expo));}
  float l=dot(c,vec3(.3,.59,.11));
  if(tom>0.){vec2 g=mat2(.866,-.5,.5,.866)*(v*px/7.);float r=length(fract(g)-.5);float k=smoothstep(.02,-.02,r-.62*sqrt(max(0.,.42-l)));c*=1.-tom*k*step(.05,l);}
  c=mix(c,vec3(1.,.97,.86),flash);gl_FragColor=vec4(c,1.);}`;
function pintor(cv){ // um contexto WebGL por quadro
  const g=cv.getContext('webgl',{preserveDrawingBuffer:true,antialias:false});
  const sh=(t,s)=>{const o=g.createShader(t);g.shaderSource(o,s);g.compileShader(o);if(!g.getShaderParameter(o,g.COMPILE_STATUS))throw g.getShaderInfoLog(o);return o};
  const pr=g.createProgram();g.attachShader(pr,sh(g.VERTEX_SHADER,VS));g.attachShader(pr,sh(g.FRAGMENT_SHADER,FS));g.linkProgram(pr);g.useProgram(pr);
  g.bindBuffer(g.ARRAY_BUFFER,g.createBuffer());g.bufferData(g.ARRAY_BUFFER,new Float32Array([-1,-1,3,-1,-1,3]),g.STATIC_DRAW);
  g.enableVertexAttribArray(0);g.bindAttribLocation(pr,0,'a');g.vertexAttribPointer(g.getAttribLocation(pr,'a'),2,g.FLOAT,false,0,0);
  const U=n=>g.getUniformLocation(pr,n);
  return {g,tex(i,im,nome){g.activeTexture(g.TEXTURE0+i);g.bindTexture(g.TEXTURE_2D,g.createTexture());g.texImage2D(g.TEXTURE_2D,0,g.RGB,g.RGB,g.UNSIGNED_BYTE,im);
      for(const q of [g.TEXTURE_WRAP_S,g.TEXTURE_WRAP_T])g.texParameteri(g.TEXTURE_2D,q,g.CLAMP_TO_EDGE);
      g.texParameteri(g.TEXTURE_2D,g.TEXTURE_MIN_FILTER,g.LINEAR);g.uniform1i(U(nome),i)},
    pinta(o){g.viewport(0,0,cv.width,cv.height);for(const q in o){const x=o[q];Array.isArray(x)?(x.length==4?g.uniform4f(U(q),...x):x.length==3?g.uniform3f(U(q),...x):g.uniform2f(U(q),x[0],x[1])):g.uniform1f(U(q),x)}g.drawArrays(g.TRIANGLES,0,3)}}}
const img=(src,pai)=>{const i=new Image();i.style.display='none';i.src=src;pai.appendChild(i);return i};
const mom=(m,ev)=>{if(typeof m=='number')return m;const [a,b]=String(m).split('+');return (ev[a]!=null?ev[a]:0)+(+b||0)};
function curva(x,ev,pad){if(x==null)return ()=>pad;if(typeof x=='number')return ()=>x;const L=x.map(a=>[mom(a[0],ev),a[1]]);
  return t=>{if(t<=L[0][0])return L[0][1];for(let i=1;i<L.length;i++)if(t<=L[i][0]){const w=(t-L[i-1][0])/Math.max(.001,L[i][0]-L[i-1][0]);return L[i-1][1]+(L[i][1]-L[i-1][1])*w*w*(3-2*w)}return L[L.length-1][1]}}
function efeitos(q,ev){const f=q.fx||{},C={};for(const [n,p] of [['amb',1],['luz',0],['luzx',.5],['luzy',.1],['raio',.7],['sombra',-2],['faisca',0],['raios',0],['brasa',0],['vento',q.ventos?1:0]])C[n]=curva(f[n],ev,p);
  const V=[0,1].map(i=>{const w=(q.ventos||[])[i];if(!w)return [[0,0,0,0],[-1,0,0,0]];const m=Math.hypot(...w.dir);return [[...w.c,...w.r],[w.dir[0]/m,w.dir[1]/m,w.ancora||0,0]]});
  const te=q.estouro!=null?mom(q.estouro,ev):null;
  return t=>({tp:t,amb:C.amb(t),luz:C.luz(t),lp:[C.luzx(t),C.luzy(t)],raio:C.raio(t),sombra:C.sombra(t),faisca:C.faisca(t),raios:C.raios(t),brasa:C.brasa(t),vento:C.vento(t),lcor:f.cor||[1,.82,.55],
    v0:V[0][0],d0:V[0][1],v1:V[1][0],d1:V[1][1],expo:te==null?0:t<te?Math.pow(Math.max(0,1-(te-t)/.9),2.2):Math.pow(Math.max(0,1-(t-te)/.75),2)})}
const pisca=(t,id)=>{if(window.PISCA!=null)return window.PISCA; /* teste: força a piscada */ let c=0;for(let n=Math.max(0,Math.floor(t/3.1)-1);n<=t/3.1+1;n++){const tb=.7+n*3.1+rnd(n*7+id)*1.9;const u=t-tb;if(u>=0&&u<.27)c=Math.max(c,u<.08?u/.08:u<.14?1:1-(u-.14)/.13);if(rnd(n*3+id)<.25&&u>=.34&&u<.56)c=Math.max(c,u<.42?(u-.34)/.08:1-(u-.42)/.14)}return c};
function vidaU(v,t,id,forca){const f=forca==null?1:forca,O=(v&&v.olhos)||[],r={};for(let i=0;i<4;i++)r['o'+i]=O[i]?[...O[i],pisca(t,id+(i>1?5:0))]:[0,0,0,0];const c=v&&v.cabeca;r.cab=c?[c[0],c[1],c[2],f*(.022*Math.sin(t*.83+id)+.013*Math.sin(t*1.9+id*2.1))]:[0,0,0,0];return r}
function quadro1(pai,q,W,Hh,id,tom){ // desenho vivo de W x Hh; devolve up(t local, estado{par,zoom,troca,flash})
  const cv=H('canvas',`position:absolute;left:0;top:0;width:${W}px;height:${Hh}px`,null,pai);
  const e=Math.min(1,1920/W);cv.width=Math.round(W*e);cv.height=Math.round(Hh*e);
  const A=img(q.img,pai),DA=img(q.d,pai),B=img(q.img2||q.img,pai),DB=img(q.d2||q.d,pai);let P0=null;
  return (t,s)=>{if(!P0){P0=pintor(cv);P0.tex(0,A,'A');P0.tex(1,B,'B');P0.tex(2,DA,'DA');P0.tex(3,DB,'DB')}
    const ai=A.naturalWidth/A.naturalHeight,ap=W/Hh,z=(q.zoom||1.06)*(s.zoom||1);
    const sx=(ap>ai?1:ap/ai)/z,sy=(ap>ai?ai/ap:1)/z,f=q.foco||[.5,.45];
    const ox=Math.max(0,Math.min(1-sx,f[0]-sx/2)),oy=Math.max(0,Math.min(1-sy,f[1]-sy/2));
    const vd=vidaU((s.troca||0)>.5&&q.vida2?q.vida2:q.vida,t,id,q.vida_forca);P0.pinta({asi:ai,...vd,of:[ox,oy],sc:[sx,sy],px:[W,Hh],par:s.par||[0,0],m:s.troca||0,boil:.0016,sd:Math.floor(t*8)%7+id,tom:tom||0,flash:s.flash||0,...(s.fx||{tp:t,amb:1,luz:0,expo:0,vento:0,faisca:0,raios:0,brasa:0})})}}
function onoma(pai,o,id){const b=H('div',`position:absolute;left:${o.x}px;top:${o.y}px;white-space:nowrap;font-family:Bangers;font-size:${o.tam||170}px;line-height:1;
    transform-origin:50% 50%;z-index:6`,null,pai);
  const ls=[...o.txt].map((c,i)=>{const s=H('span',`display:inline-block;color:${o.cor||'#ffd21f'};-webkit-text-stroke:${(o.tam||170)*.1}px #0a0a0a;paint-order:stroke fill;
    filter:drop-shadow(7px 8px 0 ${o.sombra||'#b3201b'})`,c===' '?'&nbsp;':c,b);return s});
  return (t,te)=>{const a=k(t,te,te+.08);op(b,a);if(t>=te)SOM('on'+id,o.som||'impact-medium-hard',0,te);
    // 2026-12-31 (dono: "frases tremendo muito depois de aparecer"): bate, balança UMA vez e PARA; depois só cresce devagar
    const u=Math.max(0,t-te),ba=Math.exp(-u*9)*Math.cos(u*26);b.style.transform=`rotate(${((o.rot||-7)+1.6*ba*(id%2?1:-1)).toFixed(3)}deg) scale(${(1+.022*Math.min(3.2,u)+.02*ba).toFixed(4)})`;
    ls.forEach((l,i)=>{const s=mix(2.6,1,k(t,te+i*.035,te+.2+i*.035,'back'));op(l,t>=te+i*.035?1:0);l.style.transform=`translateY(${Math.sin(i*2.1)*12}px) rotate(${Math.sin(i*1.7)*6}deg) scale(${s.toFixed(3)})`})}}
function balao(pai,o,id){const n=o.larg||330,tb=o.tam||46,mx=Math.max(8,Math.floor(n*.8/(tb*.53))),ls=[''];o.txt.split(' ').forEach(w=>{const u=ls.length-1;if(ls[u]&&(ls[u]+' '+w).length>mx)ls.push(w);else ls[u]+=(ls[u]?' ':'')+w}); // texto comprido quebra em linhas e o balão cresce (antes vazava)
  const m=Math.max(o.alt||150,ls.length*tb*1.15+(ls.length>1?115:60));const s=S('svg',{viewBox:`0 0 ${n+80} ${m+110}`,style:`position:absolute;left:${o.x}px;top:${o.y}px;width:${n+80}px;height:${m+110}px;overflow:visible;z-index:7`},pai);
  const cx=n/2+40,cy=m/2+20,d=o.rabo||[-60,90];
  if(o.pensa){S('ellipse',{cx:cx+d[0]*.7,cy:cy+m/2+22,rx:17,ry:13,fill:'#fff',stroke:'#0a0a0a','stroke-width':5},s);S('ellipse',{cx:cx+d[0],cy:cy+m/2+52,rx:9,ry:7,fill:'#fff',stroke:'#0a0a0a','stroke-width':5},s)}
  const p=`M${cx-n/2},${cy} C${cx-n/2},${cy-m*.62} ${cx+n/2},${cy-m*.62} ${cx+n/2},${cy} C${cx+n/2},${cy+m*.5} ${cx+n*.15},${cy+m*.5} ${cx+18},${cy+m*.42}`+(o.pensa?'':` L${cx+d[0]},${cy+m/2+d[1]*.6}`)+` L${cx-24},${cy+m*.42} C${cx-n*.3},${cy+m*.48} ${cx-n/2},${cy+m*.4} ${cx-n/2},${cy}Z`;
  S('path',{d:p,fill:'#fff',stroke:'#0a0a0a','stroke-width':6,'stroke-linejoin':'round'},s);
  const x=S('text',{x:cx,'text-anchor':'middle','font-family':'ComicN','font-size':tb,fill:'#111'},s);ls.forEach((l,i)=>{S('tspan',{x:cx,y:cy+(ls.length>1?6:16)+(i-(ls.length-1)/2)*tb*1.15},x).textContent=l});
  return (t,te)=>{op(s,k(t,te,te+.06));if(t>=te)SOM('ba'+id,'pop-small-bubble',-2,te);s.style.transformOrigin=`${40+n/2+d[0]}px ${m+60}px`;s.style.transform=`scale(${mix(.2,1,k(t,te,te+.28,'back')).toFixed(3)}) rotate(${Math.sin(t*1.6)*.8}deg)`}}
function linhas(pai,W,Hh,id,c){const s=S('svg',{viewBox:`0 0 ${W} ${Hh}`,style:`position:absolute;left:0;top:0;width:${W}px;height:${Hh}px;z-index:4`},pai);const p=S('path',{fill:'#0a0a0a'},s),R=Math.hypot(W,Hh)*.6;
  return a=>{op(s,a);if(a<=0)return;const f=Math.floor(a*20);let d='';for(let i=0;i<46;i++){const g=(i+rnd(i+f*3+id))*Math.PI*2/46,r=R*(.62+rnd(i*3+f)*.3),w=.012+rnd(i+f)*.02,cx=c[0]*W,cy=c[1]*Hh;
    d+=`M${cx+Math.cos(g)*r},${cy+Math.sin(g)*r} L${cx+Math.cos(g-w)*R*1.9},${cy+Math.sin(g-w)*R*1.9} L${cx+Math.cos(g+w)*R*1.9},${cy+Math.sin(g+w)*R*1.9}Z`}p.setAttribute('d',d)}}
// um quadro completo (desenho + linhas + balão + onomatopeia) dentro da caixa cx
function celula(cx,q,W,Hh,id,ev,ti,tom){
  const des=quadro1(cx,q,W,Hh,id,tom),li=linhas(cx,W,Hh,id,q.foco||[.5,.45]);
  const on=q.onom?onoma(cx,q.onom,id):null,ba=q.balao?balao(cx,q.balao,id):null,t2=q.ev2!=null?ev[q.ev2]:null,FX=q.fx||q.ventos||q.estouro!=null?efeitos(q,ev):null,tes=q.estouro!=null?mom(q.estouro,ev):null,lado=id%2?1:-1;
  return (t,tf)=>{const u=t-ti,v=Math.max(0,Math.min(1,u/Math.max(1.5,tf-ti))),amp=q.par||.03;
    // troca de pose: antecipação (recua), corte em 2 quadros com brilho, passa do ponto e assenta
    let tr2=0,z=1+.05*v+(q.entra?.16*(1-k(u,0,.5,'expo')):0),fl=(q.impacto?.9:.5)*(1-k(u,0,.16)),L=q.linhas?1-k(u,.35,.8):0;
    if(t2!=null){tr2=k(t,t2,t2+.07);const d=t-t2;z*=1-.025*k(t,t2-.18,t2)*(1-tr2)+(d>0?.055*Math.exp(-d*7)*Math.cos(d*16):0);if(d>0){fl=Math.max(fl,.35*(1-k(d,0,.12)));if(q.linhas2)L=Math.max(L,1-k(d,.3,.75));SOM('tp'+id,q.som2||'swish-soft',-3,t2)}}
    if(tes!=null){tr2=t>=tes?1:0;z*=1+.1*k(t,tes-.9,tes,'inout')*(1-tr2)+(tr2?.12*Math.exp(-(t-tes)*2.2):0);if(t>=tes-.9)SOM('es'+id,'riser-1s-strong',-6,tes);if(t>=tes)SOM('eb'+id,q.som_estouro||'cinematic-slam-big',-3,tes)}
    const fx=FX?FX(t):null,vi=document.getElementById('vinheta');if(vi)vi.style.opacity=fx?(1-Math.min(1,fx.expo*1.4))*(q.vinheta2!=null&&tes!=null&&t>=tes?q.vinheta2:1):1; // vinheta2: vinheta depois do estouro (0 em fundo branco)
    des(t,{fx,par:[amp*lado*(v-.5),amp*.35*Math.sin(t*.6+id)],zoom:z,troca:tr2,flash:fl});li(L);
    if(on)on(t,ev[q.onom.ev]!=null?ev[q.onom.ev]:ti+.1);if(ba)ba(t,ev[q.balao.ev]!=null?ev[q.balao.ev]:ti+.5)}}

MODELOS.hq=(el,p,ev,dur)=>{document.body.classList.add('hq');
  el.style.background='#08080c';const pag=H('div','position:absolute;left:0;top:0;transform-origin:0 0',null,el),Q=p.quadros;
  // papel da página: retícula azul-escura e o contorno dos quadros que ainda vão aparecer (a tela nunca fica vazia)
  const X1=Math.max(...Q.map(q=>q.x+q.w)),Y1=Math.max(...Q.map(q=>q.y+q.h));
  H('div',`position:absolute;left:-1200px;top:-900px;width:${X1+2400}px;height:${Y1+1800}px;background:radial-gradient(circle at 50% 50%,#26345e 0 5px,transparent 6px) 0 0/22px 22px,linear-gradient(160deg,#141b33,#0a0d18)`,null,pag);
  Q.forEach(q=>{const c=q.corte||[[0,0],[1,0],[1,1],[0,1]],o=S('svg',{viewBox:`0 0 ${q.w} ${q.h}`,style:`position:absolute;left:${q.x}px;top:${q.y}px;width:${q.w}px;height:${q.h}px;overflow:visible`},pag);
    S('polygon',{points:c.map(c=>c[0]*q.w+','+c[1]*q.h).join(' '),fill:'#0b0f1d',stroke:'#f4ead0','stroke-width':5,'stroke-opacity':.28},o)});
  const T=Q.map((q,i)=>q.ev!=null&&ev[q.ev]!=null?ev[q.ev]:(i?dur*i/Q.length:0));
  const cs=Q.map((q,i)=>{const b=H('div',`position:absolute;left:${q.x}px;top:${q.y}px;width:${q.w}px;height:${q.h}px`,null,pag);
    const pol=(q.corte||[[0,0],[1,0],[1,1],[0,1]]),cl=`polygon(${pol.map(c=>(c[0]*100)+'% '+(c[1]*100)+'%').join(',')})`;
    const cx=H('div',`position:absolute;inset:0;overflow:hidden;clip-path:${cl}`,null,b);
    const mo=S('svg',{viewBox:`0 0 ${q.w} ${q.h}`,style:`position:absolute;left:0;top:0;width:${q.w}px;height:${q.h}px;overflow:visible;z-index:5`},b);
    S('polygon',{points:pol.map(c=>c[0]*q.w+','+c[1]*q.h).join(' '),fill:'none',stroke:'#f4ead0','stroke-width':9,'stroke-linejoin':'miter'},mo);
    const on=q.onom;q=Object.assign({},q);if(on)delete q.onom;
    return {b,q,cel:celula(cx,q,q.w,q.h,(p.id||1)*10+i,ev,T[i],p.tom),ons:[].concat(on||[]).map((o,j)=>[onoma(b,o,(p.id||1)*100+i*10+j),o])}});
  // enquadramento de cada quadro: enche a tela com folga (dá para ver a página em volta)
  const cam=Q.map((q,i)=>{const s=Math.min(1920/(q.w+(q.folga||110)),1080/(q.h+(q.folga||110)));const s2=q.cheio?Math.max(1920/q.w,1080/q.h)*1.02:s;return {x:q.x+q.w/2,y:q.y+q.h/2,s:s2,r:q.rot!=null?q.rot:(i%2?1.2:-1.2)}});
  return t=>{let j=0;while(j<Q.length-1&&T[j+1]<=t+.16)j++;const A=cam[Math.max(0,j-1)],B=cam[j],w=j?k(t,T[j]-.16,T[j]+.3,'back'):1,fim=j<Q.length-1?T[j+1]:dur,v=Math.max(0,(t-T[j])/Math.max(1,fim-T[j]));
    const m=(a,b)=>a+(b-a)*w,s=m(A.s,B.s)*(1+.04*v),dt=t-T[j],sh=dt>0?Math.exp(-dt*9)*(Q[j].impacto?20:9):0,sx=Math.sin(t*95)*sh,sy=Math.cos(t*83)*sh;
    pag.style.transform=`translate(${(960+sx).toFixed(1)}px,${(540+sy).toFixed(1)}px) rotate(${m(A.r,B.r).toFixed(3)}deg) scale(${s.toFixed(4)}) translate(${(-m(A.x,B.x)).toFixed(1)}px,${(-m(A.y,B.y)).toFixed(1)}px)`;
    cs.forEach((c,i)=>{const u=t-T[i];if(u<-.04){c.b.style.display='none';return}c.b.style.display='block';
      const e=k(u,-.04,.2,'expo');c.b.style.transform=`scale(${mix(1.3,1,e).toFixed(3)}) rotate(${(4*(1-e)*(i%2?1:-1)).toFixed(2)}deg)`;op(c.b,k(u,-.04,.05));
      if(Math.abs(i-j)<=1)c.cel(t,i<Q.length-1?T[i+1]:dur);c.ons.forEach(([f,o])=>f(t,o.ev!=null?mom(o.ev,ev):T[i]+.1));
      if(u>=0){SOM(`hq${p.id}_${i}`,Q[i].impacto?'impact-heavy-firm':'foley-paper-touch',Q[i].impacto?-2:0,T[i]);if(i)SOM(`hw${p.id}_${i}`,'whoosh-fast-medium',-7,T[i]-.12)}})}};

MODELOS.desenho=(el,p,ev,dur)=>{ // cartoon em tela cheia: cada quadro troca com corte; a troca de pose estica e assenta
  el.style.background='#05060a';const Q=p.quadros,T=Q.map((q,i)=>q.ev!=null&&ev[q.ev]!=null?ev[q.ev]:(i?dur*i/Q.length:0));
  const cs=Q.map((q,i)=>{const b=H('div','position:absolute;left:0;top:0;width:1920px;height:1080px;overflow:hidden;transform-origin:50% 100%',null,el);return {b,cel:celula(b,Object.assign({entra:true},q),1920,1080,(p.id||1)*10+i,ev,T[i],0)}});
  return t=>{let j=0;while(j<Q.length-1&&T[j+1]<=t)j++;cs.forEach((c,i)=>{if(i!==j){c.b.style.display='none';return}c.b.style.display='block';
      const u=t-T[i],q=Q[i],t2=q.ev2!=null?ev[q.ev2]:null,d=t2!=null?t-t2:-1;let y=1;if(d>-.16&&d<=0)y=1-.03*k(d,-.16,0,'inout');else if(d>0)y=1+.05*Math.exp(-d*8)*Math.cos(d*20);
      const sh=Math.exp(-u*9)*(q.impacto?22:0);c.b.style.transform=`translate(${(Math.sin(t*95)*sh).toFixed(1)}px,${(Math.cos(t*80)*sh).toFixed(1)}px) scale(${(1.04+(1-y)*.6).toFixed(4)},${(1.04*y).toFixed(4)})`;
      c.cel(t,i<Q.length-1?T[i+1]:dur);if(i||p.id>1)SOM(`ds${p.id}_${i}`,q.impacto?'impact-medium-firm':'whoosh-fast-soft',q.impacto?-2:-6,T[i])})}};

// ---- peças de HQ para texto, estudo e dado (2026-12-30: ao lado dos desenhos, as cenas antigas pareciam de outro vídeo) ----
const _n=x=>x.toLowerCase().replace(/[^a-z0-9à-ÿ]/g,'');
function fundoHQ(el,p,dur,forca){ // desenho escurecido e vivo + retícula + raios de impacto
  document.body.classList.add('hq');el.style.background='#07090f';const f=p.img?quadro1(el,Object.assign({foco:p.foco||[.5,.4],zoom:p.zoom||1.12},p),1920,1080,(p.id||1)*7,0):null;
  if(!f)H('div','position:absolute;inset:0;background:radial-gradient(circle at 50% 45%,#23305a,#080b16 75%)',null,el);
  H('div',`position:absolute;inset:0;background:radial-gradient(circle,rgba(0,0,0,.5) 0 3px,transparent 4px) 0 0/15px 15px;opacity:.55`,null,el);
  H('div',`position:absolute;inset:0;background:${p.veu||'linear-gradient(180deg,rgba(4,6,12,.2),rgba(4,6,12,.55))'}`,null,el);const a=forca||.42;
  return t=>{if(f)f(t,{par:[.03*(t/dur-.5),0],zoom:1+.06*t/dur,fx:{tp:t,amb:a,luz:.5,lp:[-.2+1.4*t/dur,.25],raio:.45,sombra:-2,faisca:.3,raios:.12,brasa:0,vento:0,expo:0,lcor:p.cor||[1,.72,.38]}})}}
function caixa(pai,txt,x,y,tam,id,cor){const b=H('div',`position:absolute;left:${x}px;top:${y}px;background:${cor||'#ffd21f'};color:#0b0b0b;border:5px solid #0a0a0a;box-shadow:9px 9px 0 rgba(0,0,0,.8);font-family:Bangers;
  font-size:${tam}px;line-height:1;letter-spacing:.03em;padding:12px 28px 10px;white-space:nowrap;transform-origin:0 50%;z-index:8`,txt,pai);
  return (t,te)=>{op(b,t>=te?1:0);const e=k(t,te,te+.22,'back');b.style.transform=`rotate(-2deg) scale(${mix(1.6,1,e).toFixed(3)})`;if(t>=te)SOM('cx'+id,'foley-paper-touch',0,te)}}
MODELOS.hq_frase=(el,p,ev,dur)=>{ // letras de capa de HQ que batem na tela junto com a fala; destaque em amarelo, maior
  const bg=fundoHQ(el,p,dur),cx=p.rotulo?caixa(el,p.rotulo,120,96,54,p.id):null,Dq=(p.destaque||'').split(/\s+/).map(_n).filter(Boolean),tam=p.tamanho||170;
  const b=H('div',`position:absolute;left:110px;right:110px;top:0;height:${p.legenda?900:1080}px;display:flex;flex-wrap:wrap;align-content:center;justify-content:center;gap:${tam*.04}px ${tam*.2}px;font-family:Bangers;font-size:${tam}px;line-height:1.02;transform:rotate(-3deg);z-index:6`,null,el);
  const F=(p.fala||[]).slice();let ult=.15;const W=p.texto.split(/\s+/).map((w,i)=>{const d=Dq.includes(_n(w)),j=p.sincronizar===false?-1:F.findIndex(f=>_n(f.w)===_n(w));let te;if(j>=0){te=F[j].s;F.splice(0,j+1)}else te=ult+(i?.13:0);ult=te;
    return {te,d,e:H('span',`display:inline-block;color:${d?'#ffd21f':'#fff'};font-size:${d?1.22:1}em;-webkit-text-stroke:${tam*.1}px #0a0a0a;paint-order:stroke fill;filter:drop-shadow(8px 9px 0 ${d?'#b3201b':'#0a0a0a'})`,w,b)}});
  return t=>{bg(t);if(cx)cx(t,.12);let tr=0;W.forEach((w,i)=>{const u=t-w.te;op(w.e,u>=0?1:0);if(u>=0&&w.d)tr=Math.max(tr,Math.exp(-u*14)*9);if(u>=0&&(w.d||i%3===0))SOM(`hf${p.id}_${i}`,w.d?'impact-medium-firm':'foley-paper-touch',w.d?-4:-6,w.te);
      const s=mix(w.d?2.4:1.7,1,k(u,0,.2,'back'))*(1+(w.d?.02*Math.sin(t*3):0));w.e.style.transform=`rotate(${(Math.sin(i*2.3)*2.2).toFixed(2)}deg) scale(${s.toFixed(3)})`});
    b.style.transform=`rotate(-3deg) translate(${(Math.sin(t*95)*tr).toFixed(1)}px,${(Math.cos(t*83)*tr).toFixed(1)}px) scale(${(1+.03*t/dur).toFixed(4)})`}};
MODELOS.hq_ficha=(el,p,ev,dur)=>{ // estudo = folha de dossiê presa com fita, carimbo, ano enorme
  const bg=fundoHQ(el,p,dur,.6),r=p.lado==='esq'?90:930;const f=H('div',`position:absolute;left:${r}px;top:110px;width:900px;min-height:640px;background:radial-gradient(circle,rgba(150,110,50,.16) 0 2px,transparent 3px) 0 0/12px 12px,#f6ecd0;border:7px solid #0a0a0a;
    box-shadow:16px 18px 0 rgba(0,0,0,.75);padding:46px 56px 50px;box-sizing:border-box;color:#15110a;z-index:6`,null,el);
  H('div','position:absolute;left:330px;top:-34px;width:230px;height:62px;background:rgba(255,210,31,.85);transform:rotate(-3deg)',null,f);
  H('div','font-family:Bangers;font-size:46px;color:#b3201b;letter-spacing:.06em',p.rotulo||'THE EXPERIMENT',f);
  const an=H('div','font-family:Bangers;font-size:210px;line-height:.95;transform-origin:0 60%',p.ano||'',f);
  H('div','font-family:ComicN;font-size:45px;line-height:1.18;margin-top:6px',p.autores||'',f);H('div','font-family:ComicN;font-size:34px;line-height:1.2;opacity:.65;margin-top:10px',p.revista||'',f);
  const ac=H('div','display:inline-block;margin-top:30px;background:#15110a;color:#ffd21f;font-family:Bangers;font-size:62px;line-height:1.05;padding:14px 26px 10px;transform-origin:0 50%',p.achado||'',f);const ta=ev.achado!=null?ev.achado:dur*.5;
  return t=>{bg(t);const e=k(t,0,.45,'back');f.style.transform=`translate(${(1-e)*(p.lado==='esq'?-1100:1100)}px,${(Math.sin(t*.9)*4).toFixed(1)}px) rotate(${(mix(14,2,e)+.4*Math.sin(t*.7)).toFixed(2)}deg)`;SOM('fc'+p.id,'foley-paper-touch',2,.1);
    const z=k(t,.45,.65,'back');op(an,t>=.45?1:0);an.style.transform=`scale(${mix(1.8,1,z)})`;if(t>=.45)SOM('fa'+p.id,'impact-medium-firm',-4,.45);const q=k(t,ta,ta+.25,'back');op(ac,t>=ta?1:0);ac.style.transform=`rotate(-1.5deg) scale(${mix(1.5,1,q)})`;if(t>=ta)SOM('fd'+p.id,'impact-light-hard',-3,ta)}};
MODELOS.hq_dado=(el,p,ev,dur)=>{ // fila de N pessoas desenhadas: acendem ou apagam conforme o número. p.cortes = divisões 0..1; p.passos=[{ev,n,num,txt}]
  document.body.classList.add('hq');el.style.background='#05070c';const C=p.cortes||[...Array((p.n||8)+1)].map((_,i)=>i/(p.n||8)),N=C.length-1,pal=H('div','position:absolute;inset:0;transform-origin:50% 70%',null,el),bg=`background:url("${p.img}") 50% ${p.dy||60}%/cover`;
  H('div',`position:absolute;inset:0;${bg};filter:brightness(.16) saturate(.3)`,null,pal);const ps=[...Array(N)].map((_,i)=>H('div',`position:absolute;inset:0;${bg};clip-path:polygon(${C[i]*100}% 0,${C[i+1]*100}% 0,${C[i+1]*100}% 100%,${C[i]*100}% 100%)`,null,pal));
  const S1=p.passos.map((s,i)=>({te:s.ev!=null?mom(s.ev,ev):(i?dur*i/p.passos.length:.1),n:s.n,cx:caixa(el,s.txt,110,70,64,p.id+'_'+i,s.cor),on:s.num?onoma(el,{txt:s.num,x:s.x||110,y:s.y||190,tam:s.tam||230,cor:s.cornum||'#fff',sombra:'#b3201b',rot:-3,som:'impact-heavy-firm'},p.id*50+i):null,e:null}));
  const ordem=p.ordem||[3,4,1,6,0,7,2,5];
  return t=>{const j=Math.max(0,S1.filter(s=>t>=s.te).length-1),n0=j?S1[j-1].n:(p.de||0),n1=S1[j].n,te=S1[j].te;
    ps.forEach((e,i)=>{const o=ordem.indexOf(i),a=o<n0?1:0,b=o<n1?1:0,q=te+.12*Math.min(o,7),w=t<S1[0].te?0:k(t,q,q+.16);op(e,a+(b-a)*w);if(a!==b&&t>=q)SOM(`hd${p.id}_${j}_${i}`,b?'pop-small-bubble':'swish-soft',-5,q)});
    S1.forEach((s,i)=>{const v=i===j&&t>=s.te;if(v){s.cx(t,s.te);if(s.on)s.on(t,s.te+.1)}else{s.cx(-1,0);if(s.on)s.on(-1,0)}});pal.style.transform=`scale(${(1.02+.05*t/dur).toFixed(4)})`}};
window.HQ={VIDA,vidaU,pintor,quadro1,onoma,balao,caixa,img,mom,fundoHQ};
})();
