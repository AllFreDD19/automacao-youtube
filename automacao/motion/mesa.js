// MESA DE HQ (2026-12-30; técnicas estudadas no vídeo de HQ que o dono mandou, com desenhos, cores e emblema NOSSOS):
//  hq_mesa  um fundo que nunca para (p.fundo: raios, espiral, tinta, reticula, velocidade, labirinto, janelas, relevo, cacos, teia ou um desenho) e, por cima, CAMADAS que
//  entram na hora da fala e se ACUMULAM. O personagem recortado passa por cima da borda do quadro; quadro velho perde a cor.
//  params: tema (chave de TEMAS) , foco [x,y] da câmera, zoom (quanto aproxima), camadas:[
//    {t:'quadro', img, x,y,w,h, ev, de:'baixo|cima|esq|dir|zoom', rot, foco, z, cinza, pb:'ev' (perde a cor), treme, fx}
//    {t:'recorte', img, x,y,alt (altura na tela), ev, de, rot, img2+ev2 (troca com clarão), bate:true (coração), treme, prof (paralaxe)}
//    recorte de coisa (não pessoa): obj:true (flutua em vez de respirar)   {t:'balao', txt,x,y,larg,alt,rabo:[dx,dy],pensa,tam,ev}
//    {t:'cor', c1,c2, corte:[[x,y]..], ev, de}  {t:'letra', txt,x,y,tam,cor,rot,ev}  {t:'caixa', txt,x,y,tam,cor,ev}
//    {t:'energia', x,y,r,n,ev,ate,cor}  descarga elétrica que vaza do quadro para a mesa ]   qualquer uma aceita sai:'ev', para:'dir'
(()=>{
const {quadro1,onoma,caixa,balao,img,mom,shader,VIDA,vidaU}=window.HQ;
// recorte VIVO: respira, mexe a cabeça, o cabelo balança, pisca, e a luz passeia pelo contorno (tudo por pixel, sem desenho novo)
const VR=`attribute vec2 a;varying vec2 v;void main(){v=vec2(a.x*.5+.5,.5-a.y*.5);gl_Position=vec4(a,0.,1.);}`;
const FR=`precision highp float;varying vec2 v;uniform sampler2D A,B;uniform float m,t,obj,luz,fala;`+VIDA+`
void main(){vec2 u=v;if(obj<.5){float al=smoothstep(1.,.3,u.y);float re=sin(t*1.75);u.y+=.0052*re*al;u.x=.5+(u.x-.5)*(1.-.0065*re*smoothstep(.95,.6,u.y)*smoothstep(.28,.5,u.y));
    u.x+=.0045*sin(t*.72)*al; // o peso passa de um lado para o outro
    if(cab.z>0.){float lo=length((u-cab.xy)*vec2(asi,1.))/(cab.z*asi);float ca=smoothstep(.75,1.25,lo)*smoothstep(2.4,1.3,lo)*smoothstep(cab.y+cab.z*asi*1.9,cab.y,u.y);u.x+=ca*(.0052*sin(t*2.3+u.y*22.)+.003*sin(t*3.7+u.y*37.));u.y+=ca*.0025*sin(t*2.9+u.x*30.);}
    u=gira(u);}
  float cil=0.;vec2 ub=u;
  #define PISCA(o) {vec3 e=olho(ub,o);if(e.y>.001)u.y=mix(u.y,e.x,step(.5,e.y));cil=max(cil,e.z);}
  PISCA(o0) PISCA(o1) PISCA(o2) PISCA(o3)
  u=clamp(u,.001,.999);vec4 c=mix(texture2D(A,u),texture2D(B,u),m);c.rgb*=1.-.86*cil;
  float fx2=smoothstep(.16,.0,abs(v.x*.8+v.y*.35-fract(t*.13+.2)*2.2+.4));c.rgb+=c.rgb*fx2*.32*luz;gl_FragColor=c;}`;
function vivo(pai,c,w,h,id){const cv=H('canvas',`position:absolute;left:0;top:0;width:${w}px;height:${h}px;${c.vira?'transform:scaleX(-1);':''}`,null,pai),A=img(c.img,pai),B=c.img2?img(c.img2,pai):A;let g=null,U;
  return (t,m)=>{if(!g){const e=Math.min(1,A.naturalHeight/h*1.15);cv.width=Math.round(w*e);cv.height=Math.round(h*e);g=cv.getContext('webgl',{preserveDrawingBuffer:true,premultipliedAlpha:true,antialias:false});
      const sh=(k2,s)=>{const o=g.createShader(k2);g.shaderSource(o,s);g.compileShader(o);if(!g.getShaderParameter(o,g.COMPILE_STATUS))throw g.getShaderInfoLog(o);return o},pr=g.createProgram();g.attachShader(pr,sh(g.VERTEX_SHADER,VR));g.attachShader(pr,sh(g.FRAGMENT_SHADER,FR));g.linkProgram(pr);g.useProgram(pr);
      g.bindBuffer(g.ARRAY_BUFFER,g.createBuffer());g.bufferData(g.ARRAY_BUFFER,new Float32Array([-1,-1,3,-1,-1,3]),g.STATIC_DRAW);const l=g.getAttribLocation(pr,'a');g.enableVertexAttribArray(l);g.vertexAttribPointer(l,2,g.FLOAT,false,0,0);U=n=>g.getUniformLocation(pr,n);g.pixelStorei(g.UNPACK_PREMULTIPLY_ALPHA_WEBGL,true);
      [A,B].forEach((im,i)=>{g.activeTexture(g.TEXTURE0+i);g.bindTexture(g.TEXTURE_2D,g.createTexture());g.texImage2D(g.TEXTURE_2D,0,g.RGBA,g.RGBA,g.UNSIGNED_BYTE,im);for(const q of [g.TEXTURE_WRAP_S,g.TEXTURE_WRAP_T])g.texParameteri(g.TEXTURE_2D,q,g.CLAMP_TO_EDGE);g.texParameteri(g.TEXTURE_2D,g.TEXTURE_MIN_FILTER,g.LINEAR);g.uniform1i(U(i?'B':'A'),i)});g.viewport(0,0,cv.width,cv.height)}
    g.clearColor(0,0,0,0);g.clear(g.COLOR_BUFFER_BIT);const vd=vidaU(m>.5&&c.vida2?c.vida2:c.vida,t,id);for(const n in vd)g.uniform4f(U(n),...vd[n]);g.uniform1f(U('asi'),w/h);g.uniform1f(U('m'),m);g.uniform1f(U('t'),t+id);g.uniform1f(U('obj'),c.obj?1:0);g.uniform1f(U('luz'),c.luz==null?1:c.luz);g.drawArrays(g.TRIANGLES,0,3)}}
const TEMAS={padrao:['#0a2c38','#8d2a1f','#c06a1c'],medo:['#1a0f1f','#8e1c22','#c4501a'],frio:['#06222e','#12555f','#3c3f86'],roxo:['#170f33','#5a2478','#b0442f'],calmo:['#06282c','#176a62','#b98a2a']};
const rgb=h=>[1,3,5].map(i=>parseInt(h.substr(i,2),16)/255);
let FILTROS=false;
function filtros(){if(FILTROS)return;FILTROS=true;const s=S('svg',{width:0,height:0,style:'position:absolute'},document.body),d=S('defs',{},s);
  for(const e of ['x','y'])for(const n of [8,16,30,46])S('feGaussianBlur',{stdDeviation:e==='x'?`${n} 0`:`0 ${n}`},S('filter',{id:`b${e}${n}`,x:'-30%',y:'-30%',width:'160%',height:'160%'},d))}
// letra/etiqueta sempre dentro da área segura, contando o zoom da cena e o giro (2026-12-31: várias passavam da borda)
function seguro(b,z,F,rot,g){const e=b.firstElementChild;if(!e||!e.offsetWidth)return false;const r=Math.abs(rot)*Math.PI/180,med=()=>{const w=e.offsetWidth,h=e.offsetHeight;return [(w*Math.cos(r)+h*Math.sin(r))/2*g,(h*Math.cos(r)+w*Math.sin(r))/2*g]};
  const lo=(f,v)=>(v-f*(1-z))/z;let x0=lo(F[0],62),x1=lo(F[0],1850),y0=lo(F[1],36),y1=lo(F[1],1010),[hx,hy]=med();
  if(2*hx>x1-x0){e.style.fontSize=(parseFloat(getComputedStyle(e).fontSize)*(x1-x0)/(2*hx)*.99)+'px';[hx,hy]=med()}
  const cx=e.offsetLeft+e.offsetWidth/2,cy=e.offsetTop+e.offsetHeight/2;e.style.left=(e.offsetLeft+Math.min(x1-hx,Math.max(x0+hx,cx))-cx)+'px';e.style.top=(e.offsetTop+Math.min(y1-hy,Math.max(y0+hy,cy))-cy)+'px';return true}
const DIR={baixo:[0,1,'y'],cima:[0,-1,'y'],esq:[-1,0,'x'],dir:[1,0,'x'],zoom:[0,0,'']};
MODELOS.hq_mesa=(el,p,ev,dur)=>{document.body.classList.add('hq');filtros();const ini=CUR_INI,tm=TEMAS[p.tema||'padrao'];
  // FUNDOS (2026-12-31, dono: "você repetiu o mesmo com o cérebro atrás"): p.fundo = nome da lista ou caminho de um desenho (cenário do vídeo)
  const FN=['cena','raios','espiral','tinta','reticula','velocidade','labirinto','janelas','relevo','cacos','teia'],fu=p.fundo||FN[1+(p.id||0)%10],mo=Math.max(0,FN.indexOf(fu)),T=mo?null:img(fu,el);
  const s=shader(el,`uniform sampler2D T;uniform float t,g,mo,sd;uniform vec3 a,b,c;
  vec2 vor(vec2 p,out float bo){vec2 i=floor(p),f=fract(p);float m1=9.,m2=9.;vec2 id=vec2(0.);for(int y=-1;y<=1;y++)for(int x=-1;x<=1;x++){vec2 o=vec2(float(x),float(y));vec2 q=o+.5+.42*sin(t*.16+6.28*vec2(h(i+o),h(i+o+17.)))-f;float d=dot(q,q);if(d<m1){m2=m1;m1=d;id=i+o;}else if(d<m2)m2=d;}bo=sqrt(m2)-sqrt(m1);return id;}
  mat2 R(float x){return mat2(cos(x),-sin(x),sin(x),cos(x));}
  void main(){vec2 q=(v-.5)*vec2(1.7778,1.),px=v*vec2(1920.,1080.);float mz=smoothstep(.3,.7,n(v*vec2(2.6,1.7)+vec2(t*.07+sd,-t*.05)));vec3 bc=mix(b,c,mz),f=a;q*=R(.04*sin(t*.13+sd));q/=1.+.07*g;
    if(mo<.5){vec2 k=(v-.5)/(1.12+.12*g)+.5+vec2(.022*sin(t*.12+sd),.012*sin(t*.17));vec3 X=texture2D(T,k).rgb;float l=dot(X,vec3(.3,.55,.15));f=mix(X*.72,mix(a,bc*1.25,smoothstep(.03,.75,l)),.45);f*=1.-.22*pontos(px,9.,.5,.6-l);}
    else if(mo<1.5){vec2 w=q-vec2(.35*sin(sd*2.),.2*cos(sd*3.));float an=atan(w.y,w.x)+t*.035,r=length(w),x=fract(an*18./6.2831853);float l=smoothstep(.0,.03,x)*smoothstep(.53,.5,x);f=mix(a*1.05,bc*.62,l*smoothstep(.05,.5,r));f*=1.-.45*pontos(px,16.,.5,r*.75);}
    else if(mo<2.5){vec2 w=q-vec2(.3*sin(sd),.12*cos(sd*2.));float r=length(w),x=fract(log(r+.05)*1.55-atan(w.y,w.x)/6.2831853-t*.075);float l=smoothstep(.0,.05,x)*smoothstep(.55,.5,x);f=mix(a*.9,bc*.6,l*smoothstep(.02,.3,r));f*=1.-.5*smoothstep(.06,.0,abs(x-.55));}
    else if(mo<3.5){vec2 w=q*2.2+vec2(t*.035+sd*3.,0.);float z=fb(w+1.6*vec2(fb(w+t*.03),fb(w*1.3+7.)));float z5=floor(z*7.)/7.;f=mix(a*.8,bc*.95,smoothstep(.25,.75,z5));f*=1.-.75*smoothstep(.10,.0,abs(fract(z*7.)-.03));}
    else if(mo<4.5){float z=.5+.5*sin(q.x*2.6+q.y*3.4+t*.28+sd)*cos(q.y*2.1-t*.17);f=mix(a*1.1,bc*.72,pontos(px,38.,.42,z*.95));f=mix(f,b*.35,.6*pontos(px+19.,38.,.42,(1.-z)*.4));}
    else if(mo<5.5){vec2 w=R(-.42+.5*step(.5,h(vec2(sd,2.))))*q;float l=n(vec2(w.y*26.+sd*9.,w.x*.7-t*.55)),l2=n(vec2(w.y*70.,w.x*1.1-t*1.1));f=mix(a*.9,bc*.7,smoothstep(.5,.75,l));f*=1.-.7*smoothstep(.62,.8,l2);}
    else if(mo<6.5){vec2 w=q*6.5+vec2(t*.05,t*.03)+sd*5.,i=floor(w),u=fract(w);if(h(i)>.5)u.x=1.-u.x;float d=min(abs(length(u)-.5),abs(length(u-1.)-.5));float on=smoothstep(.55,.95,n(i*.35+t*.22));f=mix(a*.85,mix(b*.55,c*1.15,on),smoothstep(.17,.13,d));f*=1.-.7*smoothstep(.035,.0,abs(d-.16));}
    else if(mo<7.5){float pr=floor(q.x*3.4+20.+sd+t*.02),al=.12+.5*h(vec2(pr,sd));vec2 w=vec2(fract(q.x*3.4+20.+sd+t*.02)*6.,(q.y+al)*13.);vec2 i=floor(w),u=fract(w);float pre=step(-al,q.y),li=step(.68,h(i+pr*7.+floor(t*.15+h(i)*9.)*3.));float jan=step(.2,u.x)*step(u.x,.78)*step(.22,u.y)*step(u.y,.8);f=mix(mix(a*1.2,bc*.62,smoothstep(.5,-.5,q.y)),a*.42,pre);f=mix(f,mix(a*.8,c*1.35,li),jan*pre);}
    else if(mo<8.5){float z=fb(q*1.5+vec2(t*.022+sd*2.,sd))*13.+t*.12;float l=abs(fract(z)-.5);f=mix(a*.75,bc*.42,fract(floor(z)*.37));f=mix(f,c*1.05,smoothstep(.09,.04,l));}
    else if(mo<9.5){float bo;vec2 id=vor(q*3.1+sd*4.,bo);float x=h(id);f=mix(a*.8,mix(b,c,step(.6,x))*(.35+.5*h(id+3.)),.85);f+=c*.28*smoothstep(.4,.9,sin(dot(q,vec2(4.,-6.))+x*9.+t*.4));f=mix(f,vec3(.015),smoothstep(.055,.03,bo));f=mix(f,vec3(1.,.9,.7)*.5,smoothstep(.012,.0,abs(bo-.065))*.7);}
    else {float bo,b2;vor(q*2.3+sd*4.,bo);vor(q*5.2+sd*9.,b2);float pu=smoothstep(.55,.95,sin(q.x*3.+q.y*4.-t*1.1+sd)*.5+.5);f=a*(.75+.5*mz);f=mix(f,b*.75,smoothstep(.05,.02,b2)*.55);f=mix(f,mix(bc*.8,c*1.6,pu),smoothstep(.06,.025,bo));}
    f*=.9-.75*dot(v-.5,v-.5);gl_FragColor=vec4(f,1.);}`);
  let ok=false;const mundo=H('div','position:absolute;inset:0;transform-origin:0 0',null,el);
  const L=p.camadas.map((c,i)=>{const te=c.ev!=null?mom(c.ev,ev):.05+i*.12,ts=c.sai!=null?mom(c.sai,ev):1e9,id=p.id*40+i,o={c,te,ts,id};
    if(c.t==='letra'){const b=H('div','position:absolute;inset:0',null,mundo);o.b=b;const f=onoma(b,Object.assign({som:'impact-heavy-firm'},c),id);let sg=false;o.up=t=>{if(!sg)sg=seguro(b,1+(p.zoom!=null?p.zoom:.06),p.foco||[960,540],c.rot!=null?c.rot:-7,1.08);op(b,1-k(t,ts,ts+.15));f(t,te)};return o}
    if(c.t==='caixa'){const b=H('div','position:absolute;inset:0',null,mundo);o.b=b;const f=caixa(b,c.txt,c.x,c.y,c.tam||62,id,c.cor);let sg=false;o.up=t=>{if(!sg)sg=seguro(b,1+(p.zoom!=null?p.zoom:.06),p.foco||[960,540],2,1);op(b,1-k(t,ts,ts+.15));f(t,te)};return o}
    if(c.t==='balao'){const b=H('div','position:absolute;inset:0',null,mundo);o.b=b;const f=balao(b,c,id);o.up=t=>{op(b,t>ts?0:1);f(t,te)};return o}
    if(c.t==='energia'){const v=S('svg',{viewBox:'0 0 1920 1080',style:'position:absolute;left:0;top:0;width:1920px;height:1080px;overflow:visible'},mundo),P=[['#ff5a12',26,.28],['#ff9a2b',11,.8],['#fff6cf',4.5,1]].map(([k2,w,a])=>S('path',{fill:'none',stroke:c.cor&&w>5?c.cor:k2,'stroke-width':w,opacity:a,'stroke-linejoin':'bevel','stroke-linecap':'round'},v));o.b=v;const ta=c.ate!=null?mom(c.ate,ev):1e9;
      o.up=t=>{const on=t>=te&&t<ta;op(v,on?1:0);if(!on)return;SOM('en'+id,'glitch-2',-9,te);const q=Math.floor(t*13);let d='';for(let j=0;j<(c.n||5);j++){if(rnd(q*3+j*7+id)<.22)continue;const an=(j+rnd(j+id)*.6)*Math.PI*2/(c.n||5)+Math.sin(t*.9+j)*.25;let x=c.x+Math.cos(an)*(c.r0||120),y=c.y+Math.sin(an)*(c.r0||120),R=(c.r||620)*(.65+rnd(q+j*5)*.5),m=9;d+=`M${x.toFixed(0)},${y.toFixed(0)}`;
          for(let e=1;e<=m;e++){const r=(c.r0||120)+(R-(c.r0||120))*e/m,z=(rnd(q*11+j*13+e)-.5)*90;d+=`L${(c.x+Math.cos(an)*r-Math.sin(an)*z).toFixed(0)},${(c.y+Math.sin(an)*r+Math.cos(an)*z).toFixed(0)}`}}P.forEach(z=>z.setAttribute('d',d||'M0,0'))};return o}
    const D=DIR[c.de||'baixo'];let W,Hh,cel=null;const b=H('div',`position:absolute;left:0;top:0;transform-origin:50% ${c.t==='recorte'?'85%':'50%'};will-change:transform`,null,mundo);o.b=b;
    if(c.t==='quadro'){W=c.w;Hh=c.h;b.style.width=W+'px';b.style.height=Hh+'px';b.style.left=c.x+'px';b.style.top=c.y+'px';
      H('div',`position:absolute;left:22px;top:26px;width:100%;height:100%;background:rgba(3,5,10,.6)`,null,b);const cx=H('div',`position:absolute;inset:0;overflow:hidden;${c.cinza?'filter:grayscale(1) contrast(1.15)':''}`,null,b);
      cel=quadro1(cx,Object.assign({foco:[.5,.45]},c,{zoom:c.z||1.08}),W,Hh,id,0);o.cx=cx;o.veu=H('div',`position:absolute;inset:0;background:${tm[1]};opacity:0`,null,b);H('div','position:absolute;inset:0;box-sizing:border-box;border:9px solid #f6ecd0;outline:5px solid #0a0a0a',null,b)}
    else if(c.t==='cor'){W=1920;Hh=1080;b.style.width='1920px';b.style.height='1080px';const cl=c.corte.map(q=>q[0]+'px '+q[1]+'px').join(',');const m=H('div',`position:absolute;inset:0;clip-path:polygon(${cl});background:radial-gradient(circle at ${c.cx||960}px ${c.cy||540}px,${c.c1},${c.c2} 900px)`,null,b);
      const v=S('svg',{viewBox:'0 0 1920 1080',style:'position:absolute;left:0;top:0;width:1920px;height:1080px'},m),g=S('g',{fill:'#0a0a0a',opacity:.22},v);for(let j=0;j<18;j++){const a=j*Math.PI/9;S('path',{d:`M0,0L${1900*Math.cos(a-.08)},${1900*Math.sin(a-.08)}L${1900*Math.cos(a+.08)},${1900*Math.sin(a+.08)}Z`},g)}o.raios=g;
      H('div','position:absolute;inset:0;background:radial-gradient(circle,rgba(0,0,0,.5) 0 5px,transparent 6px) 0 0/21px 21px;-webkit-mask-image:linear-gradient(transparent 30%,#000)',null,m);
      S('polygon',{points:c.corte.map(q=>q.join(',')).join(' '),fill:'none',stroke:'#f6ecd0','stroke-width':11},S('svg',{viewBox:'0 0 1920 1080',style:'position:absolute;left:0;top:0;width:1920px;height:1080px;overflow:visible'},b))}
    else{b.style.left=c.x+'px';b.style.top=c.y+'px';b.style.height=c.alt+'px';W=c.larg||c.alt*(c.asp||.8);Hh=c.alt;b.style.width=W+'px';o.viv=vivo(b,c,W,Hh,id)}
    const fora=D[2]==='x'?(D[0]>0?1920-c.x+120:-(c.x+(W||900)+300)):D[2]==='y'?(D[1]>0?1080-(c.y||0)+120:-((c.y||0)+Hh+120)):0,t2=c.ev2!=null?mom(c.ev2,ev):null,tp=c.pb!=null?mom(c.pb,ev):null;
    o.up=t=>{const u=t-te;if(u<0||t>ts+.45){b.style.display='none';return}b.style.display='block';const du=c.lento||.36,e=k(u,0,du,'expo'),a=D[2]?1:k(u,0,.08);let x=0,y=0,z=1,r=(c.rot||0),f='';
      // chega com rastro, passa do ponto e assenta
      const ps=u>du*.55?Math.exp(-(u-du*.55)*9)*Math.sin((u-du*.55)*17):0;if(D[2]==='x')x=fora*(1-e)-D[0]*34*ps;else if(D[2]==='y')y=fora*(1-e)-D[1]*34*ps;else z=mix(1.75,1,k(u,0,.26,'back'));r+=(1-e)*(id%2?7:-7)+ps*1.6;
      const vel=(1-e)*Math.abs(fora||0);if(vel>50&&D[2]){const n0=vel>700?46:vel>380?30:vel>170?16:8;f=`url(#b${D[2]}${n0})`}
      if(t>ts){const s2=k(t,ts,ts+.32,'in'),Q=DIR[c.para||c.de||'baixo'];x+=Q[0]*2100*s2;y+=Q[1]*1300*s2;if(s2>.12&&Q[2])f=`url(#b${Q[2]}30)`;SOM('ms'+id,'whoosh-fast-medium',-5,ts)}
      if(c.t==='recorte'){r+=Math.sin(t*1.25+id)*.55;z*=1+.007*Math.sin(t*2.1+id)}
      if(t2!=null){const d=t-t2;z*=1-.03*k(d,-.18,0)*(d<0?1:0)+(d>0?.06*Math.exp(-d*7)*Math.cos(d*16):0)}if(c.obj&&!c.bate){y+=Math.sin(t*1.15+id)*9;r+=Math.sin(t*.8+id*1.7)*2.2}if(c.gira)r+=c.gira*(1-Math.exp(-u*2.2))-c.gira;
      if(c.bate){const h=(t*1.75)%1,q=Math.exp(-h*9)+.7*Math.exp(-Math.max(0,h-.24)*10)*(h>.24?1:0);z*=1+.13*q;const n0=Math.floor(t*1.75);if(h<.06)SOM(`bt${id}_${n0}`,'boom-hit-soft',1,n0/1.75)}
      if(c.treme){x+=Math.sin(t*61+id)*c.treme;y+=Math.cos(t*53)*c.treme*.7;r+=Math.sin(t*47)*c.treme*.07}
      const pf=(c.prof||0)*(t/dur-.5);x+=pf*90;y+=pf*-14;b.style.transform=`translate(${x.toFixed(1)}px,${y.toFixed(1)}px) rotate(${r.toFixed(3)}deg) scale(${z.toFixed(4)})`;b.style.filter=f;op(b,a);
      if(cel){let fx=Object.assign({tp:t,amb:1,luz:0,lp:[.5,.1],raio:.7,sombra:-2,faisca:0,raios:0,brasa:0,vento:0,expo:0,lcor:[1,.75,.4]},c.fx);cel(t,{par:[.045*(u/Math.max(2,dur)-.4),.012*Math.sin(t*.6)],zoom:1+.05*u/Math.max(2,dur),flash:.7*(1-k(u,du*.5,du*.5+.14)),fx});
        if(tp!=null){const w=k(t,tp,tp+.35);o.cx.style.filter=w>0?`grayscale(${w.toFixed(2)}) brightness(${(1-.45*w).toFixed(2)})`:(c.cinza?'grayscale(1) contrast(1.15)':'');op(o.veu,w*.38)}}
      else if(tp!=null&&c.t!=='cor'){const w=k(t,tp,tp+.35);if(w>0)b.style.filter=`grayscale(${(w*.9).toFixed(2)}) brightness(${(1-.5*w).toFixed(2)})`}
      if(o.raios)o.raios.setAttribute('transform',`translate(${c.cx||960} ${c.cy||540}) rotate(${(t*8).toFixed(2)})`);
      if(o.viv){const w=t2!=null?k(t,t2,t2+.1):0;o.viv(t,w);if(t2!=null&&t>=t2)SOM('tr'+id,'impact-medium-firm',-1,t2)}
      SOM('me'+id,D[2]?'whoosh-fast-medium':'pop-small-bubble',-5,Math.max(0,te-.03));if(u>du*.5)SOM('mp'+id,c.t==='recorte'?'impact-light-hard':'foley-paper-touch',-3,te+du*.5)};return o});
  const cl=H('div','position:absolute;inset:0;background:#fff1cf;opacity:0;pointer-events:none',null,el),clar=p.clarao!=null?mom(p.clarao,ev):null,F=p.foco||[960,540];
  return t=>{if(!ok){if(T)s.tex(0,T,'T');ok=true}s.pinta({mo,sd:(p.id||0)*1.37%9,t:ini+t+(p.fase||0),g:(p.emblema!=null?p.emblema:.25)+.55*k(t,0,dur,'inout'),a:rgb(tm[0]),b:rgb(tm[1]),c:rgb(tm[2])});L.forEach(o=>o.up(t));
    let sh=0;L.forEach(o=>{const v=t-o.te-(o.c.t==='letra'?0:.2);if(v>0&&o.c.t!=='energia'&&o.c.t!=='caixa')sh=Math.max(sh,Math.exp(-v*14)*(o.c.forte?18:7))});const z=1+(p.zoom!=null?p.zoom:.06)*k(t,0,dur+.4,'inout');
    mundo.style.transform=`translate(${(F[0]*(1-z)+Math.sin(t*95)*sh).toFixed(1)}px,${(F[1]*(1-z)+Math.cos(t*83)*sh).toFixed(1)}px) scale(${z.toFixed(4)})`;if(clar!=null){op(cl,t>=clar?.9*(1-k(t,clar,clar+.28)):0);if(t>=clar)SOM('cl'+p.id,'cinematic-slam-big',-4,clar)}}};
Object.assign(TRANS_HQ.tem,{relampago:1,mosaico:1});const ant=TRANS_HQ.entrada.bind(TRANS_HQ);
TRANS_HQ.entrada=(tr,t,ini,i)=>{if(tr!=='relampago'&&tr!=='mosaico')return ant(tr,t,ini,i);const r={o:t>=ini+.08?1:0,tf:'',f:'',clip:'',mask:''},a=k(t,ini+.08,ini+.5,'inout');if(a>=1)return r;
  if(tr==='relampago'){const x=mix(-260,2180,a),q=Math.floor(t*24);let P=[];for(let j=0;j<=9;j++)P.push([x+(rnd(q+j*3)-.5)*230+(j%2?70:-70),-40+j*130]);r.clip='polygon(-100px -50px,'+P.map(z=>z[0].toFixed(0)+'px '+z[1]+'px').join(',')+',-100px 1130px)';r.linha='M'+P.map(z=>z[0].toFixed(0)+','+z[1]).join('L');r.luz=1}
  else{let d='';const R=1500*a;for(let n=0;n<4;n++)for(let j=0;j<8;j++){const rr=R*(n/3.2),an=j*Math.PI/4+a*1.1*(n%2?1:-1)+n*.39,l=Math.max(8,R*.42),c=[960+rr*Math.cos(an),540+rr*Math.sin(an)*.75];d+=[0,1,2,3].map(h=>{const z=an+a*1.2+h*Math.PI/2+.78;return (h?'L':'M')+(c[0]+l*Math.cos(z)).toFixed(0)+','+(c[1]+l*Math.sin(z)).toFixed(0)}).join('')+'Z'}r.clip=`path('${d}')`} // sem linha: os contornos cruzados viravam um emaranhado
  return r};
})();
