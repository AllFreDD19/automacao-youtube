// QUADRINHO (2026-12-30, dono: "mantém os elementos daquele estilo, com objetos e textos aparecendo, adaptados para a HQ"):
// as cenas do motor antigo (número, barras, objetos, pergunta, planeta, mar) redesenhadas em tinta, retícula e luz de HQ.
// Peças em comum vêm de arte.js (window.HQ). Tudo é função do tempo.
//  hq_globo   planeta desenhado que GIRA (textura_hq.py): num, numtxt; ev.num, ev.pontos
//  hq_mar     navio em ondas de verdade (camadas): img (céu), navio, onda; ev.afunda = raio cai e o navio vai a pique
//  hq_objetos quadros coloridos que batem na página, cada um com um objeto: itens [{img, txt}]; ev.item0..
//  hq_ano     número que rola até o valor com raios girando: numero, de, antes, sub; ev.sub
//  hq_barras  barras de tinta que esticam e assentam: itens [{valor, num, nome, cor}]; ev.barra0..; fonte
//  hq_pergunta letras + "?" gigante com ondas, desenho ao lado: img, texto; ev.pergunta
//  hq_trilha  desenho + caminho tracejado até uma bandeira: img, pontos [[x,y]..], de, ate; ev.trilha, ev.bandeira
(()=>{
const {quadro1,onoma,caixa,img,mom}=window.HQ;
const VS=`attribute vec2 a;varying vec2 v;void main(){v=vec2(a.x*.5+.5,.5-a.y*.5);gl_Position=vec4(a,0.,1.);}`;
const RUIDO=`float h(vec2 p){return fract(sin(dot(p,vec2(127.1,311.7)))*43758.5453);}
float n(vec2 p){vec2 i=floor(p),f=fract(p);f=f*f*(3.-2.*f);return mix(mix(h(i),h(i+vec2(1,0)),f.x),mix(h(i+vec2(0,1)),h(i+vec2(1,1)),f.x),f.y);}
float fb(vec2 p){return .5*n(p)+.27*n(p*2.03+3.1)+.15*n(p*4.1+7.7)+.08*n(p*8.3);}
float pontos(vec2 px,float cel,float a,float cob){vec2 q=mat2(cos(a),-sin(a),sin(a),cos(a))*px/cel;float d=length(fract(q)-.5);float r=sqrt(clamp(cob,0.,1.))*.72;return smoothstep(r+.07,r-.07,d);}`;
function shader(el,fs,css){let R=null;const real=()=>R||(R=shader0(el,fs,css,cv)),cv=H('canvas',css||'position:absolute;left:0;top:0;width:1920px;height:1080px',null,el);return {tex(...a){real().tex(...a)},pinta(o){real().pinta(o)}}} // o contexto só nasce quando a cena aparece (limite do navegador)
function shader0(el,fs,css,cv){cv=cv||H('canvas',css||'position:absolute;left:0;top:0;width:1920px;height:1080px',null,el);cv.width=1920;cv.height=1080;
  const g=cv.getContext('webgl',{preserveDrawingBuffer:true,premultipliedAlpha:false}),sh=(t,s)=>{const o=g.createShader(t);g.shaderSource(o,s);g.compileShader(o);if(!g.getShaderParameter(o,g.COMPILE_STATUS))throw g.getShaderInfoLog(o);return o};
  const pr=g.createProgram();g.attachShader(pr,sh(g.VERTEX_SHADER,VS));g.attachShader(pr,sh(g.FRAGMENT_SHADER,'precision highp float;varying vec2 v;'+RUIDO+fs));g.linkProgram(pr);g.useProgram(pr);
  g.bindBuffer(g.ARRAY_BUFFER,g.createBuffer());g.bufferData(g.ARRAY_BUFFER,new Float32Array([-1,-1,3,-1,-1,3]),g.STATIC_DRAW);const l=g.getAttribLocation(pr,'a');g.enableVertexAttribArray(l);g.vertexAttribPointer(l,2,g.FLOAT,false,0,0);
  return {tex(i,im,nome){g.activeTexture(g.TEXTURE0+i);g.bindTexture(g.TEXTURE_2D,g.createTexture());g.texImage2D(g.TEXTURE_2D,0,g.RGB,g.RGB,g.UNSIGNED_BYTE,im);
      for(const q of [g.TEXTURE_WRAP_S,g.TEXTURE_WRAP_T])g.texParameteri(g.TEXTURE_2D,q,g.CLAMP_TO_EDGE);g.texParameteri(g.TEXTURE_2D,g.TEXTURE_MIN_FILTER,g.LINEAR);g.uniform1i(g.getUniformLocation(pr,nome),i)},
    pinta(o){g.viewport(0,0,1920,1080);for(const q in o){const x=o[q],u=g.getUniformLocation(pr,q);Array.isArray(x)?g['uniform'+x.length+'f'](u,...x):g.uniform1f(u,x)}g.drawArrays(g.TRIANGLES,0,3)}}}

window.HQ.shader=shader;
MODELOS.hq_globo=(el,p,ev,dur)=>{document.body.classList.add('hq');
  const T=img(p.textura_hq||'../../biblioteca/globo/hq.png',el),N=img('../../biblioteca/globo/noite.jpg',el);
  const s=shader(el,`uniform sampler2D T,N;uniform float t,lon,lat,R,gente;uniform vec2 c;
  void main(){vec2 px=v*vec2(1920.,1080.);vec2 q=px-c;float r=length(q);
    // espaço pintado: nebulosa em 4 tons chapados, estrelas de respingo de tinta
    float nb=fb(px/420.+vec2(t*.012,0.));float k=floor(smoothstep(.38,.72,nb)*4.)/4.;vec3 col=mix(vec3(.012,.016,.035),vec3(.03,.2,.24),k*.75);
    col=mix(col,vec3(.42,.12,.05),floor(smoothstep(.5,.8,fb(px/500.+9.))*3.)/3.*.55);col*=1.-.5*pontos(px,13.,.5,.5-k*.5);
    vec2 ce=floor(px/46.),f=fract(px/46.)-.5;float e=h(ce+3.);float br=smoothstep(.09,.03,length(f-(vec2(h(ce),h(ce+9.))-.5)*.7)/(.4+e));col+=step(.86,e)*br*(.6+.4*sin(t*3.+e*90.));
    // raios de ação saindo de trás do planeta
    float an=atan(q.y,q.x);float ra=smoothstep(.62,.7,n(vec2(an*16.,floor(t*8.)*.7)))*smoothstep(R*1.02,R*1.25,r)*smoothstep(R*2.4,R*1.3,r);col+=ra*vec3(.5,.22,.06);
    float hal=exp(-max(0.,r-R)/60.);col+=hal*vec3(1.,.42,.1)*smoothstep(-.9,1.,dot(normalize(q),normalize(vec2(-.7,-.6))))*.95;
    if(r<R+7.){vec3 P=vec3(q.x,-q.y,0.)/R;P.z=sqrt(max(0.,1.-dot(P.xy,P.xy)));float cl=cos(lat),sl=sin(lat);vec3 W=vec3(P.x,P.y*cl+P.z*sl,-P.y*sl+P.z*cl);
      float la=asin(clamp(W.y,-1.,1.)),lo=atan(W.x,W.z);vec2 uv=vec2(fract(lo/6.2831853+.5+lon),.5-la/3.1415927);
      vec3 X=texture2D(T,uv).rgb;float tinta=X.b,terra=X.g,tom=X.r;
      float d=dot(P,normalize(vec3(-.68,.5,.55)))+(fb(P.xy*9.)-.45)*.1;float l=d>.62?1.:d>.3?.8:d>.04?.52:.17; // luz em 4 faixas (tinta, não gradiente)
      vec3 mar=mix(vec3(.02,.2,.27),vec3(.06,.52,.58),l)+tom*vec3(.5,.7,.7);
      vec3 ter=tom>.85?vec3(1.,.95,.84):tom>.6?vec3(1.,.72,.26):tom>.4?vec3(.93,.52,.16):tom>.2?vec3(.62,.44,.13):vec3(.3,.36,.13);
      vec3 co=mix(mar,ter,smoothstep(.4,.6,terra))*mix(.13,1.15,l);co=mix(co,vec3(.012,.012,.02),smoothstep(.12,.6,tinta));
      // sombra: hachura que segue a esfera + retícula na passagem
      float ha=abs(fract((P.x*.8-P.y)*24./(.45+P.z*.7))-.5);co*=1.-.8*smoothstep(.3,.16,ha)*smoothstep(.34,.0,d);co*=1.-.55*pontos(px,9.,.5,smoothstep(.55,.1,d));
      // nuvens recortadas, com a sombra embaixo
      vec2 nu=vec2(lo*1.7-t*.05,la*3.4);float a=fb(nu*1.8+vec2(fb(nu*1.3)*1.4,0.)),b=fb(nu*1.8+vec2(fb(nu*1.3)*1.4,0.)+vec2(.03,.075));
      float nv=smoothstep(.575,.585,a);co*=1.-.6*smoothstep(.575,.585,b)*(1.-nv);co=mix(co,vec3(1.,.95,.86)*mix(.16,1.,l),nv);co=mix(co,vec3(.01),nv*smoothstep(.603,.59,a)*.85);
      // cidades acesas: brilham mais quando ela fala das pessoas
      float ci=smoothstep(.2,.5,texture2D(N,uv).r)*(1.-nv);co+=ci*vec3(1.,.62,.18)*(gente*(.75+.35*sin(t*7.+lo*60.+la*40.))*1.5+(1.-l)*.7);
      float fr=pow(1.-P.z,3.);co+=fr*mix(vec3(.0,.5,.55),vec3(1.4,.6,.15),step(.1,d))*.8;
      col=mix(co,vec3(.008),smoothstep(R-7.,R-4.,r)*smoothstep(R+7.,R+5.,r));}
    gl_FragColor=vec4(col,1.);}`);
  let ok=false;const on=p.num?onoma(el,{txt:p.num,x:p.x!=null?p.x:90,y:p.y!=null?p.y:330,tam:p.tam||330,rot:-6,som:'impact-heavy-firm'},p.id*10):null,cx=p.numtxt?caixa(el,p.numtxt,p.x!=null?p.x+20:110,p.y!=null?p.y+350:690,84,p.id+'g'):null,tn=ev.num!=null?ev.num:.5;
  const fl=H('div','position:absolute;inset:0;background:#fff4d8;opacity:0;pointer-events:none',null,el);
  return t=>{if(!ok){s.tex(0,T,'T');s.tex(1,N,'N');ok=true}const e=k(t,-.1,1.1,'expo'),te=ev.pontos!=null?ev.pontos:tn+.6,sh=t>tn?Math.exp(-(t-tn)*8)*16:0;
    s.pinta({t,lon:((p.lon||-40)+(p.vel||14)*t)/360,lat:(p.lat||16)*Math.PI/180,R:mix(330,p.raio||470,e)*(1+.05*t/dur),c:[mix(960,p.cx||1330,k(t,.0,.9,'inout'))+Math.sin(t*95)*sh,560+Math.cos(t*83)*sh],gente:k(t,te,te+.5)});
    if(on)on(t,tn);if(cx)cx(t,te);op(fl,.5*(t>=tn?1-k(t,tn,tn+.14):0));SOM('gl'+p.id,'whoosh-slow-soft',-4,.05)}};

function chuva(el,W,Hh,n0,id){const s=S('svg',{viewBox:`0 0 ${W} ${Hh}`,style:'position:absolute;left:0;top:0;width:1920px;height:1080px;pointer-events:none'},el),a=S('path',{stroke:'#0a0f14','stroke-width':7,'stroke-linecap':'round',opacity:.55},s),b=S('path',{stroke:'#dff6f2','stroke-width':3,'stroke-linecap':'round',opacity:.75},s);
  return t=>{let d=['',''];for(let i=0;i<n0;i++){const v=2100+rnd(i+id)*900,L=70+rnd(i*3)*90,y=(rnd(i*7+id)*1500+t*v)%1500-200,x=(rnd(i*5+id)*2500-y*.42-100);d[i%2]+=`M${x.toFixed(0)},${y.toFixed(0)}l${(-L*.42).toFixed(0)},${L.toFixed(0)}`}a.setAttribute('d',d[0]);b.setAttribute('d',d[1])}}

MODELOS.hq_mar=(el,p,ev,dur)=>{document.body.classList.add('hq');el.style.background='#04090c';
  const mundo=H('div','position:absolute;inset:0;transform-origin:50% 60%',null,el),ceu=quadro1(mundo,Object.assign({foco:[.5,.35],zoom:1.12},p),1920,1080,p.id*7,0);
  const faixa=(alt,y,filtro)=>{const lar=alt*p.razao_onda,g=H('div',`position:absolute;left:0;top:${y}px;height:${alt}px;width:${lar*4}px;filter:${filtro};will-change:transform`,null,mundo);
    for(let i=0;i<4;i++)H('img',`position:absolute;left:${i*(lar-2)}px;top:0;width:${lar}px;height:${alt}px;transform:scaleX(${i%2?-1:1})`,null,g).src=p.onda;
    H('div',`position:absolute;left:0;top:${alt-3}px;width:100%;height:600px;background:#041318`,null,g);return {g,lar}};
  const f1=faixa(430,560,'brightness(.4) saturate(.8)'),f2=faixa(520,610,'brightness(.62)');
  const nav=H('img',`position:absolute;left:0;top:0;width:${p.larg_navio||820}px;transform-origin:50% 78%`,null,mundo);nav.src=p.navio;
  const f3=faixa(620,690,'brightness(.95)');const ch=chuva(el,1920,1080,90,p.id);
  const rs=S('svg',{viewBox:'0 0 1920 1080',style:'position:absolute;left:0;top:0;width:1920px;height:1080px;overflow:visible'},el),raio=S('path',{fill:'none',stroke:'#0a0a0a','stroke-width':34,'stroke-linejoin':'miter'},rs),raio2=S('path',{fill:'none',stroke:'#fff3c0','stroke-width':15,'stroke-linejoin':'miter'},rs);
  let dr='M1290,-30',x=1290;for(let i=1;i<9;i++){x+=(i%2?-1:1)*(50+rnd(i)*90)-22;dr+=`L${x.toFixed(0)},${i*62}`}raio.setAttribute('d',dr);raio2.setAttribute('d',dr);
  const fl=H('div','position:absolute;inset:0;background:#fff4d8;opacity:0;pointer-events:none',null,el),ta=ev.afunda!=null?ev.afunda:dur*.7,on=p.onom?onoma(el,Object.assign({x:90,y:120,tam:270,som:'impact-heavy-hard'},p.onom),p.id*10):null;
  return t=>{const u=k(t,ta+.1,ta+2.7,'inout'),o=t*1.35;ceu(t,{par:[.02*Math.sin(t*.5),0],zoom:1+.05*t/dur,fx:{tp:t,amb:t>=ta&&t<ta+.5?mix(2.2,1,k(t,ta,ta+.5)):.95,luz:0,lp:[.5,.3],raio:.6,sombra:-2,faisca:0,raios:0,brasa:0,vento:0,expo:0,lcor:[1,.8,.5]}});
    const pf=(f,v,h,fa)=>{f.g.style.transform=`translate(${(-(t*v+fa*300)%(f.lar*2-4)).toFixed(1)}px,${(Math.sin(o+fa)*h).toFixed(1)}px)`};pf(f1,60,14,0);pf(f2,130,26,1.3);pf(f3,-210,0,2.4);f3.g.style.transform=`translate(${(-f3.lar+(t*210)%(f3.lar)*.9).toFixed(1)}px,${(Math.sin(o+2.4)*38-60*u).toFixed(1)}px)`;
    const rot=Math.sin(o+.5)*7-4+u*38;nav.style.transform=`translate(${(960-(p.larg_navio||820)/2+40*Math.sin(t*.8)+u*60).toFixed(1)}px,${(70+Math.sin(o+1.1)*34+u*640).toFixed(1)}px) rotate(${rot.toFixed(2)}deg)`;
    const v=t-ta,sh=v>0?Math.exp(-v*4)*20:0;mundo.style.transform=`translate(${(Math.sin(t*91)*sh).toFixed(1)}px,${(Math.cos(t*79)*sh).toFixed(1)}px) rotate(${(Math.sin(o*.6)*1.6).toFixed(2)}deg) scale(${(1.07+.04*t/dur).toFixed(4)})`;
    ch(t);op(rs,v>=0&&v<.34&&!(v>.12&&v<.17)?1:0);op(fl,v>=0?.85*(1-k(v,0,.12))+.4*(v>.17?1-k(v,.17,.3):0):0);if(on)on(t,ta+.06);
    SOM('mr'+p.id,'amb-mar',4,.1);if(v>=0){SOM('mt'+p.id,'cinematic-thunder-big',-2,ta);SOM('ms'+p.id,'props-splash',0,ta+1.1)}}};

const CORES=[['#f2b21c','#a8480c'],['#c8322a','#4a0a12'],['#1c8a8c','#07323c'],['#7b3fa0','#271040']];
MODELOS.hq_objetos=(el,p,ev,dur)=>{document.body.classList.add('hq');el.style.background='#07080c'; // quadros em diagonal que ocupam a tela toda e batem um a um
  const I=p.itens,n0=I.length,inc=90,W=(1920+inc)/n0,mundo=H('div','position:absolute;inset:0;transform-origin:50% 50%',null,el);
  H('div','position:absolute;inset:-60px;background:radial-gradient(circle,#26345e 0 5px,transparent 6px) 0 0/22px 22px,linear-gradient(160deg,#141b33,#0a0d18)',null,mundo);
  const Q=I.map((o,i)=>{const x0=i*W-inc/2,c=CORES[(o.cor!=null?o.cor:i)%4],te=ev['item'+i]!=null?ev['item'+i]:.3+i*.8,g=14;
    const pts=[[x0+inc+g,-40],[x0+W+inc-g,-40],[x0+W-g,1120],[x0+g,1120]],b=H('div','position:absolute;inset:0',null,mundo),cl=`polygon(${pts.map(q=>q[0]+'px '+q[1]+'px').join(',')})`;
    const d=H('div',`position:absolute;inset:-40px -80px;clip-path:none`,null,b);const m=H('div',`position:absolute;inset:0;clip-path:${cl};background:radial-gradient(circle at ${x0+W/2+inc/2}px 430px,${c[0]},${c[1]} 620px)`,null,b);d.remove();
    const cx0=x0+W/2+inc/2,r=S('svg',{viewBox:'0 0 1920 1080',style:'position:absolute;left:0;top:0;width:1920px;height:1080px'},m),rg=S('g',{fill:'#0a0a0a',opacity:.2},r);
    for(let j=0;j<18;j++){const a=j*Math.PI/9,w=.075;S('path',{d:`M0,0L${1500*Math.cos(a-w)},${1500*Math.sin(a-w)}L${1500*Math.cos(a+w)},${1500*Math.sin(a+w)}Z`},rg)}
    H('div',`position:absolute;inset:0;background:radial-gradient(circle,rgba(0,0,0,.55) 0 4px,transparent 5px) 0 0/19px 19px;-webkit-mask-image:linear-gradient(transparent 35%,#000)`,null,m);
    const im=H('img',`position:absolute;left:${cx0-W*.46}px;top:${470-W*.46}px;width:${W*.92}px;height:${W*.92}px;object-fit:contain;filter:drop-shadow(16px 20px 0 rgba(0,0,0,.55))`,null,m);im.src=o.img;
    const bo=S('svg',{viewBox:'0 0 1920 1080',style:'position:absolute;left:0;top:0;width:1920px;height:1080px;overflow:visible'},b);S('polygon',{points:pts.map(q=>q.join(',')).join(' '),fill:'none',stroke:'#f4ead0','stroke-width':10},bo);
    const cx=caixa(b,o.txt,0,0,o.tam||74,p.id+'o'+i),lb=b.lastChild;lb.style.left=(x0+W/2+24)+'px';lb.style.top='745px';lb.style.marginLeft='0';
    const fl=H('div',`position:absolute;inset:0;background:#fff4d8;clip-path:${cl}`,null,b);return {b,rg,cx0,im,te,cx,lb,fl,x0}});
  return t=>{let sh=0,at=-1;Q.forEach((q,i)=>{const u=t-q.te;if(u>=0)at=i;op(q.b,u>=-.02?1:0);if(u<-.02)return;const e=k(u,-.02,.24,'back');q.b.style.transform=`translate(0,${((1-e)*(i%2?900:-900)).toFixed(1)}px)`;
      const w=k(u,.1,.42,'back');q.im.style.transform=`translateY(${(Math.sin(t*2.2+i)*10).toFixed(1)}px) scale(${mix(1.9,1,w).toFixed(3)}) rotate(${(mix(-22,0,w)+Math.sin(t*1.7+i*2)*3).toFixed(2)}deg)`;op(q.im,k(u,.08,.16));
      q.rg.setAttribute('transform',`translate(${q.cx0} 470) rotate(${(t*9*(i%2?-1:1)).toFixed(2)})`);q.lb.style.marginLeft=-(q.lb.offsetWidth/2)+'px';q.cx(t,q.te+.22);op(q.fl,.8*(1-k(u,.0,.16)));
      sh+=u>0?Math.exp(-(Math.max(0,u-.12))*11)*15*(u>.12?1:0):0;SOM(`ob${p.id}_${i}`,'impact-medium-firm',-1,q.te+.12);if(I[i].som)SOM(`oc${p.id}_${i}`,I[i].som,0,q.te+.3)});
    Q.forEach((q,i)=>{q.b.style.filter=i===at?'':'brightness(.62) saturate(.8)'});
    mundo.style.transform=`translate(${(Math.sin(t*93)*sh).toFixed(1)}px,${(Math.cos(t*81)*sh).toFixed(1)}px) scale(${(1.02+.035*t/dur).toFixed(4)})`}};

function fundoTinta(el,id,c1,c2,cx,cy){ // raios de HQ girando + retícula que respira
  el.style.background=c2;H('div',`position:absolute;inset:0;background:radial-gradient(circle at ${cx}px ${cy}px,${c1},${c2} 75%)`,null,el);
  const s=S('svg',{viewBox:'0 0 1920 1080',style:'position:absolute;left:0;top:0;width:1920px;height:1080px'},el),g=S('g',{fill:'#05070c',opacity:.34},s);
  for(let j=0;j<22;j++){const a=j*Math.PI/11,w=.05+rnd(j+id)*.045;S('path',{d:`M0,0L${2300*Math.cos(a-w)},${2300*Math.sin(a-w)}L${2300*Math.cos(a+w)},${2300*Math.sin(a+w)}Z`},g)}
  const r=H('div',`position:absolute;inset:-40px;background:radial-gradient(circle,rgba(0,0,0,.62) 0 6px,transparent 7px) 0 0/24px 24px;-webkit-mask-image:radial-gradient(circle at ${cx+40}px ${cy+40}px,transparent 18%,#000 80%)`,null,el);
  return t=>{g.setAttribute('transform',`translate(${cx} ${cy}) rotate(${(t*5).toFixed(2)}) scale(${(1+.02*Math.sin(t*3)).toFixed(3)})`);r.style.transform=`translate(${(t*7%24).toFixed(1)}px,${(-t*4%24).toFixed(1)}px)`}}
function estrela(pai,cx,cy,r1,r2,n0,cor,id){const s=S('svg',{viewBox:'0 0 1920 1080',style:'position:absolute;left:0;top:0;width:1920px;height:1080px;overflow:visible'},pai),mk=(f,dx)=>S('polygon',{fill:f,points:[...Array(n0*2)].map((_,i)=>{const a=i*Math.PI/n0,r=i%2?r2*(.9+rnd(i+id)*.2):r1*(.82+rnd(i*3+id)*.36);return (r*Math.cos(a)).toFixed(0)+','+(r*.72*Math.sin(a)).toFixed(0)}).join(' '),stroke:'#0a0a0a','stroke-width':12,'stroke-linejoin':'round'},s);
  const b=mk('#0a0a0a'),a=mk(cor);return (t,te)=>{const e=k(t,te,te+.3,'back');op(s,t>=te?1:0);const tf=`rotate(${(Math.sin(t*1.1)*3).toFixed(2)}) scale(${(e*(1+.018*Math.sin(t*5))).toFixed(3)})`;a.setAttribute('transform',`translate(${cx} ${cy}) ${tf}`);b.setAttribute('transform',`translate(${cx+20} ${cy+24}) ${tf}`)}}

MODELOS.hq_ano=(el,p,ev,dur)=>{document.body.classList.add('hq'); // cada algarismo rola na sua janela e trava com pancada
  const bg=fundoTinta(el,p.id,p.c1||'#0f6a70',p.c2||'#04161c',960,500),es=estrela(el,960,500,860,560,15,p.cor||'#c8322a',p.id),D0=String(p.numero),tam=p.tam||430,lw=tam*.5;
  const cx=p.antes?caixa(el,p.antes,0,120,70,p.id+'a'):null,cb=cx?el.lastChild:null,sb=p.sub?caixa(el,p.sub,0,775,70,p.id+'s','#f6ecd0'):null,sbb=sb?el.lastChild:null;
  const b=H('div',`position:absolute;left:${960-D0.length*lw/2}px;top:${500-tam/2}px;height:${tam}px;width:${D0.length*lw}px;transform-origin:50% 50%`,null,el),t0=ev.numero!=null?ev.numero-.75:.15;
  const ds=[...D0].map((c,i)=>{const j=H('div',`position:absolute;left:${i*lw-30}px;top:-20px;width:${lw+60}px;height:${tam+50}px;overflow:hidden;-webkit-mask-image:linear-gradient(transparent 0,#000 13%,#000 87%,transparent)`,null,b),g=H('div',`position:absolute;left:0;top:0;width:100%`,null,j),s0=+(String(p.de||'').padStart(D0.length,'0')[i]||0),N=(+c-s0+10)%10+10*i;
    for(let q=0;q<=N;q++)H('div',`height:${tam+50}px;line-height:${tam+50}px;text-align:center;font-family:Bangers;font-size:${tam}px;color:#ffd21f;-webkit-text-stroke:${tam*.075}px #0a0a0a;paint-order:stroke fill`,String((s0+q)%10),g);return {g,j,N,fim:t0+.75+i*.13}});
  return t=>{bg(t);es(t,.02);let sh=0;ds.forEach((d,i)=>{const u=k(t,t0,d.fim,'inout'),v=t-d.fim;d.g.style.transform=`translateY(${(-(d.N*u)*(tam+50)).toFixed(1)}px)`;d.j.style.transform=`rotate(${(Math.sin(i*2.1)*3).toFixed(1)}deg) scale(${v>0?(1+.14*Math.exp(-v*9)*Math.cos(v*18)).toFixed(3):1})`;if(v>=0){sh+=Math.exp(-v*10)*9;SOM(`an${p.id}_${i}`,'impact-light-hard',-2,d.fim)}});
    b.style.transform=`translate(${(Math.sin(t*95)*sh).toFixed(1)}px,${(Math.cos(t*83)*sh).toFixed(1)}px) rotate(-3deg) scale(${(1+.05*t/dur).toFixed(4)})`;
    if(cx){cb.style.left=(960-cb.offsetWidth/2-330)+'px';cx(t,.12)}if(sb){sbb.style.left=(960-sbb.offsetWidth/2+120)+'px';sb(t,ev.sub!=null?ev.sub:dur*.55)}}};

MODELOS.hq_barras=(el,p,ev,dur)=>{document.body.classList.add('hq');const bg=fundoTinta(el,p.id,p.c1||'#23305a',p.c2||'#070a16',960,820),I=p.itens,mx=Math.max(...I.map(o=>o.valor)),nb0=I.length,W=nb0>4?210:nb0>3?250:330,G=nb0>4?120:nb0>3?170:300,x0=960-(I.length*W+(I.length-1)*G)/2,base=812,alt=p.altura||440;
  const ch=S('svg',{viewBox:'0 0 1920 1080',style:'position:absolute;left:0;top:0;width:1920px;height:1080px;overflow:visible'},el);
  const df=S('defs',{},ch),pt=S('pattern',{id:'rt'+p.id,width:18,height:18,patternUnits:'userSpaceOnUse',patternTransform:'rotate(30)'},df);S('circle',{cx:9,cy:9,r:5.2,fill:'#0a0a0a',opacity:.5},pt);
  const it=I.map((o,i)=>{const x=x0+i*(W+G),c=CORES[o.cor!=null?o.cor:i],g=S('g',{},ch),som=S('path',{fill:'#0a0a0a',opacity:.75},g),lado=S('path',{fill:c[1],stroke:'#0a0a0a','stroke-width':9,'stroke-linejoin':'round'},g),topo=S('path',{fill:'#fff1c4',stroke:'#0a0a0a','stroke-width':9,'stroke-linejoin':'round'},g),fr=S('path',{fill:c[0],stroke:'#0a0a0a','stroke-width':11,'stroke-linejoin':'round'},g),re=S('path',{fill:`url(#rt${p.id})`},g),lz=S('path',{fill:'#fff',opacity:.35},g),ha=S('path',{stroke:'#0a0a0a','stroke-width':5,'stroke-linecap':'round',fill:'none'},g);
    const te=ev['barra'+i]!=null?ev['barra'+i]:.3+i,on=onoma(el,{txt:o.num,x:0,y:0,tam:o.tam||190,cor:o.cornum||'#ffd21f',rot:-4,som:'impact-heavy-firm'},p.id*20+i),nb=el.lastChild,cx=caixa(el,o.nome,x,base+24,52,p.id+'b'+i,'#f6ecd0'),lb=el.lastChild;return {o,x,te,som,lado,topo,fr,re,lz,ha,on,nb,cx,lb,H:alt*o.valor/mx}});
  S('path',{d:`M120,${base} L1800,${base-4}`,stroke:'#0a0a0a','stroke-width':16,'stroke-linecap':'round'},ch);S('path',{d:`M120,${base-3} L1800,${base-7}`,stroke:'#f4ead0','stroke-width':6,'stroke-linecap':'round'},ch);
  const cb=p.cabecalho?caixa(el,p.cabecalho,p.cabx||1120,90,68,p.id+'h'):null;
  return t=>{bg(t);if(cb)cb(t,.1);let sh=0;it.forEach((q,i)=>{const u=t-q.te,vis=u>=0;[q.som,q.lado,q.topo,q.fr,q.re,q.lz,q.ha].forEach(e=>e.style.display=vis?'':'none');
      if(vis){const m=u<.42?1.09*k(u,0,.42,'inout'):1+.09*Math.exp(-(u-.42)*7)*Math.cos((u-.42)*15),h=Math.max(12,q.H*m),sq=u<.42?1-.12*Math.sin(Math.PI*u/.42):1+.05*Math.exp(-(u-.42)*7)*Math.cos((u-.42)*15+3),w=W*sq,x=q.x+(W-w)/2,y=base-h,d=54;
        q.fr.setAttribute('d',`M${x},${base}V${y}H${x+w}V${base}Z`);q.re.setAttribute('d',`M${x+w*.45},${base}L${x+w*.8},${y}H${x+w}V${base}Z`);q.lz.setAttribute('d',`M${x+20},${base-10}V${y+18}H${x+46}V${base-10}Z`);
        q.lado.setAttribute('d',`M${x+w},${base}V${y}l${d},${-d*.7}V${base-d*.7}Z`);q.topo.setAttribute('d',`M${x},${y}l${d},${-d*.7}H${x+w+d}L${x+w},${y}Z`);q.som.setAttribute('d',`M${x+w+d},${base-d*.7}L${x+w+d+150},${base}H${x+20}Z`);
        let hd='';for(let j=0;j*34<h-60;j++)hd+=`M${x+w-14},${base-20-j*34}l${-(46+rnd(j+i*9)*70)},${-20}`;q.ha.setAttribute('d',hd);const tn=q.te+.4;q.nb.style.left=(x+w/2+26-q.nb.offsetWidth/2)+'px';q.nb.style.top=(y-d-(q.o.tam||190)*1.02)+'px';q.on(t,tn);if(t>=tn)sh+=Math.exp(-(t-tn)*9)*12;SOM(`bs${p.id}_${i}`,'whoosh-fast-medium',-3,q.te)}else q.on(-1,0);
      q.lb.style.left=(q.x+W/2+20-q.lb.offsetWidth/2)+'px';q.cx(t,Math.max(.1,q.te-.15))});
    ch.style.transform=`translate(${(Math.sin(t*95)*sh).toFixed(1)}px,${(Math.cos(t*83)*sh).toFixed(1)}px)`}};

MODELOS.hq_pergunta=(el,p,ev,dur)=>{document.body.classList.add('hq');const f=quadro1(el,Object.assign({foco:[.5,.42],zoom:1.06},p),1920,1080,p.id*7,0),te=ev.pergunta!=null?ev.pergunta:.4,cx=p.x||560,cy=p.y||470;
  const s=S('svg',{viewBox:'0 0 1920 1080',style:'position:absolute;left:0;top:0;width:1920px;height:1080px;overflow:visible'},el),on=[0,1,2,3].map(()=>S('path',{fill:'none',stroke:'#19b3b0','stroke-width':9,'stroke-linejoin':'round'},s));
  const zig=(r,f0)=>{let d='';for(let i=0;i<28;i++){const a=i*Math.PI/14+f0,q=r*(i%2?1:.9);d+=(i?'L':'M')+(cx+q*Math.cos(a)).toFixed(0)+','+(cy+q*Math.sin(a)*.86).toFixed(0)}return d+'Z'};
  const q=onoma(el,{txt:'?',x:cx-165,y:cy-330,tam:640,rot:6,som:'impact-heavy-firm'},p.id*10),L=(p.texto||'').split('|').map((x,i)=>onoma(el,{txt:x,x:(p.tx||120)+i*(p.recuo||0),y:(p.ty||690)+i*150,tam:p.tam||170,cor:'#fff',rot:-4,som:'impact-medium-firm'},p.id*10+1+i));
  return t=>{f(t,{par:[.03*(t/dur-.5),0],zoom:1+.07*t/dur,fx:{tp:t,amb:mix(.55,1,k(t,te,te+.12)),luz:.5+.12*Math.sin(t*3),lp:[.78,.0],raio:.6,sombra:-2,faisca:.7,raios:.3,brasa:0,vento:0,expo:0,lcor:[1,.72,.38]}});
    on.forEach((o,i)=>{const w=((t*.55+i/4)%1);o.setAttribute('d',zig(230+w*420,t*.15+i));op(o,(1-w)*.75*k(t,te,te+.2));o.setAttribute('stroke-width',(16*(1-w)+2).toFixed(1))});q(t,te);L.forEach((l,i)=>l(t,(ev.texto!=null?ev.texto:te-.35)+i*.25))}};

MODELOS.hq_trilha=(el,p,ev,dur)=>{document.body.classList.add('hq');const mu=H('div','position:absolute;inset:0',null,el),f=quadro1(mu,Object.assign({foco:[.5,.45],zoom:1.02},p),1920,1080,p.id*7,0);
  const s=S('svg',{viewBox:'0 0 1920 1080',style:'position:absolute;left:0;top:0;width:1920px;height:1080px;overflow:visible'},mu),P0=p.pontos;let d=`M${P0[0]}`;for(let i=1;i<P0.length;i++){const a=P0[i-1],b=P0[i];d+=` Q${(a[0]+b[0])/2+(i%2?46:-46)},${(a[1]+b[1])/2} ${b}`}
  const mk=(c,w)=>S('path',{d,fill:'none',stroke:c,'stroke-width':w,'stroke-linecap':'round','stroke-dasharray':'2 40'},s),m=S('mask',{id:'tm'+p.id},S('defs',{},s)),mp=S('path',{d,fill:'none',stroke:'#fff','stroke-width':60},m),g0=mk('#0a0a0a',26),g1=mk('#ffd21f',15);[g0,g1].forEach(g=>g.setAttribute('mask',`url(#tm${p.id})`));const tq=tracar(mp),F=P0[P0.length-1];
  const bd=S('g',{},s);S('path',{d:'M0,0V-150',stroke:'#0a0a0a','stroke-width':16,'stroke-linecap':'round'},bd);S('path',{d:'M0,0V-150',stroke:'#f4ead0','stroke-width':6},bd);const pn=S('path',{fill:'#c8322a',stroke:'#0a0a0a','stroke-width':8,'stroke-linejoin':'round'},bd);
  const ca=p.de?caixa(el,p.de,p.dex||90,p.dey||790,64,p.id+'d'):null,cb=p.ate?caixa(el,p.ate,p.atex||F[0]+130,p.atey||F[1]-150,64,p.id+'e','#f6ecd0'):null,on=p.onom?onoma(el,p.onom,p.id*10):null,neve=[...Array(70)].map((_,i)=>S('circle',{r:2+rnd(i)*6,fill:'#fff',stroke:'#0a0a0a','stroke-width':1.5,opacity:.85},s));
  const t1=ev.trilha!=null?ev.trilha:.4,t2=ev.bandeira!=null?ev.bandeira:dur*.6;
  return t=>{f(t,{par:[.05*(t/dur-.5),-.03*(t/dur-.5)],zoom:1+.1*t/dur,fx:{tp:t,amb:1,luz:.15,lp:[.9,.2],raio:.7,sombra:-2,faisca:0,raios:.25,brasa:0,vento:0,expo:0,lcor:[1,.7,.35]}});mu.style.transform=`scale(${(1+.03*t/dur).toFixed(4)})`;
    tq(k(t,t1,t2,'inout'));if(t>=t1)SOM('tr'+p.id,'writing-marker-tick',2,t1);const e=k(t,t2,t2+.3,'back');op(bd,t>=t2?1:0);bd.setAttribute('transform',`translate(${F}) scale(${(e*(p.tam_bandeira||1.15)).toFixed(3)})`);const w=Math.sin(t*7)*12;pn.setAttribute('d',`M4,-148 Q50,${-168+w} 104,${-142-w} L98,${-86-w} Q50,${-108+w} 4,-88Z`);
    if(t>=t2)SOM('tb'+p.id,'impact-light-hard',0,t2);if(ca)ca(t,.15);if(cb)cb(t,t2+.12);if(on)on(t,p.onom.ev!=null?mom(p.onom.ev,ev):t2);SOM('tv'+p.id,'amb-vento',2,.05);
    neve.forEach((c,i)=>{const v=260+rnd(i*3)*420;c.setAttribute('cx',((rnd(i*7)*2200-t*v*1.1)%2200+2200)%2200-100);c.setAttribute('cy',(rnd(i*5)*1200+t*v*.45)%1200-60)})}};
})();
// ---- transições de quadrinho: fatia (lâmina na diagonal), reticula (pontos de impressão que crescem), tinta (borrão que explode) ----
window.TRANS_HQ={tem:{fatia:1,tinta:1,reticula:1},
  borrao(r,sd){let d='';for(let i=0;i<44;i++){const a=i*Math.PI/22,q=r*(i%2?.72+rnd(i+sd)*.16:.95+rnd(i*3+sd)*.4);d+=(i?'L':'M')+(960+q*Math.cos(a)).toFixed(0)+','+(540+q*Math.sin(a)*.8).toFixed(0)}return d+'Z'},
  entrada(tr,t,ini,i){const r={o:1,tf:'',f:'',clip:'',mask:''};const a=k(t,ini+.08,ini+.46,'inout');r.o=t>=ini+.08?1:0;if(a>=1)return r;
    if(tr==='fatia'){const x=mix(-520,2300,a),e=260;r.clip=i%2?`polygon(-100px -50px,${x+e}px -50px,${x-e}px 1130px,-100px 1130px)`:`polygon(2020px -50px,${1920-x-e}px -50px,${1920-x+e}px 1130px,2020px 1130px)`;r.linha=i%2?`M${x+e},-50 L${x-e},1130`:`M${1920-x-e},-50 L${1920-x+e},1130`}
    else if(tr==='tinta'){const d=this.borrao(1650*Math.pow(a,1.3),i);r.clip=`path('${d}')`;r.linha=d}
    else if(tr==='reticula'){r.mask=`radial-gradient(circle,#000 ${(a*62).toFixed(1)}px,transparent ${(a*62+2).toFixed(1)}px)`}
    return r}};
