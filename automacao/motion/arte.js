// ARTE (2026-12-29, dono: "tá se prendendo muito a este estilo", quer HQ e cartoon): cenas feitas com DESENHOS (gerados por
// automacao/arte_ia.py) em vez de bonecos geométricos. Cada quadro tem profundidade (paralaxe por pixel), traço vivo (a
// linha treme de leve, ~8x/s, como animação desenhada à mão) e TROCA DE POSE (imagem2 no evento).
//  hq      = página de quadrinhos: a câmera voa de quadro em quadro; cada quadro "bate" na página quando é falado.
//  desenho = tela cheia (cartoon): troca de pose com esmaga-e-estica, câmera de cinema.
// params.quadros: [{img, img2, d, d2 (profundidade, o render cria), x,y,w,h (na página), corte:[[x,y]..] 0..1, foco:[x,y], zoom,
//   ev:'q0' (quando entra), ev2:'p0' (troca de pose), onom:{txt,x,y,ev,cor,tam,rot}, balao:{txt,x,y,ev,pensa}, linhas:true, impacto}]
(()=>{
const st=document.createElement('style');st.textContent=`@font-face{font-family:Bangers;src:url('../../fontes/Bangers-Regular.ttf')}
@font-face{font-family:ComicN;src:url('../../fontes/ComicNeue-Bold.ttf')}
body.hq #leg:not(:empty){left:50%;right:auto;transform:translateX(-50%) rotate(-.6deg);background:#fff3c9;color:#17130c;border:4px solid #0a0a0a;
 padding:8px 26px 10px;font-family:ComicN;font-size:42px;text-shadow:none;box-shadow:7px 7px 0 rgba(0,0,0,.75);white-space:nowrap;bottom:52px}
body.hq #leg b{color:#b3201b}`;document.head.appendChild(st);
const VS=`attribute vec2 a;varying vec2 v;void main(){v=vec2(a.x*.5+.5,.5-a.y*.5);gl_Position=vec4(a,0.,1.);}`;
const FS=`precision highp float;varying vec2 v;uniform sampler2D A,B,DA,DB;uniform vec2 par,of,sc,px;uniform float m,boil,sd,tom,flash;
float h(vec2 p){return fract(sin(dot(p,vec2(127.1,311.7))+sd*17.3)*43758.5453);}
float n(vec2 p){vec2 i=floor(p),f=fract(p);f=f*f*(3.-2.*f);return mix(mix(h(i),h(i+vec2(1,0)),f.x),mix(h(i+vec2(0,1)),h(i+vec2(1,1)),f.x),f.y);}
vec3 am(sampler2D T,sampler2D D,vec2 u){ // anda contra a profundidade (3 passos: o que está perto cobre o fundo)
  vec2 q=u;for(int i=0;i<3;i++){q=u-par*(texture2D(D,q).r-.45);}return texture2D(T,clamp(q,.002,.998)).rgb;}
void main(){vec2 w=(vec2(n(v*26.),n(v*26.+9.))-.5)*boil;vec2 u=of+v*sc+w;
  vec3 c=m<.001?am(A,DA,u):m>.999?am(B,DB,u):mix(am(A,DA,u),am(B,DB,u),m);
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
    pinta(o){g.viewport(0,0,cv.width,cv.height);for(const q in o){const x=o[q];Array.isArray(x)?g.uniform2f(U(q),x[0],x[1]):g.uniform1f(U(q),x)}g.drawArrays(g.TRIANGLES,0,3)}}}
const img=(src,pai)=>{const i=new Image();i.style.display='none';i.src=src;pai.appendChild(i);return i};
function quadro1(pai,q,W,Hh,id,tom){ // desenho vivo de W x Hh; devolve up(t local, estado{par,zoom,troca,flash})
  const cv=H('canvas',`position:absolute;left:0;top:0;width:${W}px;height:${Hh}px`,null,pai);
  const e=Math.min(1,1920/W);cv.width=Math.round(W*e);cv.height=Math.round(Hh*e);
  const A=img(q.img,pai),DA=img(q.d,pai),B=img(q.img2||q.img,pai),DB=img(q.d2||q.d,pai);let P0=null;
  return (t,s)=>{if(!P0){P0=pintor(cv);P0.tex(0,A,'A');P0.tex(1,B,'B');P0.tex(2,DA,'DA');P0.tex(3,DB,'DB')}
    const ai=A.naturalWidth/A.naturalHeight,ap=W/Hh,z=(q.zoom||1.06)*(s.zoom||1);
    const sx=(ap>ai?1:ap/ai)/z,sy=(ap>ai?ai/ap:1)/z,f=q.foco||[.5,.45];
    const ox=Math.max(0,Math.min(1-sx,f[0]-sx/2)),oy=Math.max(0,Math.min(1-sy,f[1]-sy/2));
    P0.pinta({of:[ox,oy],sc:[sx,sy],px:[W,Hh],par:s.par||[0,0],m:s.troca||0,boil:.0016,sd:Math.floor(t*8)%7+id,tom:tom||0,flash:s.flash||0})}}
function onoma(pai,o,id){const b=H('div',`position:absolute;left:${o.x}px;top:${o.y}px;white-space:nowrap;font-family:Bangers;font-size:${o.tam||170}px;line-height:1;
    transform-origin:50% 50%;z-index:6`,null,pai);
  const ls=[...o.txt].map((c,i)=>{const s=H('span',`display:inline-block;color:${o.cor||'#ffd21f'};-webkit-text-stroke:${(o.tam||170)*.1}px #0a0a0a;paint-order:stroke fill;
    filter:drop-shadow(7px 8px 0 ${o.sombra||'#b3201b'})`,c===' '?'&nbsp;':c,b);return s});
  return (t,te)=>{const a=k(t,te,te+.08);op(b,a);if(t>=te)SOM('on'+id,o.som||'impact-medium-hard',0,te);
    const tr2=Math.floor(t*12)%2?1:-1,tre=Math.exp(-Math.max(0,t-te)*3)*6;b.style.transform=`rotate(${(o.rot||-7)+tr2*.5}deg) translate(${tr2*tre}px,${-tr2*tre}px) scale(${1+.03*Math.max(0,t-te)})`;
    ls.forEach((l,i)=>{const s=mix(2.6,1,k(t,te+i*.035,te+.2+i*.035,'back'));op(l,t>=te+i*.035?1:0);l.style.transform=`translateY(${Math.sin(i*2.1)*12}px) rotate(${Math.sin(i*1.7)*6}deg) scale(${s.toFixed(3)})`})}}
function balao(pai,o,id){const n=o.larg||330,m=o.alt||150;const s=S('svg',{viewBox:`0 0 ${n+80} ${m+110}`,style:`position:absolute;left:${o.x}px;top:${o.y}px;width:${n+80}px;height:${m+110}px;overflow:visible;z-index:7`},pai);
  const cx=n/2+40,cy=m/2+20,d=o.rabo||[-60,90];
  if(o.pensa){S('ellipse',{cx:cx+d[0]*.7,cy:cy+m/2+22,rx:17,ry:13,fill:'#fff',stroke:'#0a0a0a','stroke-width':5},s);S('ellipse',{cx:cx+d[0],cy:cy+m/2+52,rx:9,ry:7,fill:'#fff',stroke:'#0a0a0a','stroke-width':5},s)}
  const p=`M${cx-n/2},${cy} C${cx-n/2},${cy-m*.62} ${cx+n/2},${cy-m*.62} ${cx+n/2},${cy} C${cx+n/2},${cy+m*.5} ${cx+n*.15},${cy+m*.5} ${cx+18},${cy+m*.42}`+(o.pensa?'':` L${cx+d[0]},${cy+m/2+d[1]*.6}`)+` L${cx-24},${cy+m*.42} C${cx-n*.3},${cy+m*.48} ${cx-n/2},${cy+m*.4} ${cx-n/2},${cy}Z`;
  S('path',{d:p,fill:'#fff',stroke:'#0a0a0a','stroke-width':6,'stroke-linejoin':'round'},s);
  const x=S('text',{x:cx,y:cy+16,'text-anchor':'middle','font-family':'ComicN','font-size':o.tam||46,fill:'#111'},s);x.textContent=o.txt;
  return (t,te)=>{op(s,k(t,te,te+.06));if(t>=te)SOM('ba'+id,'pop-small-bubble',-2,te);s.style.transformOrigin=`${40+n/2+d[0]}px ${m+60}px`;s.style.transform=`scale(${mix(.2,1,k(t,te,te+.28,'back')).toFixed(3)}) rotate(${Math.sin(t*1.6)*.8}deg)`}}
function linhas(pai,W,Hh,id,c){const s=S('svg',{viewBox:`0 0 ${W} ${Hh}`,style:`position:absolute;left:0;top:0;width:${W}px;height:${Hh}px;z-index:4`},pai);const p=S('path',{fill:'#0a0a0a'},s),R=Math.hypot(W,Hh)*.6;
  return a=>{op(s,a);if(a<=0)return;const f=Math.floor(a*20);let d='';for(let i=0;i<46;i++){const g=(i+rnd(i+f*3+id))*Math.PI*2/46,r=R*(.62+rnd(i*3+f)*.3),w=.012+rnd(i+f)*.02,cx=c[0]*W,cy=c[1]*Hh;
    d+=`M${cx+Math.cos(g)*r},${cy+Math.sin(g)*r} L${cx+Math.cos(g-w)*R*1.9},${cy+Math.sin(g-w)*R*1.9} L${cx+Math.cos(g+w)*R*1.9},${cy+Math.sin(g+w)*R*1.9}Z`}p.setAttribute('d',d)}}
// um quadro completo (desenho + linhas + balão + onomatopeia) dentro da caixa cx
function celula(cx,q,W,Hh,id,ev,ti,tom){
  const des=quadro1(cx,q,W,Hh,id,tom),li=linhas(cx,W,Hh,id,q.foco||[.5,.45]);
  const on=q.onom?onoma(cx,q.onom,id):null,ba=q.balao?balao(cx,q.balao,id):null,t2=q.ev2!=null?ev[q.ev2]:null,lado=id%2?1:-1;
  return (t,tf)=>{const u=t-ti,v=Math.max(0,Math.min(1,u/Math.max(1.5,tf-ti))),amp=q.par||.03;
    // troca de pose: antecipação (recua), corte em 2 quadros com brilho, passa do ponto e assenta
    let tr2=0,z=1+.05*v+(q.entra?.16*(1-k(u,0,.5,'expo')):0),fl=(q.impacto?.9:.5)*(1-k(u,0,.16)),L=q.linhas?1-k(u,.35,.8):0;
    if(t2!=null){tr2=k(t,t2,t2+.07);const d=t-t2;z*=1-.025*k(t,t2-.18,t2)*(1-tr2)+(d>0?.055*Math.exp(-d*7)*Math.cos(d*16):0);if(d>0){fl=Math.max(fl,.35*(1-k(d,0,.12)));if(q.linhas2)L=Math.max(L,1-k(d,.3,.75));SOM('tp'+id,q.som2||'swish-soft',-3,t2)}}
    des(t,{par:[amp*lado*(v-.5),amp*.35*Math.sin(t*.6+id)],zoom:z,troca:tr2,flash:fl});li(L);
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
    return {b,q,cel:celula(cx,q,q.w,q.h,(p.id||1)*10+i,ev,T[i],p.tom),on:on?onoma(b,on,(p.id||1)*10+i):null,oe:on}});
  // enquadramento de cada quadro: enche a tela com folga (dá para ver a página em volta)
  const cam=Q.map((q,i)=>{const s=Math.min(1920/(q.w+(q.folga||110)),1080/(q.h+(q.folga||110)));const s2=q.cheio?Math.max(1920/q.w,1080/q.h)*1.02:s;return {x:q.x+q.w/2,y:q.y+q.h/2,s:s2,r:q.rot!=null?q.rot:(i%2?1.2:-1.2)}});
  return t=>{let j=0;while(j<Q.length-1&&T[j+1]<=t+.16)j++;const A=cam[Math.max(0,j-1)],B=cam[j],w=j?k(t,T[j]-.16,T[j]+.3,'back'):1,fim=j<Q.length-1?T[j+1]:dur,v=Math.max(0,(t-T[j])/Math.max(1,fim-T[j]));
    const m=(a,b)=>a+(b-a)*w,s=m(A.s,B.s)*(1+.04*v),dt=t-T[j],sh=dt>0?Math.exp(-dt*9)*(Q[j].impacto?20:9):0,sx=Math.sin(t*95)*sh,sy=Math.cos(t*83)*sh;
    pag.style.transform=`translate(${(960+sx).toFixed(1)}px,${(540+sy).toFixed(1)}px) rotate(${m(A.r,B.r).toFixed(3)}deg) scale(${s.toFixed(4)}) translate(${(-m(A.x,B.x)).toFixed(1)}px,${(-m(A.y,B.y)).toFixed(1)}px)`;
    cs.forEach((c,i)=>{const u=t-T[i];if(u<-.04){c.b.style.display='none';return}c.b.style.display='block';
      const e=k(u,-.04,.2,'expo');c.b.style.transform=`scale(${mix(1.3,1,e).toFixed(3)}) rotate(${(4*(1-e)*(i%2?1:-1)).toFixed(2)}deg)`;op(c.b,k(u,-.04,.05));
      if(Math.abs(i-j)<=1)c.cel(t,i<Q.length-1?T[i+1]:dur);if(c.on)c.on(t,ev[c.oe.ev]!=null?ev[c.oe.ev]:T[i]+.1);
      if(u>=0){SOM(`hq${p.id}_${i}`,Q[i].impacto?'impact-heavy-firm':'foley-paper-touch',Q[i].impacto?-2:0,T[i]);if(i)SOM(`hw${p.id}_${i}`,'whoosh-fast-medium',-7,T[i]-.12)}})}};

MODELOS.desenho=(el,p,ev,dur)=>{ // cartoon em tela cheia: cada quadro troca com corte; a troca de pose estica e assenta
  el.style.background='#05060a';const Q=p.quadros,T=Q.map((q,i)=>q.ev!=null&&ev[q.ev]!=null?ev[q.ev]:(i?dur*i/Q.length:0));
  const cs=Q.map((q,i)=>{const b=H('div','position:absolute;left:0;top:0;width:1920px;height:1080px;overflow:hidden;transform-origin:50% 100%',null,el);return {b,cel:celula(b,Object.assign({entra:true},q),1920,1080,(p.id||1)*10+i,ev,T[i],0)}});
  return t=>{let j=0;while(j<Q.length-1&&T[j+1]<=t)j++;cs.forEach((c,i)=>{if(i!==j){c.b.style.display='none';return}c.b.style.display='block';
      const u=t-T[i],q=Q[i],t2=q.ev2!=null?ev[q.ev2]:null,d=t2!=null?t-t2:-1;let y=1;if(d>-.16&&d<=0)y=1-.03*k(d,-.16,0,'inout');else if(d>0)y=1+.05*Math.exp(-d*8)*Math.cos(d*20);
      const sh=Math.exp(-u*9)*(q.impacto?22:0);c.b.style.transform=`translate(${(Math.sin(t*95)*sh).toFixed(1)}px,${(Math.cos(t*80)*sh).toFixed(1)}px) scale(${(1.04+(1-y)*.6).toFixed(4)},${(1.04*y).toFixed(4)})`;
      c.cel(t,i<Q.length-1?T[i+1]:dur);if(i||p.id>1)SOM(`ds${p.id}_${i}`,q.impacto?'impact-medium-firm':'whoosh-fast-soft',q.impacto?-2:-6,T[i])})}};
})();
