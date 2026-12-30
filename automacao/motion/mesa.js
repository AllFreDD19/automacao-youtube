// MESA DE HQ (2026-12-30; técnicas estudadas no vídeo de HQ que o dono mandou, com desenhos, cores e emblema NOSSOS):
//  hq_mesa  um fundo-assinatura que nunca para (colagem dos nossos desenhos em 2-3 cores + o cérebro do canal) e, por cima, CAMADAS que
//  entram na hora da fala e se ACUMULAM. O personagem recortado passa por cima da borda do quadro; quadro velho perde a cor.
//  params: tema (chave de TEMAS) , foco [x,y] da câmera, zoom (quanto aproxima), camadas:[
//    {t:'quadro', img, x,y,w,h, ev, de:'baixo|cima|esq|dir|zoom', rot, foco, z, cinza, pb:'ev' (perde a cor), treme, fx}
//    {t:'recorte', img, x,y,alt (altura na tela), ev, de, rot, img2+ev2 (troca com clarão), bate:true (coração), treme, prof (paralaxe)}
//    {t:'cor', c1,c2, corte:[[x,y]..], ev, de}  {t:'letra', txt,x,y,tam,cor,rot,ev}  {t:'caixa', txt,x,y,tam,cor,ev}
//    {t:'energia', x,y,r,n,ev,ate,cor}  descarga elétrica que vaza do quadro para a mesa ]   qualquer uma aceita sai:'ev', para:'dir'
(()=>{
const {quadro1,onoma,caixa,img,mom,shader}=window.HQ;
const TEMAS={padrao:['#0a2c38','#8d2a1f','#c06a1c'],medo:['#1a0f1f','#8e1c22','#c4501a'],frio:['#06222e','#12555f','#3c3f86'],roxo:['#170f33','#5a2478','#b0442f'],calmo:['#06282c','#176a62','#b98a2a']};
const rgb=h=>[1,3,5].map(i=>parseInt(h.substr(i,2),16)/255);
let FILTROS=false;
function filtros(){if(FILTROS)return;FILTROS=true;const s=S('svg',{width:0,height:0,style:'position:absolute'},document.body),d=S('defs',{},s);
  for(const e of ['x','y'])for(const n of [8,16,30,46])S('feGaussianBlur',{stdDeviation:e==='x'?`${n} 0`:`0 ${n}`},S('filter',{id:`b${e}${n}`,x:'-30%',y:'-30%',width:'160%',height:'160%'},d))}
const DIR={baixo:[0,1,'y'],cima:[0,-1,'y'],esq:[-1,0,'x'],dir:[1,0,'x'],zoom:[0,0,'']};
MODELOS.hq_mesa=(el,p,ev,dur)=>{document.body.classList.add('hq');filtros();const ini=CUR_INI,tm=TEMAS[p.tema||'padrao'];
  const T=img('../../biblioteca/psicologia/mesa.png',el);
  const s=shader(el,`uniform sampler2D T;uniform float t,g;uniform vec3 a,b,c;
  void main(){vec2 q=(v-.5)*vec2(1.7778,1.);float r1=.05*sin(t*.11);vec2 u=mat2(cos(r1),-sin(r1),sin(r1),cos(r1))*q/(1.2+.1*sin(t*.09));u+=vec2(t*.006,.02*sin(t*.13));
    vec2 k=u/vec2(1.7778,1.)+.5;k=abs(mod(k+1.,2.)-1.);float co=texture2D(T,k*.996+.002).r;
    float mz=smoothstep(.3,.7,n(v*vec2(2.6,1.7)+vec2(t*.09,-t*.05)));vec3 f=mix(a,mix(b,c,mz),.22+co*.78);f=mix(f,a*.8,.35*step(co,.15));
    float e=1.0+g*1.7,r2=.10*sin(t*.23)+g*.25;vec2 w=mat2(cos(r2),-sin(r2),sin(r2),cos(r2))*q/e;vec2 z=w/vec2(1.7778,1.)+.5;vec3 X=texture2D(T,clamp(z,.0,1.)).rgb;
    f=mix(f,mix(b,c,1.-mz)*1.05,X.b*.62);f=mix(f,a*.72,X.g*.92); // emblema: miolo aceso, linha escura
    vec2 px=v*vec2(1920.,1080.);f*=1.-.3*pontos(px,11.,.5,.55-co*.4);f*=.86-.4*dot(v-.5,v-.5);gl_FragColor=vec4(f,1.);}`);
  let ok=false;const mundo=H('div','position:absolute;inset:0;transform-origin:0 0',null,el);
  const L=p.camadas.map((c,i)=>{const te=c.ev!=null?mom(c.ev,ev):.05+i*.12,ts=c.sai!=null?mom(c.sai,ev):1e9,id=p.id*40+i,o={c,te,ts,id};
    if(c.t==='letra'){const b=H('div','position:absolute;inset:0',null,mundo);o.b=b;const f=onoma(b,Object.assign({som:'impact-heavy-firm'},c),id);o.up=t=>f(t,te);return o}
    if(c.t==='caixa'){const b=H('div','position:absolute;inset:0',null,mundo);o.b=b;const f=caixa(b,c.txt,c.x,c.y,c.tam||62,id,c.cor);o.up=t=>f(t,te);return o}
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
    else{b.style.left=c.x+'px';b.style.top=c.y+'px';b.style.height=c.alt+'px';W=c.larg||c.alt*.8;Hh=c.alt;const st=`height:${c.alt}px;display:block;${c.vira?'transform:scaleX(-1);':''}`;o.i1=H('img',st,null,b);o.i1.src=c.img;if(c.img2){o.i2=H('img',st+'position:absolute;left:0;top:0;opacity:0',null,b);o.i2.src=c.img2}}
    const fora=D[2]==='x'?(D[0]>0?1920-c.x+120:-(c.x+(W||900)+300)):D[2]==='y'?(D[1]>0?1080-(c.y||0)+120:-((c.y||0)+Hh+120)):0,t2=c.ev2!=null?mom(c.ev2,ev):null,tp=c.pb!=null?mom(c.pb,ev):null;
    o.up=t=>{const u=t-te;if(u<0||t>ts+.45){b.style.display='none';return}b.style.display='block';const du=c.lento||.36,e=k(u,0,du,'expo'),a=D[2]?1:k(u,0,.08);let x=0,y=0,z=1,r=(c.rot||0),f='';
      // chega com rastro, passa do ponto e assenta
      const ps=u>du*.55?Math.exp(-(u-du*.55)*9)*Math.sin((u-du*.55)*17):0;if(D[2]==='x')x=fora*(1-e)-D[0]*34*ps;else if(D[2]==='y')y=fora*(1-e)-D[1]*34*ps;else z=mix(1.75,1,k(u,0,.26,'back'));r+=(1-e)*(id%2?7:-7)+ps*1.6;
      const vel=(1-e)*Math.abs(fora||0);if(vel>50&&D[2]){const n0=vel>700?46:vel>380?30:vel>170?16:8;f=`url(#b${D[2]}${n0})`}
      if(t>ts){const s2=k(t,ts,ts+.32,'in'),Q=DIR[c.para||c.de||'baixo'];x+=Q[0]*2100*s2;y+=Q[1]*1300*s2;if(s2>.12&&Q[2])f=`url(#b${Q[2]}30)`;SOM('ms'+id,'whoosh-fast-medium',-5,ts)}
      if(c.t==='recorte'){r+=Math.sin(t*1.25+id)*.55;z*=1+.007*Math.sin(t*2.1+id)}
      if(c.bate){const h=(t*1.75)%1,q=Math.exp(-h*9)+.7*Math.exp(-Math.max(0,h-.24)*10)*(h>.24?1:0);z*=1+.13*q;const n0=Math.floor(t*1.75);if(h<.06)SOM(`bt${id}_${n0}`,'boom-hit-soft',1,n0/1.75)}
      if(c.treme){x+=Math.sin(t*61+id)*c.treme;y+=Math.cos(t*53)*c.treme*.7;r+=Math.sin(t*47)*c.treme*.07}
      const pf=(c.prof||0)*(t/dur-.5);x+=pf*90;y+=pf*-14;b.style.transform=`translate(${x.toFixed(1)}px,${y.toFixed(1)}px) rotate(${r.toFixed(3)}deg) scale(${z.toFixed(4)})`;b.style.filter=f;op(b,a);
      if(cel){let fx=Object.assign({tp:t,amb:1,luz:0,lp:[.5,.1],raio:.7,sombra:-2,faisca:0,raios:0,brasa:0,vento:0,expo:0,lcor:[1,.75,.4]},c.fx);cel(t,{par:[.045*(u/Math.max(2,dur)-.4),.012*Math.sin(t*.6)],zoom:1+.05*u/Math.max(2,dur),flash:.7*(1-k(u,du*.5,du*.5+.14)),fx});
        if(tp!=null){const w=k(t,tp,tp+.35);o.cx.style.filter=w>0?`grayscale(${w.toFixed(2)}) brightness(${(1-.45*w).toFixed(2)})`:(c.cinza?'grayscale(1) contrast(1.15)':'');op(o.veu,w*.38)}}
      else if(tp!=null&&c.t!=='cor'){const w=k(t,tp,tp+.35);if(w>0)b.style.filter=`grayscale(${(w*.9).toFixed(2)}) brightness(${(1-.5*w).toFixed(2)})`}
      if(o.raios)o.raios.setAttribute('transform',`translate(${c.cx||960} ${c.cy||540}) rotate(${(t*8).toFixed(2)})`);
      if(o.i2){const w=k(t,t2,t2+.1);op(o.i2,w);op(o.i1,w<1?1:0);if(t>=t2)SOM('tr'+id,'impact-medium-firm',-1,t2)}
      SOM('me'+id,D[2]?'whoosh-fast-medium':'pop-small-bubble',-5,Math.max(0,te-.03));if(u>du*.5)SOM('mp'+id,c.t==='recorte'?'impact-light-hard':'foley-paper-touch',-3,te+du*.5)};return o});
  const cl=H('div','position:absolute;inset:0;background:#fff1cf;opacity:0;pointer-events:none',null,el),clar=p.clarao!=null?mom(p.clarao,ev):null,F=p.foco||[960,540];
  return t=>{if(!ok){s.tex(0,T,'T');ok=true}s.pinta({t:ini+t+(p.fase||0),g:(p.emblema!=null?p.emblema:.25)+.55*k(t,0,dur,'inout'),a:rgb(tm[0]),b:rgb(tm[1]),c:rgb(tm[2])});L.forEach(o=>o.up(t));
    let sh=0;L.forEach(o=>{const v=t-o.te-(o.c.t==='letra'?0:.2);if(v>0&&o.c.t!=='energia'&&o.c.t!=='caixa')sh+=Math.exp(-v*11)*(o.c.forte?22:9)});const z=1+(p.zoom!=null?p.zoom:.06)*k(t,0,dur+.4,'inout');
    mundo.style.transform=`translate(${(F[0]*(1-z)+Math.sin(t*95)*sh).toFixed(1)}px,${(F[1]*(1-z)+Math.cos(t*83)*sh).toFixed(1)}px) scale(${z.toFixed(4)})`;if(clar!=null){op(cl,t>=clar?.9*(1-k(t,clar,clar+.28)):0);if(t>=clar)SOM('cl'+p.id,'cinematic-slam-big',-4,clar)}}};
Object.assign(TRANS_HQ.tem,{relampago:1,mosaico:1});const ant=TRANS_HQ.entrada.bind(TRANS_HQ);
TRANS_HQ.entrada=(tr,t,ini,i)=>{if(tr!=='relampago'&&tr!=='mosaico')return ant(tr,t,ini,i);const r={o:t>=ini+.08?1:0,tf:'',f:'',clip:'',mask:''},a=k(t,ini+.08,ini+.5,'inout');if(a>=1)return r;
  if(tr==='relampago'){const x=mix(-260,2180,a),q=Math.floor(t*24);let P=[];for(let j=0;j<=9;j++)P.push([x+(rnd(q+j*3)-.5)*230+(j%2?70:-70),-40+j*130]);r.clip='polygon(-100px -50px,'+P.map(z=>z[0].toFixed(0)+'px '+z[1]+'px').join(',')+',-100px 1130px)';r.linha='M'+P.map(z=>z[0].toFixed(0)+','+z[1]).join('L');r.luz=1}
  else{let d='';const R=1500*a;for(let n=0;n<4;n++)for(let j=0;j<8;j++){const rr=R*(n/3.2),an=j*Math.PI/4+a*1.1*(n%2?1:-1)+n*.39,l=Math.max(8,R*.42),c=[960+rr*Math.cos(an),540+rr*Math.sin(an)*.75];d+=[0,1,2,3].map(h=>{const z=an+a*1.2+h*Math.PI/2+.78;return (h?'L':'M')+(c[0]+l*Math.cos(z)).toFixed(0)+','+(c[1]+l*Math.sin(z)).toFixed(0)}).join('')+'Z'}r.clip=`path('${d}')`} // sem linha: os contornos cruzados viravam um emaranhado
  return r};
})();
