// ===================== estilo "documentário de ciência" v2 (2026-12-26) =====================
// Referência do dono: vídeo do petróleo do canal "O Mundo e Tudo ao Redor" (análise: referencias_canais/ESTILO_DOC3D.md).
// v2 (dono: "cru, cores opacas, sem detalhe, sem movimento; a mesma cena parece repetir"):
//  - globo com dia/noite, luzes das cidades, nuvens que andam, brilho do sol no mar, borda azul (atmosfera)
//  - bloco de rocha que GIRA devagar, cidade em miniatura no topo (prédios com janelas acesas), camadas com luz,
//    seixos, borda irregular, sombra no chão, água com reflexos e partículas correndo para o poço
//  - grãos com cores de minerais, rachaduras, brilho, 3 profundidades (fundo e frente desfocados), cáusticas na água,
//    gotas de petróleo presas que ficam para trás quando a água passa
//  - mapa com gradação de cor, inclinação 3D progressiva (sobrevoo), ondas que se espalham, luz que varre
//  - sons (SOM) nos momentos de cada modelo; poeira no ar; sementes diferentes por cena (nada repete)
// Regra de desempenho: nada de filter/blur por quadro; desfoque só UMA vez, ao preparar sprites.
(function(){
const MONT='Mont, Montserrat, sans-serif';
const GLOBO_DIA='../../biblioteca/globo/dia.jpg',GLOBO_NOITE='../../biblioteca/globo/noite.jpg';
const sm=(a,b,x)=>{const t=Math.max(0,Math.min(1,(x-a)/(b-a)));return t*t*(3-2*t)};

// ---------- peças comuns ----------
function unid(txt){return String(txt||'').replace(/\(([^)]*)\)/g,'<span style="font-size:.5em;opacity:.7;letter-spacing:.02em;vertical-align:.25em">($1)</span>')}
function manchetes(el,p,ev){ // p.texto (1) ou p.textos [{txt, ev|t, pos}] que se trocam; pos: topo|baixo|centro
  const lista=p.textos||(p.texto?[{txt:p.texto,pos:p.texto_pos,t:p.texto_t,ev:p.texto_ev}]:[]);
  const its=lista.map((o,i)=>{const pos=o.pos||p.texto_pos||'topo';
    const d=H('div',`position:absolute;left:120px;right:120px;${pos==='baixo'?'top:858px':pos==='centro'?'top:500px':'top:92px'};text-align:center;
      font-family:${MONT};font-weight:800;font-size:${o.tam||48}px;color:#fff;letter-spacing:.035em;text-transform:uppercase;
      text-shadow:0 3px 18px rgba(0,0,0,.8),0 0 4px rgba(0,0,0,.7);opacity:0;z-index:20`,unid(o.txt),el);
    const t0=o.ev!=null?(ev[o.ev]!=null?ev[o.ev]:+o.ev):(o.t!=null?o.t:.35+i*2.5);return {d,t0,i}});
  return t=>its.forEach((o,i)=>{const nx=its[i+1];const a=k(t,o.t0,o.t0+.35)*(nx?1-k(t,nx.t0-.25,nx.t0):1);
    op(o.d,a);const s=mix(1.06,1,k(t,o.t0,o.t0+.5,'out'));o.d.style.transform=`translateY(${((1-k(t,o.t0,o.t0+.45))*16).toFixed(1)}px) scale(${s.toFixed(3)})`;
    if(t>=o.t0)SOM(`mt${p.id}_${i}`,'whoosh-fast-soft',-14,o.t0)})}
function selo(el,txt,canto){if(!txt)return;H('div',`position:absolute;${canto==='baixo'?'left:40px;bottom:26px':'left:40px;top:24px'};font-family:${MONT};font-size:17px;
  color:rgba(255,255,255,.55);letter-spacing:.08em;text-transform:uppercase;z-index:21`,txt,el)}
function canvas(el,w,h,css){const c=H('canvas',css||'position:absolute;left:0;top:0;width:1920px;height:1080px',null,el);c.width=w||1920;c.height=h||1080;return c}
function imagem(el,src){const im=H('img','display:none',null,el);im.src=src;return im}
function vnoise(w,h){ // ruído de valor periódico (repete sem emenda) — f = células por lado
  return (x,y,f,s2)=>{const X=x*f/w,Y=y*f/h,xi=Math.floor(X),yi=Math.floor(Y),fx=X-xi,fy=Y-yi;
    const v=(a,b)=>rnd(s2+((a%f+f)%f)*57+((b%f+f)%f)*131);const sx=fx*fx*(3-2*fx),sy=fy*fy*(3-2*fy);
    return mix(mix(v(xi,yi),v(xi+1,yi),sx),mix(v(xi,yi+1),v(xi+1,yi+1),sx),sy)}}
function ruido(w,h,seed,base,var_,listras){ // textura de rocha: fractal 4 oitavas + grão miúdo + estratificação
  const c=document.createElement('canvas');c.width=w;c.height=h;const g=c.getContext('2d');const d=g.createImageData(w,h);
  const [r0,g0,b0]=base,vn=vnoise(w,h);
  for(let y=0;y<h;y++)for(let x=0;x<w;x++){const i=(y*w+x)*4;
    const n=.45*vn(x,y,4,seed)+.27*vn(x,y,8,seed+1)+.17*vn(x,y,16,seed+2)+.11*vn(x,y,32,seed+3);
    const fino=rnd(seed+x*3.1+y*7.7);const veio=listras?.1*Math.sin((y+vn(x,y,4,seed+9)*50)*.1):0;
    const sal=fino>.985?.35:fino<.012?-.3:0; // pontinhos claros e escuros (minerais)
    const v=1+(n-.5)*var_*1.7+(fino-.5)*var_*.25+veio+sal;
    const hue=(vn(x,y,4,seed+5)-.5)*.16;d.data[i]=r0*v*(1+hue);d.data[i+1]=g0*v;d.data[i+2]=b0*v*(1-hue);d.data[i+3]=255}
  g.putImageData(d,0,0);return c}
function hex(c){c=c.replace('#','');return [0,2,4].map(i=>parseInt(c.substr(i,2),16))}
function fundoEscuro(el,cor){H('div',`position:absolute;inset:0;background:radial-gradient(ellipse at 50% 42%,${cor||'#2a2e35'} 0%,#0c0d10 78%)`,null,el)}
function poeira(el,id,n,cor){ // partículas no ar com 3 profundidades (frente mais rápida e maior)
  const ps=[...Array(n||36)].map((_,j)=>{const z=.3+rnd(id*31+j)*1.2,s=(1.5+z*2.6).toFixed(1);
    return {z,x:rnd(id*7+j*3)*1920,y:rnd(id*11+j*5)*1080,ph:rnd(j+id)*6,e:H('div',`position:absolute;left:0;top:0;width:${s}px;height:${s}px;border-radius:50%;
      background:${cor||'rgba(255,236,205,.9)'};opacity:0;pointer-events:none;z-index:15`,null,el)}});
  return t=>ps.forEach(q=>{const x=(q.x+t*14*q.z+Math.sin(t*.5+q.ph)*20)%1960-20,y=(q.y-t*6*q.z+1080*4)%1080;
    q.e.style.transform=`translate(${x.toFixed(1)}px,${y.toFixed(1)}px)`;op(q.e,(.12+.25*q.z)*(.6+.4*Math.sin(t*1.7+q.ph)))})}
function gradeCor(el){ // gradação de cinema barata: sombras frias, luzes quentes, vinheta
  H('div','position:absolute;inset:0;pointer-events:none;z-index:14;background:linear-gradient(160deg,rgba(255,170,90,.10),rgba(0,0,0,0) 45%,rgba(20,70,110,.16))',null,el);
  H('div','position:absolute;inset:0;pointer-events:none;z-index:14;background:radial-gradient(ellipse at 50% 46%,rgba(0,0,0,0) 52%,rgba(0,0,0,.5) 100%)',null,el)}
function assar(img,filtro){const c=document.createElement('canvas');c.width=img.naturalWidth;c.height=img.naturalHeight;const g=c.getContext('2d');
  g.filter=filtro||'saturate(1.3) contrast(1.15) brightness(1.02)';g.drawImage(img,0,0);return c}

// ---------- GLOBO ----------
// params: lat, lon, vel (graus/s), raio, sol [x,y] (direção da luz na tela), luzes (true), pontos:[{lat,lon,rotulo}]
// ev: pontos, zoom
MODELOS.globo=(el,p,ev,dur)=>{
  H('div','position:absolute;inset:0;background:radial-gradient(ellipse at 20% 15%,#0b1730 0%,#020308 60%)',null,el);
  const est=[...Array(220)].map((_,i)=>({e:H('div',`position:absolute;left:${rnd(i*3+p.id)*1960-20}px;top:${rnd(i*5+1)*1080}px;width:${rnd(i)>.93?3:1.6}px;height:${rnd(i)>.93?3:1.6}px;border-radius:50%;
    background:#fff`,null,el),b:.15+rnd(i*7)*.6,ph:rnd(i*9)*6}));
  const sol=H('div','position:absolute;left:-520px;top:-560px;width:1400px;height:1400px;border-radius:50%;background:radial-gradient(circle,rgba(255,236,200,.22) 0%,rgba(255,200,140,.06) 35%,rgba(0,0,0,0) 62%);pointer-events:none',null,el);
  const N=900,R=N/2;const cv=canvas(el,N,N,`position:absolute;left:${960-R}px;top:${540-R}px;width:${N}px;height:${N}px`);
  const g=cv.getContext('2d');const out=g.createImageData(N,N);
  const halo=H('div',`position:absolute;left:${960-R-70}px;top:${540-R-70}px;width:${N+140}px;height:${N+140}px;border-radius:50%;
    background:radial-gradient(circle closest-side,rgba(0,0,0,0) 85%,rgba(120,180,255,.5) 86.6%,rgba(80,150,255,.18) 90%,rgba(40,90,200,.05) 95%,rgba(0,0,0,0) 100%)`,null,el);
  const dia=imagem(el,p.textura_dia||GLOBO_DIA),noite=imagem(el,p.textura_noite||GLOBO_NOITE);
  const lat0=(p.lat!=null?p.lat:15)*Math.PI/180,vel=p.vel!=null?p.vel:5,raio=p.raio||360;
  const Ls=(()=>{const [a,b]=p.sol||[-.62,.42];const z=Math.sqrt(Math.max(.05,1-a*a-b*b));return [a,b,z]})();
  const TW=2048,TH=1024,CW=1024,CH=512;let TD,TN,NV,M=null;
  function prep(){const c=document.createElement('canvas');c.width=TW;c.height=TH;const cg=c.getContext('2d');
    cg.filter='saturate(1.25) contrast(1.08)';cg.drawImage(dia,0,0,TW,TH);TD=cg.getImageData(0,0,TW,TH).data;
    cg.filter='none';cg.drawImage(noite,0,0,TW,TH);TN=cg.getImageData(0,0,TW,TH).data;
    const vn=vnoise(CW,CH);NV=new Uint8Array(CW*CH); // nuvens procedurais, repetem na longitude
    for(let y=0;y<CH;y++){const la=Math.abs(y/CH-.5)*2;for(let x=0;x<CW;x++){const wx=x+vn(x,y,6,91)*60;
      let n=.5*vn(wx,y,8,p.id*3+1)+.25*vn(wx,y,16,p.id*3+2)+.15*vn(wx,y,32,7)+.1*vn(wx,y,64,8);
      n=n*(1-.25*Math.abs(la-.35));NV[y*CW+x]=Math.max(0,Math.min(255,(n-.47)*3*255))}}
    M={off:new Int32Array(N*N),lon:new Float32Array(N*N),coff:new Int32Array(N*N),nx:new Float32Array(N*N),ny:new Float32Array(N*N),nz:new Float32Array(N*N)};
    const sl=Math.sin(lat0),cl=Math.cos(lat0);
    for(let y=0;y<N;y++)for(let x=0;x<N;x++){const u=(x-R+.5)/R,v=-(y-R+.5)/R,q=u*u+v*v,i=y*N+x;
      if(q>=1){M.off[i]=-1;continue}const z=Math.sqrt(1-q);const y1=v*cl+z*sl,z1=-v*sl+z*cl;
      const la=Math.asin(y1),lo=Math.atan2(u,z1);M.off[i]=Math.floor((Math.PI/2-la)/Math.PI*(TH-1))*TW;M.lon[i]=lo/(2*Math.PI);
      M.coff[i]=Math.floor((Math.PI/2-la)/Math.PI*(CH-1))*CW;M.nx[i]=u;M.ny[i]=v;M.nz[i]=z}}
  const pts=(p.pontos||[]).map((o,i)=>{const d=H('div',`position:absolute;width:18px;height:18px;margin:-9px 0 0 -9px;border-radius:50%;
      background:radial-gradient(circle,#fff9d8 0%,#ffc548 40%,rgba(255,150,30,0) 72%);opacity:0;z-index:5`,null,el);
    const an=H('div',`position:absolute;width:60px;height:60px;margin:-30px 0 0 -30px;border-radius:50%;border:2px solid rgba(255,210,120,.9);opacity:0;z-index:5`,null,el);
    const l=o.rotulo?H('div',`position:absolute;font-family:${MONT};font-weight:800;font-size:24px;color:#fff;letter-spacing:.06em;
      text-transform:uppercase;text-shadow:0 2px 10px #000;opacity:0;z-index:6;white-space:nowrap;padding-left:46px;
      background:linear-gradient(90deg,rgba(255,255,255,.9) 0,rgba(255,255,255,.9) 34px,rgba(0,0,0,0) 34px) left 50%/100% 2px no-repeat`,o.rotulo,el):null;
    return {o,d,an,l,t0:(ev.pontos!=null?ev.pontos:.8)+i*(p.intervalo||.12)}});
  const txt=manchetes(el,p,ev);selo(el,p.selo,'baixo');
  return t=>{est.forEach((s,i)=>{op(s.e,s.b*(.55+.45*Math.sin(t*2.1+s.ph)));s.e.style.transform=`translateX(${(-t*(3+i%4)).toFixed(1)}px)`});
    if(!M){if(!dia.complete||!dia.naturalWidth||!noite.complete)return;prep()}
    const lonT=.5+((p.lon||0)+t*vel)/360,lonC=lonT+t*.006,D=out.data,[lx,ly,lz]=Ls;
    for(let i=0;i<N*N;i++){const o=i*4;if(M.off[i]<0){D[o+3]=0;continue}
      const nx=M.nx[i],ny=M.ny[i],nz=M.nz[i];let f=M.lon[i]+lonT;f-=Math.floor(f);const tx=(f*TW)|0,s=(M.off[i]+tx)*4;
      let fc=M.lon[i]+lonC;fc-=Math.floor(fc);const cl=NV[M.coff[i]+((fc*CW)|0)]/255;
      const d=nx*lx+ny*ly+nz*lz,dia_=sm(-.16,.22,d),lit=Math.max(0,d)*.95+.12;
      let r=TD[s],gg=TD[s+1],b=TD[s+2];const mar=b>r+18&&b>gg-4?1:0;
      const rz=2*d*nz-lz;const esp=mar*Math.pow(Math.max(0,rz),46)*230; // brilho do sol no mar
      r=r*lit+esp*.95;gg=gg*lit+esp*.9;b=b*lit+esp*.8;
      const cw=cl*(.35+.8*dia_)*255;r=mix(r*(1-cl*.25),cw,cl*.85);gg=mix(gg*(1-cl*.25),cw,cl*.85);b=mix(b*(1-cl*.25),cw*1.02,cl*.85);
      if(p.luzes!==false){const L=Math.max(0,TN[s]-55)*(1-dia_)*(1-cl*.8)*2.2;r+=L;gg+=L*.72;b+=L*.32}
      const fr=Math.pow(1-nz,2.6)*(.25+.75*dia_);r=mix(r,90,fr*.55);gg=mix(gg,150,fr*.6);b=mix(b,255,fr*.7);
      D[o]=r;D[o+1]=gg;D[o+2]=b;D[o+3]=255}
    g.putImageData(out,0,0);
    const zz=ev.zoom!=null?mix(1,2.2,k(t,ev.zoom,ev.zoom+2.4,'inout')):1,sc=raio/R*zz*mix(1,1.04,k(t,0,dur,'inout'));
    const tf=`scale(${sc.toFixed(4)})`;cv.style.transform=tf;halo.style.transform=tf;op(sol,.8+.2*Math.sin(t*.7));
    if(ev.zoom!=null&&t>=ev.zoom)SOM(`gz${p.id}`,'whoosh-slow-soft',-8,ev.zoom);
    const sl=Math.sin(lat0),cl=Math.cos(lat0);
    pts.forEach((q,j)=>{const la=q.o.lat*Math.PI/180,lo=(q.o.lon-(p.lon||0)-t*vel)*Math.PI/180;
      const x=Math.cos(la)*Math.sin(lo),y=Math.sin(la),z=Math.cos(la)*Math.cos(lo);const v=y*cl-z*sl,zv=y*sl+z*cl;
      const X=960+x*R*sc,Y=540-v*R*sc,a=k(t,q.t0,q.t0+.4)*sm(0,.12,zv);
      q.d.style.left=q.an.style.left=X+'px';q.d.style.top=q.an.style.top=Y+'px';op(q.d,a*(.85+.15*Math.sin(t*3+q.t0*9)));
      const ph=(((t-q.t0)%1.6)+1.6)%1.6/1.6;q.an.style.transform=`scale(${(.3+ph*1.4).toFixed(2)})`;op(q.an,a*(1-ph)*.9);
      if(t>=q.t0)SOM(`gp${p.id}_${j}`,'pop-small-in',-6,q.t0);
      if(q.l){q.l.style.left=(X+6)+'px';q.l.style.top=(Y-15)+'px';op(q.l,a)}});
    txt(t)}};

// ---------- MAPA ----------
// params: mapa, geo (lido pelo render), foco [lat,lon], zoom (1.15), inclina (graus no fim, 22), contorno, contorno_rotulo,
// aneis {lat,lon,n,km}, grade, marcadores [{lat,lon,rotulo}], texto/textos, credito
// ev: contorno, grade, aneis, marcador0.., zoom
MODELOS.mapa=(el,p,ev,dur)=>{
  H('div','position:absolute;inset:0;background:#0d1014',null,el);
  const G=p.geo||{lat1:0,lat2:1,lon1:0,lon2:1,largura:2304,altura:1296};const W=G.largura||2304,Hh=G.altura||1296;
  const pers=H('div','position:absolute;inset:0;perspective:1500px;perspective-origin:50% 30%',null,el);
  const box=H('div',`position:absolute;left:${960-W/2}px;top:${540-Hh/2}px;width:${W}px;height:${Hh}px;transform-origin:50% 50%`,null,pers);
  const im=imagem(box,p.mapa);const cvm=canvas(box,W,Hh,`position:absolute;inset:0;width:${W}px;height:${Hh}px`);let pronto=false;
  const sweep=H('div',`position:absolute;inset:0;background:linear-gradient(105deg,rgba(255,255,255,0) 40%,rgba(255,240,210,.16) 50%,rgba(255,255,255,0) 60%);background-size:300% 100%;pointer-events:none`,null,box);
  const xy=(la,lo)=>[(lo-G.lon1)/(G.lon2-G.lon1)*W,(G.lat2-la)/(G.lat2-G.lat1)*Hh];
  const svg=S('svg',{viewBox:`0 0 ${W} ${Hh}`,style:`position:absolute;inset:0;width:${W}px;height:${Hh}px`},box);
  let contorno=null,area=null,brilhoC=null,cpts=[];
  if(p.contorno){cpts=p.contorno.map(c=>xy(c[0],c[1]));const d='M'+cpts.map(q=>q.map(v=>v.toFixed(1)).join(' ')).join('L')+'Z';
    area=S('path',{d,fill:'rgba(255,200,120,.2)',stroke:'none',opacity:0},svg);
    brilhoC=S('path',{d,fill:'none',stroke:'rgba(255,215,150,.35)','stroke-width':14,'stroke-linejoin':'round'},svg);
    contorno=S('path',{d,fill:'none',stroke:'#ffe2a8','stroke-width':3.5,'stroke-linejoin':'round'},svg);contorno._t=tracar(contorno);brilhoC._t=tracar(brilhoC)}
  let grade=[];if(p.grade&&cpts.length){const xs=cpts.map(q=>q[0]),ys=cpts.map(q=>q[1]),pas=p.grade_passo||26;
    const dentro=(x,y)=>{let c=false;for(let i=0,j=cpts.length-1;i<cpts.length;j=i++){const [xi,yi]=cpts[i],[xj,yj]=cpts[j];
      if((yi>y)!==(yj>y)&&x<(xj-xi)*(y-yi)/(yj-yi)+xi)c=!c}return c};
    for(let y=Math.min(...ys);y<Math.max(...ys);y+=pas)for(let x=Math.min(...xs);x<Math.max(...xs);x+=pas){const jx=x+(rnd(x*y)-.5)*8,jy=y+(rnd(x+y*3)-.5)*8;
      if(dentro(jx,jy))grade.push({c:S('circle',{cx:jx,cy:jy,r:2.8,fill:'#ffeac0',opacity:0},svg),o:rnd(jx*7+jy)})}}
  let aneis=[],ondas=[],ctr=null;if(p.aneis){const [cx,cy]=xy(p.aneis.lat,p.aneis.lon);ctr=[cx,cy];const n=p.aneis.n||5,pxkm=W/((G.lon2-G.lon1)*111.32*Math.cos(p.aneis.lat*Math.PI/180));
    const r0=(p.aneis.km||2)*pxkm;
    for(let i=0;i<n;i++)aneis.push(S('ellipse',{cx,cy,rx:(i+1)*r0,ry:(i+1)*r0*.62,fill:'none',stroke:'#fff','stroke-width':2,'stroke-dasharray':i%2?'7 9':'none',opacity:0},svg));
    for(let i=0;i<3;i++)ondas.push(S('ellipse',{cx,cy,rx:r0,ry:r0*.62,fill:'none',stroke:'#9fe0ff','stroke-width':3,opacity:0},svg));
    ondas.r=r0*n;ondas.c=S('circle',{cx,cy,r:7,fill:'#fff',opacity:0},svg)}
  const marc=(p.marcadores||[]).map((m,i)=>{const [x,y]=xy(m.lat,m.lon);const c=S('circle',{cx:x,cy:y,r:9,fill:'none',stroke:'#fff','stroke-width':3,opacity:0},svg);
    const l=H('div',`position:absolute;left:${x-300}px;width:600px;top:${y+18}px;text-align:center;font-family:${MONT};font-weight:800;font-size:${m.tam||28}px;color:#fff;
      letter-spacing:.06em;text-transform:uppercase;text-shadow:0 2px 10px #000;opacity:0`,unid(m.rotulo||''),box);
    return {c,l,t0:ev['marcador'+i]!=null?ev['marcador'+i]:.6+i*.5}});
  const crot=p.contorno_rotulo&&cpts.length?H('div',`position:absolute;left:${cpts.reduce((a,q)=>a+q[0],0)/cpts.length-300}px;width:600px;
    top:${cpts.reduce((a,q)=>a+q[1],0)/cpts.length-16}px;text-align:center;font-family:${MONT};font-weight:800;font-size:30px;color:#fff;letter-spacing:.08em;
    text-shadow:0 2px 10px #000;opacity:0`,p.contorno_rotulo,box):null;
  const [fx,fy]=p.foco?xy(p.foco[0],p.foco[1]):(ctr||[W/2,Hh/2]);box.style.transformOrigin=`${fx}px ${fy}px`;
  gradeCor(el);const txt=manchetes(el,p,ev);selo(el,p.credito||G.credito,'cima');
  const tc=ev.contorno!=null?ev.contorno:.5,tg=ev.grade!=null?ev.grade:tc+1.6,ta=ev.aneis!=null?ev.aneis:.6,zf=p.zoom||1.15,inc=p.inclina!=null?p.inclina:22;
  return t=>{if(!pronto&&im.complete&&im.naturalWidth){cvm.getContext('2d').drawImage(assar(im,'saturate(1.35) contrast(1.18) brightness(1.03)'),0,0,W,Hh);pronto=true}
    const u=k(t,0,dur,'inout');let z=mix(1,zf,u);if(ev.zoom!=null)z*=mix(1,1.35,k(t,ev.zoom,ev.zoom+1.6,'inout'));
    box.style.transform=`rotateX(${(inc*u).toFixed(2)}deg) rotateZ(${(-3*u).toFixed(2)}deg) scale(${z.toFixed(4)})`;
    sweep.style.backgroundPosition=`${(100-u*100).toFixed(1)}% 0`;
    if(contorno){const a=k(t,tc,tc+1.4,'inout');contorno._t(a);brilhoC._t(a);op(area,k(t,tc+1,tc+1.6)*(.8+.2*Math.sin(t*2)));if(t>=tc)SOM(`mc${p.id}`,'writing-marker-tick',-6,tc)}
    if(crot)op(crot,k(t,tc+1.2,tc+1.7));
    grade.forEach(q=>op(q.c,k(t,tg+q.o*1.6,tg+q.o*1.6+.25)*.95));if(grade.length&&t>=tg)SOM(`mg${p.id}`,'shimmer-medium-soft',-8,tg);
    aneis.forEach((a,i)=>op(a,k(t,ta+i*.2,ta+i*.2+.4)*(.6-.07*i)));
    if(ondas.length){if(t>=ta)SOM(`ma${p.id}`,'bass-rumble-short',-8,ta);op(ondas.c,k(t,ta,ta+.3));
      ondas.forEach((o,i)=>{const ph=((t-ta)/2.4+i/3)%1;if(t<ta){op(o,0);return}o.setAttribute('rx',(ondas.r*ph).toFixed(1));o.setAttribute('ry',(ondas.r*ph*.62).toFixed(1));op(o,(1-ph)*.7)})}
    marc.forEach((m,i)=>{op(m.c,k(t,m.t0,m.t0+.3));m.c.setAttribute('r',(9+6*(1-k(t,m.t0,m.t0+.5))).toFixed(1));op(m.l,k(t,m.t0+.1,m.t0+.5));if(t>=m.t0)SOM(`mm${p.id}_${i}`,'pop-small-in',-6,m.t0)});
    txt(t)}};

// ---------- CORTE: bloco de rocha que gira devagar, cidade em miniatura no topo, camadas vivas ----------
// params: vista bloco|frente, camadas [{cor,h,tipo:rocha|areia|cascalho|argila|sal|xisto}], reservatorio, fluido agua|petroleo|nenhum,
// topo (mapa), cidade (true: prédios no topo), pocos [{x,tipo,rotulo}], regua {rotulo}, caverna {x,y,w,h,fluido}, mar, texto/textos, selo
// ev: poco0.., agua, esvaziar, encher, regua
MODELOS.corte=(el,p,ev,dur)=>{
  fundoEscuro(el,'#2b3038');
  const cv=canvas(el);const g=cv.getContext('2d');const sid=p.id*17;
  const cam=p.camadas||[{cor:'#9a9489',h:1,tipo:'rocha'},{cor:'#3b3532',h:.35,tipo:'xisto'},{cor:'#b36a5a',h:.6,tipo:'rocha'},{cor:'#a98c5c',h:.9,tipo:'areia'},{cor:'#5c534d',h:.8,tipo:'rocha'}];
  const frente=p.vista==='frente';
  const tot=cam.reduce((a,c)=>a+(c.h||1),0);
  const TX=p.vista==='frente'?512:256;
  const tex=cam.map((c,i)=>g.createPattern(ruido(TX,TX,sid+i*13+3,hex(c.cor),c.tipo==='areia'||c.tipo==='cascalho'?.32:c.tipo==='sal'?.16:c.tipo==='argila'?.22:.42,c.tipo!=='sal'&&p.vista!=='frente'),'repeat'));
  const texOleo=g.createPattern(ruido(128,128,77,[34,22,16],.55,false),'repeat'),texAgua=g.createPattern(ruido(128,128,91,[30,128,128],.3,false),'repeat');
  const seixo=[0,1,2].map(j=>{const c=document.createElement('canvas'),r=10+j*6;c.width=c.height=r*2+4;const q=c.getContext('2d');
    const gr=q.createRadialGradient(r*.7,r*.6,1,r+2,r+2,r);gr.addColorStop(0,'rgba(255,248,235,.95)');gr.addColorStop(.5,'rgba(190,175,150,.9)');gr.addColorStop(1,'rgba(70,60,50,.9)');
    q.fillStyle=gr;q.beginPath();q.ellipse(r+2,r+2,r,r*.72,0,0,Math.PI*2);q.fill();return c});
  const pebs=[];cam.forEach((c,i)=>{if(c.tipo==='areia'||c.tipo==='cascalho'){for(let j=0;j<(c.tipo==='cascalho'?90:40);j++)pebs.push({i,u:rnd(sid+j*3+i),v:rnd(sid+j*7+i*2),s:Math.floor(rnd(j+i)*3)})}});
  const topo=p.topo?imagem(el,p.topo):null;let topoC=null;
  const res=p.reservatorio!=null?p.reservatorio:Math.min(3,cam.length-1);
  const ond=(x,i)=>Math.sin(x*.004+i*1.7+sid)*10+Math.sin(x*.011+i*3.1)*5;
  const pred=p.cidade?[...Array(p.n_predios||70)].map((_,j)=>{const u=.04+rnd(sid+j*5)*.92,v=.08+rnd(sid+j*9)*.8,alto=rnd(sid+j*13)>.86;
    return {u,v,w:14+rnd(j*3)*20,d:10+rnd(j*7)*12,h:alto?60+rnd(j)*90:12+rnd(j*11)*26,c:['#d8d2c6','#c7b8a5','#e2ddd3','#b9a58f','#9fa7ad'][j%5],
      jan:[...Array(12)].map((_,q)=>rnd(sid+j*31+q)>.55)}}).sort((a,b)=>b.v-a.v):[];
  const pocos=(p.pocos||[]).map((o,i)=>({o,t0:ev['poco'+i]!=null?ev['poco'+i]:.8+i*.9}));
  const rotPoco=pocos.map(q=>q.o.rotulo?H('div',`position:absolute;font-family:${MONT};font-weight:800;font-size:22px;color:#fff;letter-spacing:.06em;
    text-transform:uppercase;text-shadow:0 2px 8px #000;opacity:0;white-space:nowrap`,q.o.rotulo,el):null);
  const reg=p.regua?H('div',`position:absolute;font-family:${MONT};font-weight:800;font-size:24px;color:#fff;letter-spacing:.04em;text-transform:uppercase;text-shadow:0 2px 8px #000;opacity:0;white-space:nowrap`,unid(p.regua.rotulo||''),el):null;
  const parts=[...Array(46)].map((_,j)=>({u:rnd(sid+j*19),v:rnd(sid+j*23),s:.5+rnd(j*3)}));
  const pe=poeira(el,p.id,30);gradeCor(el);const txt=manchetes(el,p,ev);selo(el,p.selo===undefined?'ILUSTRAÇÃO':p.selo,'baixo');
  return t=>{g.clearRect(0,0,1920,1080);const u=k(t,0,dur,'inout');
    // o bloco GIRA: a profundidade da perspectiva muda com o tempo (câmera orbitando)
    const B=frente?{x0:-220,x1:2140,y0:p.mar?300:250,y1:1160,dx:0,dy:0}:{x0:mix(430,470,u),x1:mix(1450,1420,u),y0:470,y1:900,dx:mix(120,235,u),dy:mix(-110,-165,u)};
    const desc=ev.esvaziar!=null?k(t,ev.esvaziar,ev.esvaziar+3,'inout'):0;
    if(ev.esvaziar!=null&&t>=ev.esvaziar)SOM(`ce${p.id}`,'bass-rumble-long',-6,ev.esvaziar);
    const sag=x=>{const c=(B.x0+B.x1)/2,w=(B.x1-B.x0)/2;const q=Math.max(0,1-Math.pow((x-c)/w,2));return desc*q*(frente?80:45)};
    const H0=B.y1-B.y0;
    const lim=x=>{const ys=[];let y=B.y0;for(let i=0;i<=cam.length;i++){let yy=y+(i&&i<cam.length?ond(x,i):0);if(i<=res)yy+=sag(x);ys.push(yy);if(i<cam.length)y+=(cam[i].h||1)/tot*H0}return ys};
    const xs=[];for(let x=B.x0;x<=B.x1+1;x+=20)xs.push(x);const L=xs.map(lim);const jit=y=>(rnd(Math.floor(y/9)+sid)-.5)*12;
    if(!frente){
      const sg=g.createRadialGradient((B.x0+B.x1)/2+B.dx/2,B.y1+30,40,(B.x0+B.x1)/2+B.dx/2,B.y1+30,(B.x1-B.x0)*.75);sg.addColorStop(0,'rgba(0,0,0,.55)');sg.addColorStop(1,'rgba(0,0,0,0)');
      g.fillStyle=sg;g.save();g.translate(0,B.y1+30);g.scale(1,.18);g.translate(0,-(B.y1+30));g.beginPath();g.arc((B.x0+B.x1)/2+B.dx/2,B.y1+30,(B.x1-B.x0)*.75,0,Math.PI*2);g.fill();g.restore();
      for(let i=0;i<cam.length;i++){const a=L[L.length-1][i],b=L[L.length-1][i+1];g.beginPath();g.moveTo(B.x1,a);g.lineTo(B.x1+B.dx,a+B.dy);
        for(let y=a+B.dy;y<b+B.dy;y+=9)g.lineTo(B.x1+B.dx+jit(y),y);g.lineTo(B.x1+B.dx,b+B.dy);g.lineTo(B.x1,b);g.closePath();g.fillStyle=tex[i];g.fill();
        const sh=g.createLinearGradient(B.x1,0,B.x1+B.dx,0);sh.addColorStop(0,'rgba(0,0,0,.35)');sh.addColorStop(1,'rgba(0,0,0,.6)');g.fillStyle=sh;g.fill()}
      const yt=L[0][0];g.save();g.beginPath();g.moveTo(B.x0,yt);xs.forEach((x,j)=>g.lineTo(x,L[j][0]));g.lineTo(B.x1+B.dx,L[L.length-1][0]+B.dy);g.lineTo(B.x0+B.dx,yt+B.dy);g.closePath();g.clip();
      if(topo&&topo.complete&&topo.naturalWidth){if(!topoC)topoC=assar(topo,'saturate(1.3) contrast(1.15)');const W=topoC.width,Hh=topoC.height;
        g.setTransform((B.x1-B.x0)/W,0,-B.dx/Hh,-B.dy/Hh,B.x0+B.dx,yt+B.dy);g.drawImage(topoC,0,0);g.setTransform(1,0,0,1,0,0)}
      else{g.fillStyle='#7a7466';g.fillRect(0,0,1920,1080)}
      const lt=g.createLinearGradient(0,yt+B.dy,0,yt);lt.addColorStop(0,'rgba(255,240,215,.12)');lt.addColorStop(1,'rgba(0,0,0,.08)');g.fillStyle=lt;g.fillRect(0,0,1920,1080);g.restore();
      pred.forEach(b=>{const bx=B.x0+(B.x1-B.x0)*b.u+B.dx*b.v,by=yt+B.dy*b.v+sag(B.x0+(B.x1-B.x0)*b.u);const w=b.w,h=b.h,dd=b.d*.6;
        g.fillStyle='rgba(0,0,0,.35)';g.beginPath();g.moveTo(bx,by);g.lineTo(bx+w,by);g.lineTo(bx+w+h*.35,by-h*.18);g.lineTo(bx+h*.35,by-h*.18);g.closePath();g.fill();
        g.fillStyle=b.c;g.fillRect(bx,by-h,w,h);
        g.beginPath();g.moveTo(bx+w,by);g.lineTo(bx+w+dd,by-dd*.9);g.lineTo(bx+w+dd,by-h-dd*.9);g.lineTo(bx+w,by-h);g.closePath();g.fillStyle=b.c;g.fill();g.fillStyle='rgba(0,0,0,.38)';g.fill();
        g.fillStyle='rgba(255,255,255,.35)';g.beginPath();g.moveTo(bx,by-h);g.lineTo(bx+w,by-h);g.lineTo(bx+w+dd,by-h-dd*.9);g.lineTo(bx+dd,by-h-dd*.9);g.closePath();g.fill();
        const cols=Math.max(1,Math.floor(w/7)),rows=Math.max(1,Math.floor(h/9));g.fillStyle='rgba(255,214,140,.9)';
        for(let r=0;r<rows;r++)for(let c=0;c<cols;c++)if(b.jan[(r*cols+c)%12]){g.globalAlpha=.55+.45*Math.sin(t*.8+r+c+b.u*20);g.fillRect(bx+2+c*7,by-h+3+r*9,3,4)}g.globalAlpha=1})}
    if(p.mar){g.fillStyle='#1f5a66';g.beginPath();g.moveTo(B.x0,B.y0-100);g.lineTo(B.x1,B.y0-100);xs.slice().reverse().forEach((x,j)=>g.lineTo(x,L[L.length-1-j][0]));g.closePath();g.fill();
      g.strokeStyle='rgba(190,240,245,.55)';g.lineWidth=3;g.beginPath();xs.forEach(x=>g.lineTo(x,B.y0-100+Math.sin(x*.02+t*2)*4));g.stroke()}
    g.save();g.beginPath();g.moveTo(B.x0+jit(0),L[0][0]);xs.forEach((x,j)=>g.lineTo(x,L[j][0]));for(let y=L[L.length-1][0];y<B.y1;y+=9)g.lineTo(B.x1+jit(y),y);
    g.lineTo(B.x1,B.y1);g.lineTo(B.x0,B.y1);for(let y=B.y1;y>L[0][0];y-=9)g.lineTo(B.x0+jit(y),y);g.closePath();g.clip();
    for(let i=0;i<cam.length;i++){g.beginPath();xs.forEach((x,j)=>g.lineTo(x,L[j][i]));for(let j=xs.length-1;j>=0;j--)g.lineTo(xs[j],L[j][i+1]);g.closePath();
      g.save();g.translate(Math.sin(i*1.3)*40,0);g.fillStyle=tex[i];g.fill();g.restore();
      const ya=L[0][i],yb=L[0][i+1];const lg=g.createLinearGradient(0,ya,0,yb);lg.addColorStop(0,'rgba(255,245,225,.13)');lg.addColorStop(.25,'rgba(0,0,0,0)');lg.addColorStop(1,'rgba(0,0,0,.28)');g.fillStyle=lg;g.fill();
      if(i===res&&p.fluido!=='nenhum'){g.save();g.clip();const fa=ev.agua!=null?k(t,ev.agua,ev.agua+3.2,'inout'):0;const xa=B.x0+(B.x1-B.x0)*fa;
        const agua=p.fluido==='agua';g.globalAlpha=.82;g.fillStyle=agua?texAgua:texOleo;g.fillRect(agua?0:xa,0,1920,1080);
        if(fa>0){g.fillStyle=texAgua;g.beginPath();g.moveTo(-10,0);for(let y=0;y<=1080;y+=20)g.lineTo(xa+Math.sin(y*.05+t*3)*14,y);g.lineTo(-10,1080);g.closePath();g.fill();
          g.strokeStyle='rgba(200,255,250,.6)';g.lineWidth=3;g.beginPath();for(let y=0;y<=1080;y+=20)g.lineTo(xa+Math.sin(y*.05+t*3)*14,y);g.stroke();if(t>=ev.agua)SOM(`ca${p.id}`,'whoosh-slow-medium',-8,ev.agua)}
        g.globalCompositeOperation='lighter';for(let j=0;j<9;j++){const cx=(j*260+t*40*(j%2?1:-.6)+3000)%2300-200,cy=mix(ya,yb,.3+.4*rnd(j+sid))+Math.sin(t+j)*12;
          const cg=g.createRadialGradient(cx,cy,0,cx,cy,140);cg.addColorStop(0,agua?'rgba(140,255,240,.12)':'rgba(255,190,120,.07)');cg.addColorStop(1,'rgba(0,0,0,0)');g.fillStyle=cg;g.fillRect(cx-140,cy-140,280,280)}
        g.globalCompositeOperation='source-over';g.globalAlpha=1;const alvo=pocos.length?B.x0+(B.x1-B.x0)*pocos[0].o.x:null;
        const puxa=desc>0||(pocos.length&&t>pocos[0].t0+1.6);
        parts.forEach((q,j)=>{let x=B.x0+(B.x1-B.x0)*q.u,y=mix(ya,yb,.15+.7*q.v);if(alvo!=null&&puxa){const f=((t*.25*q.s+q.u)%1);x=mix(x,alvo,f);y=mix(y,ya+10,f*f)}
          else x+=Math.sin(t*.6+j)*12;g.fillStyle=agua?'rgba(210,255,250,.55)':'rgba(255,220,170,.4)';g.fillRect(x,y,3,3)});
        g.restore()}
      pebs.filter(q=>q.i===i).forEach(q=>{const x=B.x0+(B.x1-B.x0)*q.u,y=mix(L[0][i],L[0][i+1],.1+.8*q.v);g.drawImage(seixo[q.s],x,y)});
      g.strokeStyle='rgba(255,240,220,.16)';g.lineWidth=2;g.beginPath();xs.forEach((x,j)=>g.lineTo(x,L[j][i]+1.5));g.stroke();
      g.strokeStyle='rgba(0,0,0,.45)';g.lineWidth=2;g.beginPath();xs.forEach((x,j)=>g.lineTo(x,L[j][i]));g.stroke()}
    g.restore();
    if(frente&&p.cidade){ // vista de frente: silhueta da cidade em cima, que desce junto
      pred.slice(0,40).forEach((b,j)=>{const x=B.x0+(B.x1-B.x0)*(j/40)+20,y=L[Math.min(L.length-1,Math.round((x-B.x0)/20))][0],h=b.h*1.4,w=36+b.w;
        g.fillStyle=['#2b2f36','#353a42','#24282e'][j%3];g.fillRect(x,y-h,w,h);g.fillStyle='rgba(255,210,140,.85)';
        for(let r=0;r<Math.floor(h/14);r++)for(let c=0;c<Math.floor(w/12);c++)if(b.jan[(r*3+c)%12])g.fillRect(x+4+c*12,y-h+6+r*14,4,6)})}
    if(p.ruinas){const R=p.ruinas,ci=Math.min(R.camada!=null?R.camada:cam.length-1,cam.length-1),ya=L[0][ci],yb=L[0][ci+1],cx=B.x0+(B.x1-B.x0)*(R.x||.5),
        hh=(yb-ya)*.78,base=yb-(yb-ya)*.06,lw=(R.largura||520);g.save();g.globalAlpha=1;g.fillStyle=R.cor||'#8a7a64';g.shadowColor='rgba(0,0,0,.45)';g.shadowBlur=0;
      g.fillRect(cx-lw/2,base-hh*.12,lw,hh*.12);for(let j=0;j<6;j++){const x=cx-lw/2+20+j*(lw-60)/5,hc=hh*(j===4?.55:.82);g.fillRect(x,base-hh*.12-hc,26,hc);g.fillRect(x-8,base-hh*.12-hc-12,42,12)}
      g.beginPath();g.moveTo(cx-lw/2-10,base-hh*.94);g.lineTo(cx-lw*.1,base-hh*.94);g.lineTo(cx-lw*.02,base-hh*.86);g.lineTo(cx-lw/2-10,base-hh*.86);g.fill();
      g.fillRect(cx+lw*.25,base-hh*.12-hh*.3,lw*.25,hh*.3);g.globalAlpha=.25;g.fillStyle='#fff';for(let j=0;j<6;j++){const x=cx-lw/2+20+j*(lw-60)/5;g.fillRect(x,base-hh*.12-hh*(j===4?.55:.82),6,hh*(j===4?.55:.82))}g.restore()}
    if(p.caverna&&p.caverna.forma==='corpo'){const c=p.caverna,cx=B.x0+(B.x1-B.x0)*(c.x||.5),cy=B.y0+H0*(c.y||.6),W=(B.x1-B.x0)*(c.w||.2);
      // vazio deixado por um corpo na cinza (silhueta genérica, deitada de lado) que o gesso preenche (ev.gesso)
      const OSS=[[-.38,-.01,-.08,.03,.16],[-.08,.03,.14,-.07,.12],[.14,-.07,.31,.04,.085],[.31,.04,.38,.05,.05],[-.06,.06,.17,.01,.1],[.17,.01,.33,.1,.075],[.33,.1,.39,.1,.045],
        [-.33,-.02,-.22,-.11,.065],[-.22,-.11,-.39,-.14,.055],[-.39,-.14,-.43,-.15,.045],[-.4,-.02,-.36,0,.08]];
      const corpo=(cor,ex)=>{g.strokeStyle=cor;g.fillStyle=cor;g.lineCap='round';OSS.forEach(([a,b,c2,d,w])=>{g.lineWidth=(w+ex)*W;g.beginPath();g.moveTo(cx+a*W,cy+b*W);g.lineTo(cx+c2*W,cy+d*W);g.stroke()});
        g.beginPath();g.arc(cx-.45*W,cy-.05*W,(.07+ex/2)*W,0,Math.PI*2);g.fill()};
      const gs=ev.gesso!=null?k(t,ev.gesso,ev.gesso+2.6,'inout'):0;
      corpo('rgba(255,240,220,.28)',.014);corpo('#0d0907',0);
      if(gs>0){const yTop=cy+W*.2-gs*W*.44;g.save();g.beginPath();g.moveTo(cx-W*.6,cy+W*.4);for(let x=-.6;x<=.6;x+=.02)g.lineTo(cx+x*W,yTop+Math.sin(x*30+t*4)*3);g.lineTo(cx+W*.6,cy+W*.4);g.closePath();g.clip();
        corpo('#ece6da',0);g.restore();g.save();g.beginPath();g.rect(cx-W*.6,cy+W*.03,W*1.2,W*.4);g.clip();g.globalAlpha=gs*.35;corpo('#9c917e',-.02);g.globalAlpha=1;g.restore();if(t>=ev.gesso)SOM(`cg${p.id}`,'whoosh-slow-medium',-10,ev.gesso)}}
    else if(p.caverna){const c=p.caverna,cx=B.x0+(B.x1-B.x0)*(c.x||.5),cy=B.y0+H0*(c.y||.55),w=(B.x1-B.x0)*(c.w||.08),h=H0*(c.h||.4);
      g.save();g.beginPath();g.ellipse(cx,cy,w/2,h/2,0,0,Math.PI*2);g.fillStyle='#120d0a';g.fill();g.clip();
      const nv=ev.encher!=null?k(t,ev.encher,ev.encher+3,'inout'):(c.nivel||0);g.fillStyle=c.fluido==='agua'?'#2a8a84':'#3a2618';g.fillRect(cx-w,cy+h/2-h*nv+Math.sin(t*2)*2,w*2,h*nv);g.restore();
      g.strokeStyle='rgba(255,255,255,.3)';g.lineWidth=3;g.beginPath();g.ellipse(cx,cy,w/2,h/2,0,0,Math.PI*2);g.stroke()}
    pocos.forEach((q,i)=>{const x=B.x0+(B.x1-B.x0)*q.o.x+(frente?0:B.dx*.5),jj=Math.max(0,Math.min(Math.round((B.x0+(B.x1-B.x0)*q.o.x-B.x0)/20),L.length-1));
      const yA=L[jj][0]+(frente?0:B.dy*.5),yB=L[jj][res]+30+(frente?0:B.dy*.5);const a=k(t,q.t0,q.t0+1.6,'inout');const yb=mix(yA,yB,a);
      if(t>=q.t0)SOM(`cp${p.id}_${i}`,'riser-1s-soft',-10,q.t0);
      const inj=q.o.tipo==='injetor';const pg=g.createLinearGradient(x-7,0,x+7,0);pg.addColorStop(0,inj?'#2c8fa0':'#8d8880');pg.addColorStop(.5,inj?'#8be8f5':'#f2eee8');pg.addColorStop(1,inj?'#1d6672':'#6b665f');
      g.fillStyle=pg;g.fillRect(x-7,yA-70,14,yb-yA+70);g.fillStyle='#2a2a2a';g.fillRect(x-20,yA-82,40,16);
      if(a>=1){const pul=(t*2)%1;g.strokeStyle=inj?`rgba(120,230,245,${1-pul})`:`rgba(255,220,160,${1-pul})`;g.lineWidth=3;g.beginPath();g.arc(x,yb,10+pul*40,0,Math.PI*2);g.stroke()}
      const r=rotPoco[i];if(r){r.style.left=(x+22)+'px';r.style.top=(yA-104)+'px';op(r,k(t,q.t0,q.t0+.4))}});
    if(reg){const tr0=ev.regua!=null?ev.regua:.6,x=B.x0+(frente?200:-48),a=k(t,tr0,tr0+.8,'inout'),y0=L[0][0],y1=mix(y0,L[0][res+1],a);
      if(a>0){
      g.strokeStyle='rgba(255,255,255,.9)';g.lineWidth=2;g.beginPath();g.moveTo(x,y0);g.lineTo(x,y1);g.moveTo(x-10,y0);g.lineTo(x+10,y0);g.moveTo(x-10,y1);g.lineTo(x+10,y1);
      for(let j=1;j<6;j++){const yy=mix(y0,y1,j/6);g.moveTo(x-5,yy);g.lineTo(x+5,yy)}g.stroke();reg.style.left=(x+18)+'px';reg.style.top=((y0+y1)/2-16)+'px';}op(reg,a);if(t>=tr0)SOM(`cr${p.id}`,'data-tick',-8,tr0)}
    pe(t);txt(t)}};

// ---------- GRÃOS ----------
// params: fluido petroleo|agua|vazio, n, escala {rotulo}, presas (gotas de petróleo que ficam), texto/textos, selo
// ev: agua, espreme
MODELOS.graos=(el,p,ev,dur)=>{
  const cv=canvas(el);const g=cv.getContext('2d');const sid=p.id*101;const n=p.n||64;
  const CORES=[['#f4ede0','#cdbfa8','#6f6252'],['#efe2cf','#d2b893','#6a5640'],['#f0d9cc','#d6a58c','#6d4a3c'],['#cfc8bd','#8f877c','#3e3933'],['#f6f1e6','#ddd3bf','#7a6f5e']];
  function sprite(R,s,borr){const c=document.createElement('canvas');c.width=c.height=Math.ceil(R*2.6);const q=c.getContext('2d');q.translate(c.width/2,c.height/2);
    if(borr)q.filter=`blur(${borr}px)`;const pts=[...Array(13)].map((_,i)=>{const a=i/13*Math.PI*2,rr=R*(.8+rnd(s+i*3)*.26);return [Math.cos(a)*rr,Math.sin(a)*rr]});
    const sh=q.createRadialGradient(R*.1,R*.14,R*.55,R*.1,R*.14,R*1.2);sh.addColorStop(0,'rgba(0,0,0,.55)');sh.addColorStop(1,'rgba(0,0,0,0)');q.fillStyle=sh;q.fillRect(-R*1.3,-R*1.3,R*2.6,R*2.6);
    q.beginPath();pts.forEach((v,i)=>{const w=pts[(i+1)%13],mx=(v[0]+w[0])/2,my=(v[1]+w[1])/2;i?q.quadraticCurveTo(v[0],v[1],mx,my):q.moveTo(mx,my)});q.closePath();
    const [c0,c1,c2]=CORES[Math.floor(rnd(s+77)*CORES.length)];const rg=q.createRadialGradient(-R*.38,-R*.42,R*.05,0,0,R*1.12);rg.addColorStop(0,c0);rg.addColorStop(.55,c1);rg.addColorStop(1,c2);q.fillStyle=rg;q.fill();
    q.save();q.clip();for(let i=0;i<90;i++){q.fillStyle=`rgba(${rnd(s+i)>.5?'255,255,255':'50,40,30'},${(.04+rnd(s+i*5)*.12).toFixed(2)})`;q.fillRect((rnd(s+i*7)-.5)*2*R,(rnd(s+i*11)-.5)*2*R,1+rnd(i)*5,1+rnd(i+3)*3)}
      q.strokeStyle='rgba(60,45,35,.45)';q.lineWidth=1.4;for(let i=0;i<3;i++){q.beginPath();let x=(rnd(s+i*13)-.5)*R,y=(rnd(s+i*17)-.5)*R;q.moveTo(x,y);for(let j=0;j<4;j++){x+=(rnd(s+i*5+j)-.5)*R*.6;y+=(rnd(s+i*9+j)-.5)*R*.6;q.lineTo(x,y)}q.stroke()}
      const hl=q.createRadialGradient(-R*.42,-R*.48,0,-R*.42,-R*.48,R*.45);hl.addColorStop(0,'rgba(255,255,255,.55)');hl.addColorStop(1,'rgba(255,255,255,0)');q.fillStyle=hl;q.fillRect(-R,-R,R*2,R*2);q.restore();
    q.strokeStyle='rgba(30,22,16,.55)';q.lineWidth=2;q.stroke();return c}
  const camada=(qt,esc,borr,esc2)=>{const out=[],cols=Math.ceil(Math.sqrt(qt*16/9)),rows=Math.ceil(qt/cols);
    for(let r=0;r<=rows;r++)for(let c=0;c<=cols;c++){const s=sid+r*97+c*13+esc*1000;const x=(c+.5+(rnd(s)-.5)*.6)*1920/cols,y=(r+.5+(rnd(s+1)-.5)*.6)*1080/rows;
      const R=(Math.min(1920/cols,1080/rows)*.52)*(.8+rnd(s+2)*.36)*esc2;out.push({x,y,sp:sprite(R,s,borr),r:rnd(s+5)*Math.PI*2,dr:(rnd(s+6)-.5)*.04,esc})}return out};
  const fundo=camada(Math.round(n*1.6),.5,3,.55),meio=camada(n,1,0,1),frente=[...Array(6)].map((_,j)=>{const s=sid+j*991;
    return {x:[120,1800,300,1650,960,60][j],y:[110,980,1010,90,1100,560][j],sp:sprite(220+rnd(s)*80,s,14),r:rnd(s)*6,dr:.02,esc:1.8}});
  const presas=p.presas!==false?meio.filter((_,j)=>rnd(sid+j*3)>.72).map((q,j)=>({q,a:rnd(j+sid)*Math.PI*2,s:.4+rnd(j*7)*.5})):[];
  const esc=p.escala?H('div',`position:absolute;left:0;right:0;top:830px;text-align:center;font-family:${MONT};font-weight:800;font-size:26px;color:#fff;letter-spacing:.08em;text-transform:uppercase;text-shadow:0 2px 8px #000;opacity:0;z-index:16`,
    `<div style="width:420px;height:3px;background:#fff;margin:0 auto 14px;box-shadow:0 0 6px #000"></div>${unid(p.escala.rotulo||'')}`,el):null;
  const bolhas=[...Array(40)].map((_,j)=>({x:rnd(sid+j)*1920,y:rnd(sid+j*3)*1080,v:10+rnd(j*7)*30,r:1.5+rnd(j)*3}));
  gradeCor(el);const txt=manchetes(el,p,ev);selo(el,p.selo===undefined?'ILUSTRAÇÃO':p.selo,'baixo');
  const fluido=p.fluido||'petroleo';
  return t=>{const fa=ev.agua!=null?k(t,ev.agua,ev.agua+3,'inout'):(fluido==='agua'?1:0),es=ev.espreme!=null?k(t,ev.espreme,ev.espreme+2.5,'inout'):0;
    if(ev.agua!=null&&t>=ev.agua)SOM(`ga${p.id}`,'whoosh-slow-soft',-8,ev.agua);if(ev.espreme!=null&&t>=ev.espreme+1.2)SOM(`ge${p.id}`,'impact-deep-soft',-6,ev.espreme+1.2);
    const z=1+.07*k(t,0,dur,'inout'),rot=(p.id%2?1:-1)*1.5*k(t,0,dur,'inout');
    g.fillStyle=fluido==='vazio'?'#15110e':'#26180f';g.fillRect(0,0,1920,1080);
    if(fa>0){const xa=fa>=1?2400:-300+2700*fa;const ag=g.createLinearGradient(0,0,0,1080);ag.addColorStop(0,'#2f9d95');ag.addColorStop(1,'#1d6e6a');g.fillStyle=ag;g.fillRect(0,0,Math.max(0,xa-200),1080);
      const fr=g.createLinearGradient(xa-200,0,xa,0);fr.addColorStop(0,'#2a8f89');fr.addColorStop(1,'rgba(42,143,137,0)');g.fillStyle=fr;g.fillRect(xa-200,0,200,1080)}
    g.globalCompositeOperation='lighter';for(let j=0;j<10;j++){const cx=(j*230+t*(25+j*4)+2000)%2300-190,cy=(j*137+Math.sin(t*.4+j)*90)%1080;
      const cg=g.createRadialGradient(cx,cy,0,cx,cy,180);cg.addColorStop(0,fa>.5?'rgba(150,255,240,.10)':'rgba(255,170,90,.07)');cg.addColorStop(1,'rgba(0,0,0,0)');g.fillStyle=cg;g.fillRect(cx-180,cy-180,360,360)}
    g.globalCompositeOperation='source-over';
    g.save();g.translate(960,540);g.rotate(rot*Math.PI/180);g.scale(z,z);g.translate(-960,-540);
    const des=(o,par)=>{const x=mix(o.x,960+(o.x-960)*.9,es)+Math.sin(t*.3+o.r)*4*par,y=mix(o.y,540+(o.y-540)*.9,es)-t*3*par,s=1+es*.1;
      g.save();g.translate(x,y);g.rotate(o.r+t*o.dr);g.scale(s,s);g.drawImage(o.sp,-o.sp.width/2,-o.sp.height/2);g.restore()};
    g.globalAlpha=.55;fundo.forEach(o=>des(o,.5));g.globalAlpha=1;
    bolhas.forEach(b=>{const y=(b.y-t*b.v+1080*9)%1080;g.fillStyle=fa>.5?'rgba(220,255,250,.35)':'rgba(255,225,190,.22)';g.beginPath();g.arc(b.x+Math.sin(t+b.y)*6,y,b.r,0,Math.PI*2);g.fill()});
    meio.forEach(o=>des(o,1));
    if(fa>0)presas.forEach(d=>{const o=d.q,x=mix(o.x,960+(o.x-960)*.9,es)+Math.cos(d.a)*o.sp.width*.33,y=mix(o.y,540+(o.y-540)*.9,es)+Math.sin(d.a)*o.sp.width*.3-t*3;
      g.fillStyle='rgba(30,18,10,.9)';g.beginPath();g.ellipse(x,y,18*d.s+6,10*d.s+4,d.a,0,Math.PI*2);g.fill();g.fillStyle='rgba(255,230,190,.35)';g.beginPath();g.ellipse(x-4,y-3,5*d.s,2.5*d.s,d.a,0,Math.PI*2);g.fill()});
    g.globalAlpha=.85;frente.forEach(o=>des(o,1.8));g.globalAlpha=1;g.restore();
    if(esc)op(esc,k(t,.6,1.1));txt(t)}};

// ---------- GRÁFICO DE LINHA ----------
// params: titulo, serie, x, y, y_rotulo, y_unid, marca {x,rotulo}, destaque, fonte, cor, contador ('{v} m': valor que acompanha o ponto)
MODELOS.grafico_linha=(el,p,ev,dur)=>{
  fundoEscuro(el,'#1d2026');const X0=360,X1=1600,Y0=330,Y1=790;const [xa,xb,xp]=p.x||[0,10,2],[ya,yb,yp]=p.y||[0,10,2];
  const px=x=>X0+(x-xa)/(xb-xa)*(X1-X0),py=y=>Y0+(yb-y)/(yb-ya)*(Y1-Y0);const svg=S('svg',{viewBox:'0 0 1920 1080'},el);
  const df=S('defs',{},svg);const lgA=S('linearGradient',{id:'ga'+p.id,x1:0,y1:0,x2:0,y2:1},df);const cor=p.cor||'#f6b84c';
  S('stop',{offset:'0%','stop-color':cor,'stop-opacity':.35},lgA);S('stop',{offset:'100%','stop-color':cor,'stop-opacity':0},lgA);
  const cp=S('clipPath',{id:'gc'+p.id},df);const cr=S('rect',{x:X0-10,y:0,width:0,height:1080},cp);
  const tit=H('div',`position:absolute;left:0;right:0;top:186px;text-align:center;font-family:${MONT};font-weight:800;font-size:46px;color:#fff;letter-spacing:.03em;text-transform:uppercase;opacity:0`,unid(p.titulo||''),el);
  for(let y=ya;y<=yb+1e-9;y+=yp){S('line',{x1:X0,x2:X1,y1:py(y),y2:py(y),stroke:'rgba(255,255,255,.12)','stroke-width':2,'stroke-dasharray':'2 8'},svg);
    const lab=(p.y_rotulo||'{v}').replace('{v}',+y.toFixed(2))+(p.y_unid?' '+p.y_unid.replace('{f}',Math.round(y*3.28)):'');
    H('div',`position:absolute;left:${X0-260}px;width:240px;top:${py(y)-15}px;text-align:right;font-family:${MONT};font-size:24px;color:rgba(255,255,255,.8)`,unid(lab),el)}
  for(let x=xa;x<=xb+1e-9;x+=xp)H('div',`position:absolute;left:${px(x)-60}px;width:120px;top:${Y0-52}px;text-align:center;font-family:${MONT};font-size:24px;color:rgba(255,255,255,.8)`,String(x),el);
  const s=p.serie||[[xa,ya],[xb,yb]];const P2=s.map(v=>[px(v[0]),py(v[1])]);
  let d=`M${P2[0][0]} ${P2[0][1]}`;for(let i=1;i<P2.length;i++){const p0=P2[i-2]||P2[i-1],p1=P2[i-1],p2=P2[i],p3=P2[i+1]||p2;
    d+=` C${p1[0]+(p2[0]-p0[0])/6} ${p1[1]+(p2[1]-p0[1])/6} ${p2[0]-(p3[0]-p1[0])/6} ${p2[1]-(p3[1]-p1[1])/6} ${p2[0]} ${p2[1]}`}
  const yz=py(Math.max(ya,Math.min(yb,0)));S('path',{d:d+` L${P2[P2.length-1][0]} ${yz} L${P2[0][0]} ${yz}Z`,fill:`url(#ga${p.id})`,'clip-path':`url(#gc${p.id})`},svg);
  const halo=S('path',{d,fill:'none',stroke:cor,'stroke-width':16,opacity:.16,'stroke-linecap':'round'},svg),lin=S('path',{d,fill:'none',stroke:cor,'stroke-width':4.5,'stroke-linecap':'round'},svg);
  const th=tracar(halo),tl=tracar(lin);const dot=S('circle',{r:9,fill:'#fff',stroke:cor,'stroke-width':4,opacity:0},svg),anel=S('circle',{r:9,fill:'none',stroke:cor,'stroke-width':2,opacity:0},svg);const L=lin.getTotalLength();
  const cont=p.contador?H('div',`position:absolute;font-family:${MONT};font-weight:800;font-size:30px;color:#fff;text-shadow:0 2px 8px #000;opacity:0;white-space:nowrap`,'',el):null;
  let mk=null;if(p.marca){const mx=px(p.marca.x);let my=py(s[s.length-1][1]);for(let i=1;i<s.length;i++)if(s[i][0]>=p.marca.x){const a=(p.marca.x-s[i-1][0])/(s[i][0]-s[i-1][0]);my=py(mix(s[i-1][1],s[i][1],a));break}
    mk=S('circle',{cx:mx,cy:my,r:16,fill:'none',stroke:'#fff','stroke-width':3,opacity:0},svg)}
  const dest=p.destaque?H('div',`position:absolute;left:0;right:0;top:852px;text-align:center;font-family:${MONT};font-weight:800;font-size:48px;color:#fff;text-transform:uppercase;opacity:0`,unid(p.destaque),el):null;
  if(p.fonte)H('div',`position:absolute;right:120px;top:${Y1+42}px;font-family:${MONT};font-size:20px;color:rgba(255,255,255,.55)`,(p.fonte_rotulo||'Fonte:')+' '+p.fonte,el);
  const pe=poeira(el,p.id,18,'rgba(255,220,160,.8)');
  const tl0=ev.linha!=null?ev.linha:.6,tld=p.duracao_linha||Math.min(4,Math.max(2,dur*.45));
  return t=>{op(tit,k(t,0,.5));const a=k(t,tl0,tl0+tld,'inout');tl(a);th(a);const q=lin.getPointAtLength(L*a);cr.setAttribute('width',Math.max(0,q.x-X0+10));
    dot.setAttribute('cx',q.x);dot.setAttribute('cy',q.y);anel.setAttribute('cx',q.x);anel.setAttribute('cy',q.y);op(dot,a>0?1:0);const ph=(t*1.4)%1;anel.setAttribute('r',9+ph*26);op(anel,a>0?(1-ph)*.8:0);
    if(t>=tl0){SOM(`gl${p.id}`,'riser-2s-soft',-10,tl0);for(let j=0;j<6;j++)if(a>=j/6)SOM(`gt${p.id}_${j}`,'data-tick',-14,tl0+tld*j/6)}
    if(cont){const vx=xa+(q.x-X0)/(X1-X0)*(xb-xa),vy=yb-(q.y-Y0)/(Y1-Y0)*(yb-ya);cont.textContent=p.contador.replace('{v}',vy.toFixed(1).replace('.',',')).replace('{x}',Math.round(vx));
      cont.style.left=(q.x+22)+'px';cont.style.top=(q.y-48)+'px';op(cont,a>0?1:0)}
    if(mk){const tm=ev.marca!=null?ev.marca:tl0+tld+.3;op(mk,k(t,tm,tm+.3));mk.setAttribute('r',(16+8*(1-k(t,tm,tm+.5))).toFixed(1))}
    if(dest){const td=ev.destaque!=null?ev.destaque:tl0+tld*.6;op(dest,k(t,td,td+.4));if(t>=td)SOM(`gd${p.id}`,'impact-light-soft',-6,td)}pe(t)}};

// ---------- LIVRO ----------
MODELOS.livro=(el,p,ev,dur)=>{
  H('div','position:absolute;inset:0;background:radial-gradient(ellipse at 50% 38%,#6a1a1f 0%,#2a080b 70%,#120305 100%)',null,el);
  H('div','position:absolute;inset:0;opacity:.18;background:repeating-linear-gradient(8deg,rgba(0,0,0,.6) 0 3px,rgba(0,0,0,0) 3px 22px)',null,el);
  const cena=H('div','position:absolute;inset:0;perspective:1600px',null,el);
  const liv=H('div',`position:absolute;left:330px;top:200px;width:1260px;height:760px;transform-origin:50% 60%;box-shadow:0 70px 110px rgba(0,0,0,.65);transform-style:preserve-3d`,null,cena);
  const pg=(lado)=>H('div',`position:absolute;top:0;${lado}:0;width:630px;height:760px;background:linear-gradient(${lado==='left'?'90deg':'270deg'},#cfc4ad 0%,#ebe3d1 10%,#f6f0e3 60%,#efe7d6 100%);
    ${lado==='left'?'border-radius:10px 0 0 10px':'border-radius:0 10px 10px 0'}`,null,liv);
  const esq=pg('left'),dir=pg('right');
  H('div','position:absolute;left:622px;top:0;width:16px;height:760px;background:linear-gradient(90deg,rgba(0,0,0,0),rgba(0,0,0,.28),rgba(0,0,0,0))',null,liv);
  // 2026-12-27 (dono: "na hora que dá zoom no livro podia virar uma página"): a página da direita vira (3D, com sombra
  // que corre e curva), o verso dela vira a nova página da esquerda (título) e revela a figura. ev.virar (padrão 0,35 s);
  // "virar": false desliga.
  const virar=p.virar!==false,tv=ev.virar!=null?ev.virar:.35;
  const linhas=(alvo,n,sem,top)=>{for(let i=0;i<n;i++)H('div',`position:absolute;left:70px;top:${(top||170)+i*34}px;width:${380+rnd(i+sem)*100}px;height:9px;background:rgba(60,60,60,.25);border-radius:4px`,null,alvo)};
  const folha=virar?H('div','position:absolute;left:630px;top:0;width:630px;height:760px;transform-origin:0 50%;transform-style:preserve-3d;z-index:5',null,liv):null;
  const face=(f,verso)=>H('div',`position:absolute;inset:0;backface-visibility:hidden;-webkit-backface-visibility:hidden;${verso?'transform:rotateY(180deg);':''}
    background:linear-gradient(${verso?'90deg':'270deg'},#cfc4ad 0%,#ebe3d1 10%,#f6f0e3 60%,#efe7d6 100%);border-radius:${verso?'10px 0 0 10px':'0 10px 10px 0'};overflow:hidden`,null,f);
  const frente=virar?face(folha,false):null,verso=virar?face(folha,true):esq;
  if(virar){linhas(esq,17,40,70);linhas(frente,12,80,70);H('div','position:absolute;left:70px;top:500px;width:470px;height:170px;background:rgba(120,100,80,.18);border-radius:6px',null,frente)}
  const sombraF=virar?H('div','position:absolute;inset:0;pointer-events:none;background:linear-gradient(270deg,rgba(0,0,0,.35),rgba(0,0,0,0) 60%);opacity:0',null,frente):null;
  const sombraV=virar?H('div','position:absolute;inset:0;pointer-events:none;background:linear-gradient(90deg,rgba(0,0,0,.35),rgba(0,0,0,0) 60%);opacity:0',null,verso):null;
  const sombraPg=virar?H('div','position:absolute;left:630px;top:0;width:630px;height:760px;pointer-events:none;z-index:4;background:linear-gradient(90deg,rgba(0,0,0,.45),rgba(0,0,0,0));opacity:0',null,liv):null;
  H('div',`position:absolute;left:70px;top:70px;font-family:Georgia,serif;font-size:46px;color:#2b2b2b;font-style:italic`,p.titulo_pagina||'O petróleo',verso);
  H('div',`position:absolute;left:70px;top:132px;font-family:${MONT};font-size:15px;color:#9a2a22;letter-spacing:.2em`,p.capitulo||'CAPÍTULO 4',verso);
  linhas(verso,14,0);
  const svg=S('svg',{viewBox:'0 0 630 760',style:'position:absolute;inset:0;width:630px;height:760px'},dir);
  if(p.imagem){const im=H('img','position:absolute;left:50px;top:90px;width:530px;height:420px;object-fit:cover',null,dir);im.src=p.imagem}
  else{const camadasLivro=!['volcan','tonneau','estilos','curva'].includes(p.diagrama);if(camadasLivro)['#dcb88e','#c99a6b','#b5835c','#a57250'].forEach((c,i)=>S('path',{d:`M40 ${260+i*70} Q315 ${235+i*70} 590 ${262+i*70} L590 ${330+i*70} Q315 ${305+i*70} 40 ${332+i*70}Z`,fill:c},svg));
    if(camadasLivro)S('ellipse',{cx:330,cy:470,rx:180,ry:48,fill:'#1d1714'},svg);
    if(p.diagrama==='volcan'){S('path',{d:'M60 470 L260 150 L330 150 L560 470Z',fill:'#8a7a6a'},svg);S('path',{d:'M260 150 Q295 120 330 150',fill:'#5a4a3a'},svg);
      S('path',{d:'M295 150 C300 260 250 330 230 470 L300 470 C310 360 330 260 305 150Z',fill:'#d2452c'},svg);[[200,100],[300,60],[400,95]].forEach(([x,y])=>S('circle',{cx:x,cy:y,r:34,fill:'#9a9590',opacity:.7},svg));
      S('rect',{x:380,y:430,width:150,height:40,fill:'#c9b089'},svg);[390,425,460,495].forEach(x=>S('rect',{x,y:400,width:22,height:30,fill:'#a8865c'},svg))}
    else if(p.diagrama==='curva'){S('path',{d:'M80 120 L80 470 L580 470',fill:'none',stroke:'#444','stroke-width':3},svg);
      S('path',{d:'M82 140 C110 330 150 380 230 400 S420 425 575 430',fill:'none',stroke:'#9a2a22','stroke-width':6,'stroke-linecap':'round'},svg);
      [[82,140],[110,290],[160,360],[300,405],[575,430]].forEach(([x,y])=>S('circle',{cx:x,cy:y,r:7,fill:'#9a2a22'},svg))}
    else if(p.diagrama==='estilos'){['👁️','👂','✋'].forEach((e,i)=>{const cx=130+i*185;S('circle',{cx,cy:300,r:78,fill:['#c9d8e8','#e8d9c0','#d8e8c9'][i],stroke:'#555','stroke-width':3},svg);
      const tx=S('text',{x:cx,y:328,'text-anchor':'middle','font-size':76},svg);tx.textContent=e})}
    else if(p.diagrama==='tonneau'){S('ellipse',{cx:315,cy:470,rx:200,ry:30,fill:'#c9a77a'},svg);S('path',{d:'M200 250 Q170 340 200 430 L420 430 Q450 340 420 250Z',fill:'#8b5a32',stroke:'#4a2e18','stroke-width':4},svg);
      [280,340,400].forEach(y=>S('path',{d:`M${y===340?178:192} ${y} L${y===340?452:438} ${y}`,stroke:'#3a3a3a','stroke-width':8},svg));S('ellipse',{cx:310,cy:250,rx:110,ry:22,fill:'#5a3a20'},svg);
      S('circle',{cx:310,cy:205,r:26,fill:'#d9b48c'},svg);S('path',{d:'M270 250 Q310 215 350 250',fill:'#7a6a55'},svg)}
    else if(p.diagrama!=='lago'){S('path',{d:'M300 250 L322 70 L338 70 L360 250 M305 210 L355 210 M310 170 L350 170 M315 130 L345 130 M305 210 L350 170 L310 130 M355 210 L310 170 L350 130',fill:'none',stroke:'#333','stroke-width':4},svg);
      S('path',{d:'M330 250 L330 440',stroke:'#b23a2e','stroke-width':8},svg)}
    else{S('ellipse',{cx:330,cy:470,rx:180,ry:48,fill:'#3d7fa0'},svg);[180,280,380,470].forEach((x,i)=>S('rect',{x,y:200-i%2*30,width:40,height:60+i%2*30,fill:'#555'},svg))}
    (p.rotulos||['Torre de perfuração','Poço','Petróleo']).map((tx,i)=>[tx,[400,90,400][i],[110,300,520][i]]).forEach(([tx,x,y])=>{const e=S('text',{x,y,'font-family':'Georgia,serif','font-size':26,fill:'#333','font-style':'italic'},svg);e.textContent=tx})}
  H('div',`position:absolute;left:50px;top:560px;width:530px;font-family:Georgia,serif;font-size:20px;color:#7a1f1f`,'<b>'+(p.figura||'FIGURA 4.7')+'</b> '+(p.legenda_figura||'Modelo hipotético de um reservatório.'),dir);
  const luz=H('div','position:absolute;left:380px;top:80px;width:1200px;height:900px;border-radius:50%;background:radial-gradient(ellipse,rgba(255,226,170,.22) 0%,rgba(255,200,120,0) 65%);pointer-events:none',null,el);
  const lap=H('div','position:absolute;left:1330px;top:330px;width:20px;height:380px;background:linear-gradient(90deg,#d7a13a,#f2c35a,#b8862c);transform:rotate(14deg);border-radius:4px;box-shadow:14px 12px 16px rgba(0,0,0,.45)',null,liv);
  H('div','position:absolute;left:0;bottom:-26px;width:0;height:0;border-left:10px solid transparent;border-right:10px solid transparent;border-top:26px solid #e8c79a',null,lap);
  H('div','position:absolute;left:7px;bottom:-26px;width:6px;height:9px;background:#333;border-radius:0 0 3px 3px',null,lap);
  const xis=S('svg',{viewBox:'0 0 1920 1080',style:'position:absolute;inset:0;width:1920px;height:1080px;pointer-events:none;z-index:12'},el);
  const x1=S('path',{d:'M1060 380 L1420 700',stroke:'#e2372a','stroke-width':16,'stroke-linecap':'round',fill:'none',opacity:.92},xis),x2=S('path',{d:'M1420 380 L1060 700',stroke:'#e2372a','stroke-width':16,'stroke-linecap':'round',fill:'none',opacity:.92},xis);
  const t1=tracar(x1),t2=tracar(x2);
  const car=H('div',`position:absolute;left:0;right:0;top:850px;text-align:center;font-family:${MONT};font-weight:800;font-size:48px;color:#fff;letter-spacing:.04em;text-transform:uppercase;text-shadow:0 2px 12px #000;opacity:0;z-index:13`,p.carimbo||'IDEIA EQUIVOCADA',el);
  const pe=poeira(el,p.id,40,'rgba(255,235,200,.95)');const tc=ev.carimbo!=null?ev.carimbo:1.2;const txt=manchetes(el,p,ev);
  return t=>{txt(t);const z=ev.zoom!=null?k(t,ev.zoom,ev.zoom+2,'inout'):k(t,0,dur,'inout')*.4;
    if(folha){const a=k(t,tv,tv+1.1,'inout'),ang=-180*a,curva=Math.sin(a*Math.PI);
      folha.style.transform=`rotateY(${ang.toFixed(2)}deg) skewY(${(-4*curva).toFixed(2)}deg)`;folha.style.zIndex=a>.5?6:5;
      op(sombraF,curva*.9);op(sombraV,curva*.9);op(sombraPg,curva*(a<.5?1:.4));if(t>=tv)SOM(`lv${p.id}`,'props-page-turn',-3,tv+.15)}
    liv.style.transform=`rotateX(${mix(40,28,z)+Math.sin(t*.6)*.6}deg) rotateZ(${mix(-9,-4,z)}deg) translate(${mix(0,-260,z)}px,${mix(0,-60,z)}px) scale(${mix(1,1.45,z)})`;
    op(luz,.85+.15*Math.sin(t*1.1));t1(k(t,tc,tc+.25,'out'));t2(k(t,tc+.2,tc+.45,'out'));op(xis,t>=tc?1:0);
    if(t>=tc){SOM(`lc${p.id}`,'writing-marker-tick',-2,tc);SOM(`lc2${p.id}`,'impact-medium-soft',-6,tc+.3)}
    op(car,k(t,tc+.3,tc+.6));car.style.transform=`scale(${mix(1.25,1,k(t,tc+.3,tc+.65,'out')).toFixed(3)})`;pe(t)}};

// ---------- RÉGUA: profundidade com prédio de referência que afunda junto ----------
// params: inicio ('ANTES'), valor, fracao, predio (andares, 3), texto/textos
MODELOS.regua=(el,p,ev,dur)=>{
  fundoEscuro(el,'#1f232a');const svg=S('svg',{viewBox:'0 0 1920 1080'},el);const x=1060,y0=210,y1=900,n=p.marcas||10;
  S('line',{x1:x,x2:x,y1:y0,y2:y1,stroke:'rgba(255,255,255,.75)','stroke-width':3},svg);
  for(let i=0;i<=n;i++)S('line',{x1:x-(i%5?8:16),x2:x+(i%5?8:16),y1:mix(y0,y1,i/n),y2:mix(y0,y1,i/n),stroke:'rgba(255,255,255,.75)','stroke-width':i%5?2:3},svg);
  H('div',`position:absolute;left:${x-100}px;width:200px;top:${y0-46}px;text-align:center;font-family:${MONT};font-weight:800;font-size:20px;color:rgba(255,255,255,.75);letter-spacing:.1em;text-transform:uppercase`,p.inicio||'ANTES',el);
  S('line',{x1:540,x2:1000,y1:y0,y2:y0,stroke:'rgba(255,255,255,.35)','stroke-width':2,'stroke-dasharray':'8 8'},svg);
  const andares=p.predio||3,ph=(y1-y0)*(p.fracao!=null?p.fracao:1)/andares*.98;
  const pr=S('g',{},svg);
  if(p.predio_estilo==='templo'){const hh=(y1-y0)*(p.fracao!=null?p.fracao:1)*.98,c='#cdbf9f';S('rect',{x:600,y:-hh*.12,width:320,height:hh*.12,fill:c},pr);
    for(let j=0;j<5;j++)S('rect',{x:618+j*64,y:-hh*.82,width:30,height:hh*.7,fill:j%2?'#bfae8a':c},pr);S('rect',{x:596,y:-hh*.88,width:328,height:hh*.06,fill:c},pr);
    S('path',{d:`M590 ${-hh*.88} L760 ${-hh} L930 ${-hh*.88}Z`,fill:'#d8cbac'},pr)}
  else for(let a=0;a<andares;a++){S('rect',{x:640,y:-(a+1)*ph,width:240,height:ph-4,fill:a%2?'#3a4049':'#434a54',stroke:'rgba(255,255,255,.25)'},pr);
    for(let c=0;c<4;c++)S('rect',{x:658+c*56,y:-(a+1)*ph+ph*.25,width:30,height:ph*.4,fill:'rgba(255,210,140,.85)'},pr)}
  const chao=S('rect',{x:500,y:0,width:540,height:600,fill:'rgba(120,100,80,.35)'},svg);
  const m=S('path',{d:'M-24 0 L0 -13 L0 13Z',fill:'#fff'},svg);
  const v=H('div',`position:absolute;width:520px;font-family:${MONT};font-weight:800;font-size:46px;color:#fff;text-transform:uppercase;opacity:0`,unid(p.valor||''),el);
  const t0=ev.desce!=null?ev.desce:.5;const txt=manchetes(el,p,ev);const pe=poeira(el,p.id,20);
  return t=>{txt(t);pe(t);const a=k(t,t0,t0+2.4,'inout'),y=mix(y0,mix(y0,y1,p.fracao!=null?p.fracao:1),a);tr(m,x-20,y);
    tr(pr,0,y);chao.setAttribute('y',y);v.style.left=(x+40)+'px';v.style.top=(y-30)+'px';op(v,k(t,t0+.3,t0+.8));
    if(t>=t0)SOM(`rr${p.id}`,'bass-rumble-medium',-8,t0);if(a>=1)SOM(`rr2${p.id}`,'impact-deep-soft',-6,t0+2.4)}};

// ---------- FOTO ----------
MODELOS.foto=(el,p,ev,dur)=>{
  const im=H('img',`position:absolute;inset:0;width:1920px;height:1080px;object-fit:cover;object-position:${p.foco||'50% 50%'};filter:saturate(1.1) contrast(1.08)`,null,el);im.src=p.imagem;
  gradeCor(el);selo(el,p.credito,'cima');const txt=manchetes(el,p,ev);const pe=poeira(el,p.id,24);
  return t=>{im.style.transform=`scale(${(1.03+.07*k(t,0,dur,'lin')).toFixed(4)}) translateX(${(-12*k(t,0,dur,'inout')).toFixed(1)}px)`;txt(t);pe(t)}};

// ---------- PAISAGEM (2026-12-27) ----------
// Dono: "se o motor gráfico pode gerar qualquer coisa, faça: montanhas, algo no mar, exemplos de lugares". Paisagem
// inteira desenhada por código, em camadas com PARALAXE (o perto anda mais que o longe = profundidade de verdade).
// params: tipo montanhas|mar|submarino|deserto|cidade_antiga; hora dia|tarde|noite|aurora; vel (px/s da câmera, 26)
//   vulcao {x 0..1, camada 2, alt, largura}  agua (true ou fração da altura da linha d'água) navio 'antigo'|false
//   navio_x, navio_y (0..1 abaixo do horizonte), navio_vel; neve; aves (nº); costa (ilhas no horizonte do mar)
//   ruinas (submarino: ânforas e colunas no fundo); caravana (deserto); marcadores [{x,y,rotulo,ev|t}] (0..1 na tela)
//   textos (manchetes), selo, som (false desliga o ambiente)
// ev: erupcao (fumaça escura, clarão, lava, ronco), navio (o navio entra a partir daqui)
MODELOS.paisagem=(el,p,ev,dur)=>{
  const tipo=p.tipo||'montanhas',hora=p.hora||(tipo==='submarino'?'dia':'tarde'),sid=(p.id||1)*37+(p.semente||0);
  const cv=canvas(el);const g=cv.getContext('2d');const W=1920,Hh=1080;
  const n1=(x,s)=>{const i=Math.floor(x),f=x-i,u=f*f*(3-2*f);return mix(rnd(s+i*12.9898),rnd(s+(i+1)*12.9898),u)};
  const fbm=(x,s,o,rid)=>{let a=0,am=.5,fr=1,su=0;for(let j=0;j<o;j++){let v=n1(x*fr,s+j*91);if(rid)v=1-Math.abs(2*v-1);a+=v*am;su+=am;am*=.5;fr*=2.03}return a/su};
  const rgb=c=>hex(c),mixc=(a,b,f)=>{const A=rgb(a),B=rgb(b);return `rgb(${A.map((v,i)=>Math.round(v+(B[i]-v)*f)).join(',')})`};
  const CEU={dia:['#3a78c2','#9fcbe8','#e4f1f6'],tarde:['#27325e','#b9655a','#f4bd78'],noite:['#03061a','#101c3c','#24365c'],aurora:['#1c2a52','#8a6a8e','#f0b08a']}[hora]||['#3a78c2','#9fcbe8','#e4f1f6'];
  const PERTO={dia:'#2d4030',tarde:'#2a1f2a',noite:'#070b16',aurora:'#2a2436'}[hora];
  const solX=(p.sol||[hora==='dia'?.7:.62,hora==='dia'?.18:.52])[0]*W,solY=(p.sol||[0,hora==='dia'?.18:.5])[1]*Hh;
  const vel=p.vel!=null?p.vel:26;
  // camadas de relevo
  let cam=[];
  if(tipo==='cidade_antiga')cam=[{z:.03,y:.62,alt:300,f:1/430,rid:1},{z:.1,y:.68,alt:220,f:1/330,rid:1},{z:.3,y:.8,alt:250,f:1/300,colina:1},{z:1,y:.99,alt:110,f:1/170}];
  else if(tipo==='montanhas')cam=[{z:.03,y:.6,alt:340,f:1/430,rid:1,neve:p.neve!==false&&tipo==='montanhas'},{z:.1,y:.65,alt:270,f:1/330,rid:1,neve:p.neve!==false&&tipo==='montanhas'},
    {z:.28,y:.74,alt:tipo==='cidade_antiga'?150:230,f:1/260,rid:tipo!=='cidade_antiga'},{z:.6,y:.85,alt:170,f:1/210},{z:1,y:.97,alt:150,f:1/160}];
  else if(tipo==='deserto')cam=[{z:.05,y:.62,alt:90,f:1/520},{z:.18,y:.7,alt:120,f:1/430},{z:.42,y:.8,alt:150,f:1/360},{z:.75,y:.9,alt:170,f:1/300},{z:1.2,y:1.02,alt:190,f:1/260}];
  else if(tipo==='mar'&&p.costa!==false)cam=[{z:.04,y:.5,alt:70,f:1/300,rid:1}];
  else if(tipo==='submarino')cam=[{z:.15,y:.86,alt:90,f:1/400},{z:.5,y:.95,alt:120,f:1/260},{z:1,y:1.03,alt:140,f:1/180}];
  const yAgua=tipo==='mar'?.5*Hh:p.agua?(typeof p.agua==='number'?p.agua:.8)*Hh:null;
  if(yAgua!=null&&tipo!=='mar')cam=cam.filter(c=>c.y*Hh<yAgua+40);
  const V=p.vulcao?Object.assign({x:.55,camada:2,alt:380,largura:520},p.vulcao):null;
  const corCam=(c,i)=>{const nev=tipo==='deserto'?['#d8a56c','#c98d55','#b97a43','#a7682f','#8e5526']:tipo==='submarino'?['#0d3a4f','#082a3a','#041a26']:null;
    if(nev)return mixc(nev[i]||nev[nev.length-1],CEU[2],tipo==='submarino'?0:(1-c.z)*.35);return mixc(PERTO,CEU[2],Math.pow(1-Math.min(c.z,1),1.6)*.66)};
  const altura=(c,i,x,off)=>{let y;if(c.colina){const d=(x+off-W*.5)/640,dm=Math.pow(Math.max(0,1-d*d),.6);y=c.y*Hh-c.alt*(dm*.85+.15*fbm((x+off)*c.f,sid+i*77,4))}
    else y=c.y*Hh-c.alt*fbm((x+off)*c.f,sid+i*77,c.oct||(tipo==='deserto'?2:5),c.rid);
    if(V&&i===V.camada){const xc=V.x*W-off,d=Math.abs(x-xc)/V.largura;if(d<1){const cone=c.y*Hh-V.alt*Math.pow(1-d,1.25);y=Math.min(y,cone);if(d<.07)y+=(.07-d)*V.largura*.5}}
    return y};
  // nuvens (sprites prontos)
  const nuvem=j=>{const c=document.createElement('canvas');c.width=520;c.height=200;const q=c.getContext('2d');for(let i=0;i<9;i++){const x=80+rnd(j*13+i)*360,y=90+rnd(j*7+i)*50,r=40+rnd(j+i*3)*60;
    const gr=q.createRadialGradient(x,y,0,x,y,r);gr.addColorStop(0,'rgba(255,255,255,.55)');gr.addColorStop(1,'rgba(255,255,255,0)');q.fillStyle=gr;q.fillRect(x-r,y-r,r*2,r*2)}return c};
  const NUV=[0,1,2,3].map(nuvem),nuvs=[...Array(tipo==='submarino'?0:7)].map((_,j)=>({x:rnd(sid+j)*2400-200,y:60+rnd(sid+j*5)*Hh*.32,s:.7+rnd(j*9)*1.3,z:.02+rnd(j*3)*.06,k:j%4}));
  const fumo=(cor)=>{const c=document.createElement('canvas');c.width=c.height=128;const q=c.getContext('2d');const gr=q.createRadialGradient(64,64,0,64,64,64);
    gr.addColorStop(0,cor);gr.addColorStop(.6,cor.replace(/[\d.]+\)$/,'0.35)'));gr.addColorStop(1,cor.replace(/[\d.]+\)$/,'0)'));q.fillStyle=gr;q.fillRect(0,0,128,128);return c};
  const FUMO_C=fumo('rgba(205,200,195,.8)'),FUMO_E=fumo('rgba(55,48,46,.9)');
  const estrelas=[...Array(hora==='noite'?180:hora==='aurora'?50:0)].map((_,j)=>({x:rnd(sid+j*3)*W,y:rnd(sid+j*7)*Hh*.55,s:rnd(j)*1.8+.4,ph:rnd(j*5)*6}));
  const aves=[...Array(p.aves!=null?p.aves:(tipo==='submarino'?0:6))].map((_,j)=>({x:rnd(sid+j*11)*W,y:Hh*(.18+rnd(sid+j*13)*.2),v:30+rnd(j*7)*30,ph:rnd(j)*6,s:.7+rnd(j*3)*.6}));
  const peixes=tipo==='submarino'?[...Array(3)].flatMap((_,c)=>[...Array(14)].map((_,j)=>({c,dx:(rnd(sid+c*50+j)-.5)*260,dy:(rnd(sid+c*70+j*3)-.5)*120,ph:rnd(j+c)*6}))):[];
  const algas=tipo==='submarino'?[...Array(26)].map((_,j)=>({x:rnd(sid+j*17)*W,h:80+rnd(j*5)*220,ph:rnd(j)*6,c:j%3})):[];
  const neveMar=tipo==='submarino'?[...Array(90)].map((_,j)=>({x:rnd(sid+j*3)*W,y:rnd(sid+j*9)*Hh,z:.3+rnd(j)*1})):[];
  const areia=tipo==='deserto'?[...Array(70)].map((_,j)=>({u:rnd(sid+j*3),v:rnd(sid+j*5),z:.5+rnd(j)})):[];
  const casas=tipo==='cidade_antiga'?[...Array(46)].map((_,j)=>({u:.28+rnd(sid+j*7)*.44,w:30+rnd(j*3)*46,h:22+rnd(j*5)*40,c:['#dccbaa','#cdb894','#e6d8bd','#bfa47e'][j%4],luz:rnd(j*9)>.55,fumo:j%13===0})).sort((a,b)=>Math.abs(a.u-.5)-Math.abs(b.u-.5)):[];
  const marc=(p.marcadores||[]).map((m,i)=>({m,t0:m.ev!=null&&ev[m.ev]!=null?ev[m.ev]:(m.t!=null?m.t:.8+i*.8),
    d:H('div',`position:absolute;font-family:${MONT};font-weight:800;font-size:24px;color:#fff;letter-spacing:.08em;text-transform:uppercase;text-shadow:0 2px 10px #000;opacity:0;white-space:nowrap;z-index:16`,m.rotulo||'',el)}));
  gradeCor(el);const txt=manchetes(el,p,ev);selo(el,p.selo,'baixo');
  const te=ev.erupcao,tn=ev.navio!=null?ev.navio:-99;
  const ridge=(c,i,off,cor,sem_luz,G,WD)=>{G=G||g;WD=WD||W;const ys=[];for(let x=0;x<=WD+8;x+=8)ys.push(altura(c,i,x,off));
    G.beginPath();G.moveTo(0,Hh+5);ys.forEach((y,j)=>G.lineTo(j*8,y));G.lineTo(WD,Hh+5);G.closePath();
    const top=c.y*Hh-c.alt;G.fillStyle=cor;G.fill();
    // luz e sombra por pico (estilo de ilustração): de cada pico, o lado oposto ao sol fica na sombra até o vale, com a
    // divisa descendo torta do pico; o lado do sol ganha um brilho leve. Nada de faixas verticais.
    if(!sem_luz&&tipo!=='submarino'){const N=ys.length,sm=ys.map((y,j)=>{let a=0,n=0;for(let q=-2;q<=2;q++){const v=ys[j+q];if(v!=null){a+=v;n++}}return a/n});
      const base=c.y*Hh+60,forte=tipo==='deserto'?.42:.34,sombra=hora==='noite'?'8,12,30':'20,10,25';G.save();G.clip();
      const gd=G.createLinearGradient(0,top,0,base);gd.addColorStop(0,`rgba(${sombra},${forte})`);gd.addColorStop(1,`rgba(${sombra},${forte*.3})`);
      const gl=G.createLinearGradient(0,top,0,base);gl.addColorStop(0,hora==='noite'?'rgba(150,175,230,.10)':'rgba(255,228,185,.16)');gl.addColorStop(1,'rgba(255,228,185,0)');
      for(let j=3;j<N-3;j++){if(!(sm[j]<=sm[j-1]&&sm[j]<sm[j+1]&&sm[j]<=sm[j-3]&&sm[j]<sm[j+3]))continue;const xp=j*8,yp=ys[j];
        [[solX<xp?1:-1,gd,.35],[solX<xp?-1:1,gl,.6]].forEach(([dir,cor,fr])=>{let q=j;while(q+dir>0&&q+dir<N-1&&sm[q+dir]>=sm[q]-.3)q+=dir;if(Math.abs(q-j)<2)return;
          const xv=q*8,jag=(rnd(sid+j*7)-.5)*30;G.beginPath();G.moveTo(xp,yp);for(let r=j;r!==q;r+=dir)G.lineTo(r*8,ys[r]);G.lineTo(xv,ys[q]);
          G.lineTo(xp+(xv-xp)*fr,base);G.lineTo(xp+(xv-xp)*fr*.4+jag,(yp+base)/2);G.closePath();G.fillStyle=cor;G.fill()})}
      G.restore();G.strokeStyle=hora==='noite'?'rgba(170,190,240,.2)':'rgba(255,236,200,.24)';G.lineWidth=1.4;G.beginPath();ys.forEach((y,j)=>j?G.lineTo(j*8,y):G.moveTo(0,y));G.stroke()}
    // luz de contorno do lado do sol e sombra embaixo
    const sh=G.createLinearGradient(0,top,0,c.y*Hh+160);sh.addColorStop(0,hora==='noite'?'rgba(120,150,220,.10)':'rgba(255,225,180,.16)');sh.addColorStop(.5,'rgba(0,0,0,0)');sh.addColorStop(1,'rgba(0,0,0,.25)');G.fillStyle=sh;G.fill();
    if(c.neve){G.beginPath();const pts=[];for(let x=0;x<=WD+8;x+=8){const y=altura(c,i,x,off),pk=Math.max(0,1-(y-top)/(c.alt*.42));pts.push([x,y,y+pk*pk*c.alt*.3])}
      pts.forEach(([x,y],j)=>j?G.lineTo(x,y):G.moveTo(x,y));for(let j=pts.length-1;j>=0;j--)G.lineTo(pts[j][0],pts[j][2]);G.closePath();
      G.fillStyle=hora==='noite'?'rgba(170,185,220,.55)':hora==='tarde'?'rgba(255,226,205,.8)':'rgba(245,250,255,.88)';G.fill()}};
  const navio=(x,y,s,a,refl)=>{g.save();g.translate(x,y);g.rotate(a);g.scale(s,refl?-s*.6:s);g.globalAlpha=refl?.22:1;
    g.fillStyle=refl?'#000':'#3a2418';g.beginPath();g.moveTo(-150,-6);g.quadraticCurveTo(-120,30,-60,32);g.lineTo(90,32);g.quadraticCurveTo(140,22,165,-38);g.lineTo(150,-30);g.quadraticCurveTo(120,0,90,4);g.lineTo(-130,4);g.closePath();g.fill();
    if(!refl){g.fillStyle='#8a5a32';g.fillRect(-130,-4,230,7);for(let j=0;j<10;j++){const ox=-110+j*22,ang=.5+Math.sin(tt*2.6)*.35;g.strokeStyle='#2a1a10';g.lineWidth=3;g.beginPath();g.moveTo(ox,10);g.lineTo(ox-Math.cos(ang)*40,10+Math.sin(ang)*60);g.stroke()}
      g.strokeStyle='#2a1a10';g.lineWidth=6;g.beginPath();g.moveTo(0,4);g.lineTo(0,-190);g.moveTo(-80,-168);g.lineTo(80,-168);g.stroke();
      const inf=Math.sin(tt*.9)*6;for(let j=0;j<5;j++){g.fillStyle=j%2?'#b23a2a':'#e7dcc2';g.beginPath();const y0=-166+j*26,y1=y0+26;g.moveTo(-76,y0);g.quadraticCurveTo(0,y0+10+inf,76,y0);g.lineTo(76,y1);g.quadraticCurveTo(0,y1+10+inf,-76,y1);g.closePath();g.fill()}
      g.fillStyle='#e9c46a';g.beginPath();g.arc(160,-40,5,0,Math.PI*2);g.fill()}
    g.restore()};
  // 2026-12-27 (dono: "as sombras das montanhas ficam se mexendo, fica esquisito"): cada camada é desenhada UMA vez
  // (com luz e sombra) numa tela larga e só desliza; nada é recalculado quadro a quadro. Assa no 1o quadro e solta no fim.
  let camC=null;const assarCam=()=>cam.map((c,i)=>{const wd=Math.ceil(W+(dur+2)*Math.abs(vel)*(.15+c.z*1.3))+24,cc=document.createElement('canvas');cc.width=wd;cc.height=Hh;
    ridge(c,i,0,corCam(c,i),false,cc.getContext('2d'),wd);return cc});
  const camada=(i,o)=>g.drawImage(camC[i],-Math.max(0,o),0);
  let tt=0;
  return t=>{tt=t;const off=t*vel;g.clearRect(0,0,W,Hh);if(t>dur+.8){camC=null;return}if(!camC)camC=assarCam();
    // céu
    if(tipo==='submarino'){const sg=g.createLinearGradient(0,0,0,Hh);sg.addColorStop(0,'#1f8fae');sg.addColorStop(.35,'#0b4d6b');sg.addColorStop(1,'#02121d');g.fillStyle=sg;g.fillRect(0,0,W,Hh);
      g.globalCompositeOperation='lighter';for(let j=0;j<7;j++){const x=(j*330+Math.sin(t*.3+j)*80+W*2-off*.2)%(W+400)-200,w0=40+rnd(sid+j)*70;const rg=g.createLinearGradient(0,0,0,Hh*.9);
        rg.addColorStop(0,`rgba(170,240,255,${.16+.06*Math.sin(t*.8+j)})`);rg.addColorStop(1,'rgba(170,240,255,0)');g.fillStyle=rg;g.beginPath();g.moveTo(x,0);g.lineTo(x+w0,0);g.lineTo(x+w0*3+180,Hh*.9);g.lineTo(x+120,Hh*.9);g.closePath();g.fill()}
      for(let j=0;j<30;j++){const x=(j*70+t*20*(j%2?1:-1)+W*3)%W,y=12+Math.sin(t*1.3+j)*6;g.fillStyle='rgba(220,255,255,.10)';g.beginPath();g.ellipse(x,y,50,8,0,0,Math.PI*2);g.fill()}
      g.globalCompositeOperation='source-over'}
    else{const sg=g.createLinearGradient(0,0,0,yAgua||Hh*.8);sg.addColorStop(0,CEU[0]);sg.addColorStop(.6,CEU[1]);sg.addColorStop(1,CEU[2]);g.fillStyle=sg;g.fillRect(0,0,W,Hh);
      estrelas.forEach(e=>{g.globalAlpha=.4+.4*Math.sin(t*2+e.ph);g.fillStyle='#fff';g.fillRect(e.x,e.y,e.s,e.s)});g.globalAlpha=1;
      const r0=hora==='noite'?40:hora==='dia'?55:85;const sl=g.createRadialGradient(solX,solY,0,solX,solY,r0*7);sl.addColorStop(0,hora==='noite'?'rgba(220,230,255,.35)':'rgba(255,236,190,.75)');sl.addColorStop(1,'rgba(255,220,170,0)');
      g.fillStyle=sl;g.fillRect(0,0,W,Hh);g.fillStyle=hora==='noite'?'#e8ecf6':hora==='dia'?'#fffaf0':'#ffe4b0';g.beginPath();g.arc(solX,solY+Math.sin(t*.1)*2,r0*(1+.01*Math.sin(t*3)),0,Math.PI*2);g.fill();
      nuvs.forEach(n=>{const x=((n.x-off*n.z*4+t*6)%(W+700)+W+700)%(W+700)-500;g.globalAlpha=hora==='noite'?.18:.55;g.drawImage(NUV[n.k],x,n.y,520*n.s,200*n.s)});g.globalAlpha=1}
    // relevo (antes da água)
    cam.forEach((c,i)=>{const o=off*(.15+c.z*1.3);camada(i,o);
      if(tipo!=='submarino'&&i<cam.length-1){const yb=c.y*Hh-20,nb=g.createLinearGradient(0,yb-120,0,yb+30);nb.addColorStop(0,'rgba(255,255,255,0)');
        nb.addColorStop(.7,hora==='noite'?'rgba(60,80,120,.12)':'rgba(255,240,225,.10)');nb.addColorStop(1,'rgba(255,255,255,0)');g.fillStyle=nb;g.fillRect(0,yb-120,W,150)}
      if(tipo==='cidade_antiga'&&i===2){casas.forEach(b=>{const x=b.u*W-o,y=altura(c,i,x,o)+6;g.fillStyle=b.c;g.fillRect(x,y-b.h,b.w,b.h);g.fillStyle='rgba(0,0,0,.28)';g.fillRect(x+b.w*.62,y-b.h,b.w*.38,b.h);
          g.fillStyle='rgba(120,60,40,.85)';g.fillRect(x-3,y-b.h-5,b.w+6,6);if(b.luz&&hora!=='dia'){g.fillStyle=`rgba(255,200,120,${.6+.3*Math.sin(t*2+b.u*40)})`;g.fillRect(x+6,y-b.h*.6,5,7)}});
        const xt=.5*W-o,yt=altura(c,i,xt,o)-6;g.fillStyle='#e9dcc0';g.fillRect(xt-140,yt-14,280,14);for(let j=0;j<8;j++)g.fillRect(xt-128+j*34,yt-104,16,90);
        g.fillRect(xt-140,yt-118,280,14);g.beginPath();g.moveTo(xt-150,yt-118);g.lineTo(xt,yt-170);g.lineTo(xt+150,yt-118);g.closePath();g.fill();g.fillStyle='rgba(0,0,0,.18)';g.fillRect(xt+40,yt-104,100,90)}});
    // vulcão: fumaça, brilho, lava
    if(V){const ci=V.camada,c=cam[ci];if(c){const o=off*(.15+c.z*1.3),xc=V.x*W-o,yc=c.y*Hh-V.alt+V.largura*.07*.5*.3;const er=te!=null?k(t,te,te+1.5):0;
      if(te!=null&&t>=te){SOM(`pv${p.id}`,'bass-rumble-long',-4,te);SOM(`pv2${p.id}`,'impact-medium-soft',-6,te+.1)}
      if(er>0){const gl=g.createRadialGradient(xc,yc,0,xc,yc,260);gl.addColorStop(0,`rgba(255,120,40,${.7*er})`);gl.addColorStop(1,'rgba(255,80,20,0)');g.fillStyle=gl;g.fillRect(xc-260,yc-260,520,520);
        g.strokeStyle=`rgba(255,110,30,${.85*er})`;g.lineWidth=7;[[-1,.7],[1,.55],[-.4,.9]].forEach(([sx,l])=>{g.beginPath();g.moveTo(xc,yc+4);for(let q=0;q<=1;q+=.1)g.lineTo(xc+sx*q*V.largura*.5*l*Math.min(1,(t-te)/3)+Math.sin(q*12)*8,yc+q*V.alt*.8*l*Math.min(1,(t-te)/3));g.stroke()})}
      const N=Math.round(mix(34,80,er)),vida=mix(7,4,er);for(let j=0;j<N;j++){const a=((t/vida+j/N)%1),wx=(p.vento!=null?p.vento:1);
        const x=xc+a*a*wx*520+Math.sin(j*1.7+t*.4)*30*a,y=yc-a*mix(520,780,er)*(.75+.5*rnd(j)),r=24+a*mix(150,230,er);
        g.globalAlpha=Math.pow(1-a,1.1)*(a>.02?1:a*50)*.75;g.drawImage(er>.3&&j%3?FUMO_E:FUMO_C,x-r,y-r,r*2,r*2)}g.globalAlpha=1;
      if(er>0){g.fillStyle=`rgba(255,170,90,${.25*Math.max(0,1-(t-te)/.6)})`;g.fillRect(0,0,W,Hh)}}}
    // água (mar ou lago): reflexos, brilho do sol, ondas, navio
    if(yAgua!=null){const fundoA=hora==='noite'?'#030814':hora==='tarde'?'#1d2440':'#0d3e63';const ag=g.createLinearGradient(0,yAgua,0,Hh);ag.addColorStop(0,mixc(CEU[2],fundoA,.35));ag.addColorStop(1,fundoA);g.fillStyle=ag;g.fillRect(0,yAgua,W,Hh-yAgua);
      g.save();g.beginPath();g.rect(0,yAgua,W,Hh-yAgua);g.clip();g.globalAlpha=.28;g.translate(0,yAgua*2);g.scale(1,-1);cam.forEach((c,i)=>{if(c.y*Hh<=yAgua+40)camada(i,off*(.15+c.z*1.3))});g.restore();
      for(let r=1;r<=34;r++){const d=r/34,y=yAgua+Math.pow(d,2.1)*(Hh-yAgua+30),amp=.6+d*9,wl=40+d*300,sp=.9+d*1.4;g.lineWidth=.8+d*2.6;
        g.strokeStyle=hora==='noite'?`rgba(150,170,220,${.05+.12*d})`:`rgba(255,240,220,${.06+.16*d})`;g.beginPath();for(let x=-20;x<=W+20;x+=10+d*14)g.lineTo(x,y+Math.sin((x+off*(.2+d*1.2))/wl*6.28+t*sp+r*1.7)*amp);g.stroke();
        const lx=solX,larg=40+d*340;for(let q=0;q<4+d*10;q++){const x=lx+(rnd(r*31+q)-.5)*larg*2,fl=Math.sin(t*6+r*3+q*7);if(fl>.2){g.fillStyle=hora==='noite'?`rgba(230,235,255,${fl*.5})`:`rgba(255,236,190,${fl*.8})`;g.fillRect(x,y-1,6+d*30,1.5+d*2)}}}
      if(p.navio&&t>=tn){const yS=yAgua+(p.navio_y!=null?p.navio_y:.22)*(Hh-yAgua),s=.35+(yS-yAgua)/(Hh-yAgua)*1.1,x=(p.navio_x!=null?p.navio_x:.3)*W+(t-Math.max(tn,0))*(p.navio_vel!=null?p.navio_vel:22)-off*.35;
        const a=Math.sin(t*1.2)*.03,dy=Math.sin(t*1.1)*4*s;navio(x,yS+dy,s,a,true);
        for(let w=0;w<6;w++){const wa=((t*.5+w/6)%1);g.strokeStyle=`rgba(255,255,255,${.35*(1-wa)})`;g.lineWidth=2;g.beginPath();g.moveTo(x-150*s-wa*240*s,yS+30*s+wa*14*s);g.lineTo(x-140*s-wa*120*s,yS+28*s);g.stroke()}
        navio(x,yS+dy,s,a,false);if(t>=tn&&tn>=0)SOM(`pn${p.id}`,'whoosh-slow-medium',-12,tn)}}
    // submarino: algas, peixes, ruínas, neve marinha, bolhas
    if(tipo==='submarino'){algas.forEach(a=>{const x=a.x-off*.9,xx=((x%(W+200))+W+200)%(W+200)-100,y0=Hh-20;g.strokeStyle=['#1d5a3a','#2a6e45','#174a33'][a.c];g.lineWidth=7;g.lineCap='round';g.beginPath();g.moveTo(xx,y0);
        for(let q=1;q<=8;q++){const yy=y0-a.h*q/8;g.lineTo(xx+Math.sin(t*1.1+a.ph+q*.5)*q*4,yy)}g.stroke()});
      if(p.ruinas){const o=off*.9;[[.25,0],[.52,1],[.7,2],[.82,0]].forEach(([u,k2],j)=>{const x=u*W-o,y=Hh-70;g.fillStyle='#2b3d44';if(k2===1){g.save();g.translate(x,y);g.rotate(-.15);g.fillRect(-160,-34,320,34);g.restore()}
        else{g.beginPath();g.ellipse(x,y-40,24,42,.3*(j%2?1:-1),0,Math.PI*2);g.fill();g.fillRect(x-8,y-92,16,16)}})}
      peixes.forEach(f=>{const cx=((f.c*700+t*(40+f.c*15)-off*.6)%(W+600)+W+600)%(W+600)-300,cy=Hh*(.3+f.c*.17)+Math.sin(t*.7+f.c)*40;const x=cx+f.dx+Math.sin(t*2+f.ph)*8,y=cy+f.dy+Math.cos(t*1.5+f.ph)*6;
        g.fillStyle=['#e8c25a','#9fd3e0','#e07a5a'][f.c];g.beginPath();g.ellipse(x,y,13,5,0,0,Math.PI*2);g.fill();g.beginPath();g.moveTo(x-11,y);g.lineTo(x-21,y-6+Math.sin(t*12+f.ph)*2);g.lineTo(x-21,y+6+Math.sin(t*12+f.ph)*2);g.fill()});
      neveMar.forEach(q=>{const x=(q.x-off*q.z*.5+Math.sin(t*.4+q.y)*10+W*3)%W,y=(q.y+t*8*q.z)%Hh;g.fillStyle=`rgba(220,245,255,${.25*q.z})`;g.fillRect(x,y,2*q.z,2*q.z)});
      for(let j=0;j<12;j++){const a=((t*.25+j/12)%1),x=W*(.2+.6*rnd(sid+j))+Math.sin(t*3+j)*6,y=Hh*(1-a);g.strokeStyle=`rgba(230,255,255,${.5*(1-a)})`;g.lineWidth=1.5;g.beginPath();g.arc(x,y,3+rnd(j)*5,0,Math.PI*2);g.stroke()}}
    // deserto: areia levantada pelo vento, caravana
    if(tipo==='deserto'){const c=cam[2],o=off*(.15+c.z*1.3);if(p.caravana!==false)for(let j=0;j<5;j++){const x=W*.32+j*78+t*14-o*.25,y=altura(c,2,x,o)-2,pa=t*3.2+j*1.3,cor='#3a2416';g.fillStyle=cor;g.strokeStyle=cor;g.lineCap='round';
        g.beginPath();g.moveTo(x-34,y-40);g.bezierCurveTo(x-30,y-58,x-14,y-74,x-2,y-62);g.bezierCurveTo(x+6,y-56,x+16,y-60,x+24,y-50);g.lineTo(x+30,y-44);g.bezierCurveTo(x+24,y-30,x-24,y-28,x-34,y-40);g.fill();
        g.lineWidth=7;g.beginPath();g.moveTo(x+26,y-46);g.quadraticCurveTo(x+40,y-50,x+42,y-72);g.stroke();g.beginPath();g.ellipse(x+48,y-74,9,5,.2,0,Math.PI*2);g.fill();
        g.lineWidth=4;[[-24,0],[-16,Math.PI],[14,Math.PI*.5],[22,Math.PI*1.5]].forEach(([lx,ph])=>{const sw=Math.sin(pa+ph),kx=x+lx+sw*5,ky=y-16;g.beginPath();g.moveTo(x+lx,y-32);g.lineTo(kx,ky);g.lineTo(kx+sw*4,y);g.stroke()});
        g.lineWidth=3;g.beginPath();g.moveTo(x-34,y-40);g.quadraticCurveTo(x-42,y-34,x-38,y-24);g.stroke();
        if(j%2===0){g.beginPath();g.ellipse(x-4,y-74,6,9,0,0,Math.PI*2);g.fill();g.beginPath();g.arc(x-4,y-87,5,0,Math.PI*2);g.fill()}}
      areia.forEach(q=>{const c2=cam[3],o2=off*(.15+c2.z*1.3),x=((q.u*W+t*120*q.z)%W),y=altura(c2,3,x,o2)-q.v*60;g.fillStyle=`rgba(255,225,180,${.25*q.z})`;g.fillRect(x,y,8*q.z,1.4)})}
    // aves
    aves.forEach(a=>{const x=((a.x+t*a.v)%(W+200))-100,y=a.y+Math.sin(t*.7+a.ph)*18,f=Math.sin(t*8+a.ph)*7*a.s;g.strokeStyle=hora==='noite'?'rgba(200,210,240,.6)':'rgba(30,25,30,.75)';g.lineWidth=2.2;
      g.beginPath();g.moveTo(x-10*a.s,y-f*.3);g.quadraticCurveTo(x-5*a.s,y-f,x,y);g.quadraticCurveTo(x+5*a.s,y-f,x+10*a.s,y-f*.3);g.stroke()});
    // marcadores
    marc.forEach(({m,t0,d})=>{const x=m.x*W,y=m.y*Hh,a=k(t,t0,t0+.5,'out');if(a<=0){op(d,0);return}const pul=(t*1.3)%1;
      g.fillStyle='#fff';g.beginPath();g.arc(x,y,7*a,0,Math.PI*2);g.fill();g.strokeStyle=`rgba(255,255,255,${(1-pul)*a})`;g.lineWidth=3;g.beginPath();g.arc(x,y,10+pul*34,0,Math.PI*2);g.stroke();
      g.strokeStyle=`rgba(255,255,255,${.8*a})`;g.lineWidth=2;g.beginPath();g.moveTo(x,y-10);g.lineTo(x,y-70*a);g.stroke();d.style.left=(x-d.offsetWidth/2)+'px';d.style.top=(y-110)+'px';op(d,a);
      if(t>=t0)SOM(`pm${p.id}_${m.rotulo}`,'pop-small-in',-8,t0)});
    if(p.som!==false){const amb=tipo==='mar'?'amb-mar':tipo==='submarino'?'amb-fundo':'amb-vento';for(let j=0;j*7<dur+1;j++)if(t>=j*7)SOM(`pa${p.id}_${j}`,amb,tipo==='mar'?-2:-6,j*7)}
    txt(t)}};

// Estes modelos têm movimento próprio contínuo; o reenquadramento (agora suave) continua só no mapa e no corte
['mapa','corte'].forEach(m=>REENQ.add(m));
})();
