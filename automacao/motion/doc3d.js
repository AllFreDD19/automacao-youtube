// ===================== estilo "documentário de ciência" (2026-12-26) =====================
// Referência do dono: vídeo "O que vai acontecer quando todo o petróleo do mundo acabar" (análise em
// referencias_canais/ESTILO_DOC3D.md). Vocabulário: globo girando com pontos, mapa de satélite com contorno,
// anéis e grade de pontos, corte de rocha em bloco com camadas e fluidos, grãos de rocha de perto (poros), gráfico de
// linha escuro com fonte, livro com "IDEIA EQUIVOCADA", régua de profundidade, foto real com crédito no canto.
// Texto: manchete curta em MAIÚSCULAS (Montserrat), unidade pequena entre parênteses "(30 ft)", no alto ou embaixo.
// Tudo determinístico (função do tempo), sem filtros de desfoque por quadro (render lento): canvas e gradientes.
(function(){
const MONT='Mont, Montserrat, sans-serif';
const GLOBO_DIA='../../biblioteca/globo/dia.jpg',GLOBO_NOITE='../../biblioteca/globo/noite.jpg';

// ---------- peças comuns ----------
function unid(txt){ // "−9 METROS (30 ft)" -> unidade menor e apagada
  return String(txt||'').replace(/\(([^)]*)\)/g,'<span style="font-size:.5em;opacity:.65;letter-spacing:.02em;vertical-align:.25em">($1)</span>')}
function manchetes(el,p,ev){ // p.texto (1) ou p.textos [{txt, ev|t, pos}] que se trocam; pos: topo|baixo|centro
  const lista=p.textos||(p.texto?[{txt:p.texto,pos:p.texto_pos,t:p.texto_t}]:[]);
  const its=lista.map((o,i)=>{const pos=o.pos||p.texto_pos||'topo';
    const d=H('div',`position:absolute;left:120px;right:120px;${pos==='baixo'?'top:858px':pos==='centro'?'top:500px':'top:96px'};text-align:center;
      font-family:${MONT};font-weight:800;font-size:${o.tam||46}px;color:#fff;letter-spacing:.03em;text-transform:uppercase;
      text-shadow:0 2px 14px rgba(0,0,0,.75),0 0 3px rgba(0,0,0,.6);opacity:0;z-index:20`,unid(o.txt),el);
    const t0=o.ev!=null?(ev[o.ev]!=null?ev[o.ev]:+o.ev):(o.t!=null?o.t:.35+i*2.5);return {d,t0}});
  return t=>its.forEach((o,i)=>{const nx=its[i+1];const a=k(t,o.t0,o.t0+.35)*(nx?1-k(t,nx.t0-.25,nx.t0):1);
    op(o.d,a);o.d.style.transform=`translateY(${((1-k(t,o.t0,o.t0+.45))*14).toFixed(1)}px)`})}
function selo(el,txt,canto){ // crédito/aviso pequeno: 'cima' = fonte da imagem real; 'baixo' = "ILUSTRAÇÃO 3D"
  if(!txt)return;H('div',`position:absolute;${canto==='baixo'?'left:40px;bottom:26px':'left:40px;top:24px'};font-family:${MONT};font-size:17px;
    color:rgba(255,255,255,.55);letter-spacing:.08em;text-transform:uppercase;z-index:21`,txt,el)}
function canvas(el,w,h,css){const c=H('canvas',css||'position:absolute;left:0;top:0;width:1920px;height:1080px',null,el);c.width=w||1920;c.height=h||1080;return c}
function imagem(el,src){const im=H('img','display:none',null,el);im.src=src;return im}
function ruido(w,h,seed,base,var_,listras){ // textura de rocha: ruído fractal (4 oitavas, repete sem emenda) + veios
  const c=document.createElement('canvas');c.width=w;c.height=h;const g=c.getContext('2d');const d=g.createImageData(w,h);
  const [r0,g0,b0]=base;
  const vn=(x,y,f,s2)=>{const X=x*f/w,Y=y*f/h,xi=Math.floor(X),yi=Math.floor(Y),fx=X-xi,fy=Y-yi;
    const v=(a,b)=>rnd(s2+((a%f+f)%f)*57+((b%f+f)%f)*131);const sx=fx*fx*(3-2*fx),sy=fy*fy*(3-2*fy);
    return mix(mix(v(xi,yi),v(xi+1,yi),sx),mix(v(xi,yi+1),v(xi+1,yi+1),sx),sy)};
  for(let y=0;y<h;y++)for(let x=0;x<w;x++){const i=(y*w+x)*4;
    const n=.45*vn(x,y,4,seed)+.27*vn(x,y,8,seed+1)+.17*vn(x,y,16,seed+2)+.11*vn(x,y,32,seed+3);
    const fino=rnd(seed+x*3.1+y*7.7)*.18; // grão miúdo
    const veio=listras?.12*Math.sin((y+vn(x,y,4,seed+9)*40)*.09):0; // estratificação ondulada, sutil
    const v=1+(n-.5)*var_*1.6+(fino-.09)*var_+veio;d.data[i]=r0*v;d.data[i+1]=g0*v;d.data[i+2]=b0*v;d.data[i+3]=255}
  g.putImageData(d,0,0);return c}
function hex(c){c=c.replace('#','');return [0,2,4].map(i=>parseInt(c.substr(i,2),16))}
function mixc(a,b,x){const A=hex(a),B=hex(b);return `rgb(${A.map((v,i)=>Math.round(mix(v,B[i],x))).join(',')})`}
function fundoEscuro(el,cor){H('div',`position:absolute;inset:0;background:radial-gradient(ellipse at 50% 45%,${cor||'#23262b'} 0%,#0b0c0e 80%)`,null,el)}

// ---------- GLOBO: Terra girando (texturas NASA), pontos acesos, zoom num lugar ----------
// params: lat, lon (centro), vel (graus/s), raio, modo: dia|noite|luzes, pontos:[{lat,lon,rotulo}], texto/textos, selo
// ev: pontos (quando acendem), zoom (aproxima do centro)
MODELOS.globo=(el,p,ev,dur)=>{
  H('div','position:absolute;inset:0;background:#000',null,el);
  const est=[...Array(140)].map((_,i)=>H('div',`position:absolute;left:${rnd(i*3)*1920}px;top:${rnd(i*5+1)*1080}px;width:2px;height:2px;border-radius:50%;
    background:#fff;opacity:${(.15+rnd(i*7)*.5).toFixed(2)}`,null,el));
  const N=760,R=N/2;const cv=canvas(el,N,N,`position:absolute;left:${960-R}px;top:${540-R}px;width:${N}px;height:${N}px`);
  const g=cv.getContext('2d');const out=g.createImageData(N,N);
  const atm=H('div',`position:absolute;left:${960-R-40}px;top:${540-R-40}px;width:${N+80}px;height:${N+80}px;border-radius:50%;
    background:radial-gradient(circle closest-side,rgba(0,0,0,0) 89%,rgba(130,185,255,.55) 90.6%,rgba(90,150,255,.16) 94%,rgba(0,0,0,0) 100%)`,null,el);
  const dia=imagem(el,p.textura_dia||GLOBO_DIA),noite=imagem(el,p.textura_noite||GLOBO_NOITE);
  const modo=p.modo||'dia',lat0=(p.lat||15)*Math.PI/180,vel=p.vel!=null?p.vel:5,raio=p.raio||330;
  let TW=2048,TH=1024,TD=null,TN=null,mapa=null;
  function prep(){const c=document.createElement('canvas');c.width=TW;c.height=TH;const cg=c.getContext('2d');
    cg.drawImage(dia,0,0,TW,TH);TD=cg.getImageData(0,0,TW,TH).data;cg.drawImage(noite,0,0,TW,TH);TN=cg.getImageData(0,0,TW,TH).data;
    mapa=new Float32Array(N*N*3);const sl=Math.sin(lat0),cl=Math.cos(lat0);
    for(let y=0;y<N;y++)for(let x=0;x<N;x++){const u=(x-R+.5)/R,v=-(y-R+.5)/R,q=u*u+v*v,j=(y*N+x)*3;
      if(q>=1){mapa[j]=-1;continue}const z=Math.sqrt(1-q);const y1=v*cl+z*sl,z1=-v*sl+z*cl;
      const la=Math.asin(y1),lo=Math.atan2(u,z1);mapa[j]=Math.floor((Math.PI/2-la)/Math.PI*(TH-1))*TW;mapa[j+1]=lo/(2*Math.PI)*TW;
      // luz de cima-esquerda + borda mais escura (volume)
      mapa[j+2]=Math.max(.18,Math.min(1.15,.35+.85*(-.45*u+.5*v+.74*z)))*(.55+.45*Math.pow(z,.4))}}
  const pts=(p.pontos||[]).map((o,i)=>{const d=H('div',`position:absolute;width:12px;height:12px;margin:-6px 0 0 -6px;border-radius:50%;
      background:radial-gradient(circle,#fff6c8 0%,#ffbf3c 45%,rgba(255,150,30,0) 72%);opacity:0;z-index:5`,null,el);
    const l=o.rotulo?H('div',`position:absolute;font-family:${MONT};font-weight:800;font-size:22px;color:#fff;letter-spacing:.06em;
      text-transform:uppercase;text-shadow:0 2px 8px #000;opacity:0;z-index:6;white-space:nowrap`,o.rotulo,el):null;
    return {o,d,l,t0:(ev.pontos!=null?ev.pontos:.8)+i*(p.intervalo||.12)}});
  const txt=manchetes(el,p,ev);selo(el,p.selo,'baixo');
  return t=>{if(!mapa){if(!dia.complete||!dia.naturalWidth)return;prep()}
    const lon0=((p.lon||0)+t*vel)/360*TW,D=out.data;
    for(let i=0,j=0;i<N*N;i++,j+=3){const o=i*4;if(mapa[j]<0){D[o+3]=0;continue}
      let tx=Math.floor(mapa[j+1]+lon0+TW*1.5)%TW;if(tx<0)tx+=TW;const s=(mapa[j]+tx)*4,sh=mapa[j+2];
      if(modo==='dia'){D[o]=TD[s]*sh;D[o+1]=TD[s+1]*sh;D[o+2]=TD[s+2]*sh}
      else if(modo==='noite'){const L=TN[s]*.0039;D[o]=TN[s]*1.25+TD[s]*.08;D[o+1]=TN[s+1]*1.1+TD[s+1]*.08;D[o+2]=TN[s+2]*.8+TD[s+2]*.1;void L}
      else{const L=Math.max(0,TN[s]-60)*1.8;D[o]=TD[s]*sh*.45+L;D[o+1]=TD[s+1]*sh*.45+L*.72;D[o+2]=TD[s+2]*sh*.5+L*.25}
      D[o+3]=255}
    g.putImageData(out,0,0);
    const zz=ev.zoom!=null?mix(1,2.4,k(t,ev.zoom,ev.zoom+2.2,'inout')):1,sc=raio/R*zz;
    const tf=`scale(${sc.toFixed(4)})`;cv.style.transform=tf;atm.style.transform=tf;
    est.forEach((e,i)=>e.style.transform=`translate(${(-t*(4+i%5)).toFixed(1)}px,0)`);
    const sl=Math.sin(lat0),cl=Math.cos(lat0);
    pts.forEach(q=>{const la=q.o.lat*Math.PI/180,lo=(q.o.lon-(p.lon||0)-t*vel)*Math.PI/180;
      const x=Math.cos(la)*Math.sin(lo),y=Math.sin(la),z=Math.cos(la)*Math.cos(lo);const v=y*cl-z*sl,zv=y*sl+z*cl;
      const X=960+x*R*sc,Y=540-v*R*sc,a=k(t,q.t0,q.t0+.4)*(zv>0.05?1:0);
      q.d.style.left=X+'px';q.d.style.top=Y+'px';op(q.d,a*(.85+.15*Math.sin(t*3+q.t0*9)));
      q.d.style.transform=`scale(${(1+.5*(1-k(t,q.t0,q.t0+.5))).toFixed(2)})`;
      if(q.l){q.l.style.left=(X+14)+'px';q.l.style.top=(Y-14)+'px';op(q.l,a)}});
    txt(t)}};

// ---------- MAPA: satélite (automacao.mapas) com contorno, anéis, grade de pontos e marcadores ----------
// params: mapa (jpg), geo (json de limites; o render lê sozinho), foco [lat,lon], zoom (aprox. final, 1.12),
// contorno [[lat,lon],...] + contorno_rotulo, aneis {lat,lon,n,km}, grade true (pontos dentro do contorno),
// marcadores [{lat,lon,rotulo}], escurecer (0..1), texto/textos, credito
// ev: contorno, grade, aneis, marcador0.., zoom
MODELOS.mapa=(el,p,ev,dur)=>{
  const G=p.geo||{lat1:0,lat2:1,lon1:0,lon2:1,largura:2304,altura:1296};const W=G.largura||2304,Hh=G.altura||1296;
  const box=H('div',`position:absolute;left:${960-W/2}px;top:${540-Hh/2}px;width:${W}px;height:${Hh}px;transform-origin:50% 50%`,null,el);
  const im=H('img',`position:absolute;inset:0;width:100%;height:100%;filter:saturate(.8) contrast(1.06) brightness(${(1-(p.escurecer!=null?p.escurecer:.18)).toFixed(2)})`,null,box);im.src=p.mapa;
  const xy=(la,lo)=>[(lo-G.lon1)/(G.lon2-G.lon1)*W,(G.lat2-la)/(G.lat2-G.lat1)*Hh];
  const svg=S('svg',{viewBox:`0 0 ${W} ${Hh}`,style:`position:absolute;inset:0;width:${W}px;height:${Hh}px`},box);
  let contorno=null,area=null,cpts=[];
  if(p.contorno){cpts=p.contorno.map(c=>xy(c[0],c[1]));const d='M'+cpts.map(q=>q.map(v=>v.toFixed(1)).join(' ')).join('L')+'Z';
    area=S('path',{d,fill:'rgba(255,214,140,.16)',stroke:'none',opacity:0},svg);
    contorno=S('path',{d,fill:'none',stroke:'#f3d9a0','stroke-width':3.2,'stroke-linejoin':'round'},svg);contorno._t=tracar(contorno)}
  let grade=[];if(p.grade&&cpts.length){const xs=cpts.map(q=>q[0]),ys=cpts.map(q=>q[1]),pas=p.grade_passo||26;
    const dentro=(x,y)=>{let c=false;for(let i=0,j=cpts.length-1;i<cpts.length;j=i++){const [xi,yi]=cpts[i],[xj,yj]=cpts[j];
      if((yi>y)!==(yj>y)&&x<(xj-xi)*(y-yi)/(yj-yi)+xi)c=!c}return c};
    for(let y=Math.min(...ys);y<Math.max(...ys);y+=pas)for(let x=Math.min(...xs);x<Math.max(...xs);x+=pas){const jx=x+(rnd(x*y)-.5)*8,jy=y+(rnd(x+y*3)-.5)*8;
      if(dentro(jx,jy))grade.push({c:S('circle',{cx:jx,cy:jy,r:2.6,fill:'#ffe9b8',opacity:0},svg),o:rnd(jx*7+jy)})}}
  let aneis=[];if(p.aneis){const [cx,cy]=xy(p.aneis.lat,p.aneis.lon);const n=p.aneis.n||5,pxkm=W/((G.lon2-G.lon1)*111.32*Math.cos(p.aneis.lat*Math.PI/180));
    for(let i=0;i<n;i++)aneis.push(S('ellipse',{cx,cy,rx:(i+1)*(p.aneis.km||2)*pxkm,ry:(i+1)*(p.aneis.km||2)*pxkm*.62,fill:'none',stroke:'#fff','stroke-width':2,opacity:0},svg))}
  const marc=(p.marcadores||[]).map((m,i)=>{const [x,y]=xy(m.lat,m.lon);const c=S('circle',{cx:x,cy:y,r:9,fill:'none',stroke:'#fff','stroke-width':3,opacity:0},svg);
    const l=H('div',`position:absolute;left:${x-300}px;width:600px;top:${y+16}px;text-align:center;font-family:${MONT};font-weight:800;font-size:${m.tam||26}px;color:#fff;
      letter-spacing:.06em;text-transform:uppercase;text-shadow:0 2px 8px #000;opacity:0`,unid(m.rotulo||''),box);
    return {c,l,t0:ev['marcador'+i]!=null?ev['marcador'+i]:.6+i*.5}});
  const crot=p.contorno_rotulo&&cpts.length?H('div',`position:absolute;left:${cpts.reduce((a,q)=>a+q[0],0)/cpts.length-300}px;width:600px;
    top:${cpts.reduce((a,q)=>a+q[1],0)/cpts.length-16}px;text-align:center;font-family:${MONT};font-weight:800;font-size:28px;color:#fff;letter-spacing:.08em;
    text-shadow:0 2px 8px #000;opacity:0`,p.contorno_rotulo,box):null;
  const [fx,fy]=p.foco?xy(p.foco[0],p.foco[1]):[W/2,Hh/2];box.style.transformOrigin=`${fx}px ${fy}px`;
  const txt=manchetes(el,p,ev);selo(el,p.credito||G.credito,'cima');
  const tc=ev.contorno!=null?ev.contorno:.5,tg=ev.grade!=null?ev.grade:tc+1.6,ta=ev.aneis!=null?ev.aneis:.6,zf=p.zoom||1.12;
  return t=>{let z=mix(1,zf,k(t,0,dur,'inout'));if(ev.zoom!=null)z*=mix(1,1.35,k(t,ev.zoom,ev.zoom+1.6,'inout'));box.style.transform=`scale(${z.toFixed(4)})`;
    if(contorno){contorno._t(k(t,tc,tc+1.4,'inout'));op(area,k(t,tc+1,tc+1.6)*.9)}if(crot)op(crot,k(t,tc+1.2,tc+1.7));
    grade.forEach(q=>op(q.c,k(t,tg+q.o*1.6,tg+q.o*1.6+.25)*.9));
    aneis.forEach((a,i)=>{const t0=ta+i*.22;op(a,k(t,t0,t0+.4)*(.65-.08*i));a.style.transformOrigin='center';a.setAttribute('stroke-dasharray',i%2?'6 8':'none')});
    marc.forEach(m=>{op(m.c,k(t,m.t0,m.t0+.3));m.c.setAttribute('r',(9+6*(1-k(t,m.t0,m.t0+.5))).toFixed(1));op(m.l,k(t,m.t0+.1,m.t0+.5))});
    txt(t)}};

// ---------- CORTE: bloco de rocha em camadas (pseudo-3D) com reservatório, fluidos, poços, régua e caverna ----------
// params: vista: bloco|frente, camadas [{cor:'#8b5a44', h:1, nome, tipo:rocha|areia|sal|xisto}] (de cima para baixo),
// reservatorio (índice da camada com fluido), fluido: petroleo|agua|gas, topo: 'mapas/x.jpg' (superfície do bloco),
// pocos [{x:0..1, tipo:produtor|injetor, rotulo}], regua {rotulo:'3 KM (1,9 mi)'}, caverna {x,y,w,h} (0..1 na frente),
// mar true (água por cima), texto/textos, selo
// ev: poco0.. (furam), agua (a água empurra o petróleo, da esquerda), esvaziar (o reservatório encolhe e o chão afunda),
//     encher (a caverna enche), regua
MODELOS.corte=(el,p,ev,dur)=>{
  fundoEscuro(el,'#24272c');
  const cv=canvas(el);const g=cv.getContext('2d');
  const cam=p.camadas||[{cor:'#9a9489',h:1,tipo:'rocha'},{cor:'#3b3532',h:.35,tipo:'xisto'},{cor:'#b36a5a',h:.6,tipo:'rocha'},{cor:'#a98c5c',h:.9,tipo:'areia'},{cor:'#5c534d',h:.8,tipo:'rocha'}];
  const frente=p.vista==='frente';
  // geometria: frente do bloco (x0..x1, y0..y1) e profundidade em perspectiva (dx, dy) para o topo e a lateral
  const B=frente?{x0:-220,x1:2140,y0:p.mar?260:200,y1:1140,dx:0,dy:0}:{x0:420,x1:1500,y0:430,y1:900,dx:170,dy:-140};
  const tot=cam.reduce((a,c)=>a+(c.h||1),0);
  const tex=cam.map((c,i)=>{const base=hex(c.cor);
    return g.createPattern(ruido(256,256,i*13+3,base,c.tipo==='areia'?.35:c.tipo==='sal'?.18:.45,c.tipo!=='sal'),'repeat')});
  const texOleo=g.createPattern(ruido(128,128,77,[38,26,20],.5,false),'repeat'),texAgua=g.createPattern(ruido(128,128,91,[38,128,122],.35,false),'repeat');
  const topo=p.topo?imagem(el,p.topo):null;
  const res=p.reservatorio!=null?p.reservatorio:Math.min(3,cam.length-1);
  const ond=(x,i)=>Math.sin(x*.004+i*1.7)*10+Math.sin(x*.011+i*3.1)*5; // fronteiras onduladas
  const pocos=(p.pocos||[]).map((o,i)=>({o,t0:ev['poco'+i]!=null?ev['poco'+i]:.8+i*.9}));
  const rotPoco=pocos.map(q=>q.o.rotulo?H('div',`position:absolute;font-family:${MONT};font-weight:800;font-size:22px;color:#fff;letter-spacing:.06em;
    text-transform:uppercase;text-shadow:0 2px 8px #000;opacity:0;white-space:nowrap`,q.o.rotulo,el):null);
  const reg=p.regua?H('div',`position:absolute;font-family:${MONT};font-weight:800;font-size:24px;color:#fff;letter-spacing:.04em;text-transform:uppercase;text-shadow:0 2px 8px #000;opacity:0;white-space:nowrap`,unid(p.regua.rotulo||''),el):null;
  const txt=manchetes(el,p,ev);selo(el,p.selo===undefined?'ILUSTRAÇÃO':p.selo,'baixo');
  return t=>{g.clearRect(0,0,1920,1080);
    const desc=ev.esvaziar!=null?k(t,ev.esvaziar,ev.esvaziar+3,'inout'):0; // 0..1 compactação
    const sag=x=>{const c=(B.x0+B.x1)/2,w=(B.x1-B.x0)/2;const u=Math.max(0,1-Math.pow((x-c)/w,2));return desc*u*(frente?70:40)};
    // limites de camada (y no topo de cada camada) com afundamento acima do reservatório
    const H0=B.y1-B.y0;const lim=x=>{const ys=[];let y=B.y0;for(let i=0;i<=cam.length;i++){let yy=y+(i&&i<cam.length?ond(x,i):0);
      if(i<=res)yy+=sag(x);else if(i===res+1)yy+=0;ys.push(yy);if(i<cam.length){let h=(cam[i].h||1)/tot*H0;if(i===res)h-=0;y+=h}}return ys};
    const xs=[];for(let x=B.x0;x<=B.x1+1;x+=24)xs.push(x);const L=xs.map(lim);
    // lateral direita do bloco (mais escura)
    if(!frente){for(let i=0;i<cam.length;i++){const a=L[L.length-1][i],b=L[L.length-1][i+1];g.beginPath();g.moveTo(B.x1,a);g.lineTo(B.x1+B.dx,a+B.dy);
      g.lineTo(B.x1+B.dx,b+B.dy);g.lineTo(B.x1,b);g.closePath();g.fillStyle=tex[i];g.fill();g.fillStyle='rgba(0,0,0,.42)';g.fill()}
      // topo (superfície): mapa ou terra
      g.save();g.beginPath();g.moveTo(B.x0,L[0][0]);xs.forEach((x,j)=>g.lineTo(x,L[j][0]));g.lineTo(B.x1+B.dx,L[L.length-1][0]+B.dy);g.lineTo(B.x0+B.dx,L[0][0]+B.dy);g.closePath();g.clip();
      if(topo&&topo.complete&&topo.naturalWidth){const W=topo.naturalWidth,Hh=topo.naturalHeight,yt=L[0][0];
        g.setTransform((B.x1-B.x0)/W,0,-B.dx/Hh,-B.dy/Hh,B.x0+B.dx,yt+B.dy);g.drawImage(topo,0,0);g.setTransform(1,0,0,1,0,0)}
      else{g.fillStyle='#6d6a5f';g.fillRect(0,0,1920,1080)}g.fillStyle='rgba(255,255,255,.06)';g.fillRect(0,0,1920,1080);g.restore()}
    if(p.mar){g.fillStyle='#24545e';g.beginPath();g.moveTo(B.x0,B.y0-90);g.lineTo(B.x1,B.y0-90);xs.slice().reverse().forEach((x,j)=>g.lineTo(x,L[L.length-1-j][0]));g.closePath();g.fill();
      g.strokeStyle='rgba(180,230,235,.5)';g.lineWidth=3;g.beginPath();xs.forEach((x,j)=>g.lineTo(x,B.y0-90+Math.sin(x*.02+t*2)*3));g.stroke()}
    // frente: camadas
    for(let i=0;i<cam.length;i++){g.beginPath();xs.forEach((x,j)=>g.lineTo(x,L[j][i]));for(let j=xs.length-1;j>=0;j--)g.lineTo(xs[j],L[j][i+1]);g.closePath();
      g.save();g.translate(Math.sin(i)*40,0);g.fillStyle=tex[i];g.fill();g.restore();
      // fluido no reservatório: petróleo (escuro) e a água que avança da esquerda (ev.agua)
      if(i===res&&p.fluido!=='nenhum'){g.save();g.clip();const fa=ev.agua!=null?k(t,ev.agua,ev.agua+3.2,'inout'):0;const xa=B.x0+(B.x1-B.x0)*fa;
        g.globalAlpha=p.fluido==='agua'?.75:.82;g.fillStyle=p.fluido==='agua'?texAgua:texOleo;g.fillRect(xa,0,1920,1080);
        if(fa>0){g.fillStyle=texAgua;g.globalAlpha=.8;g.beginPath();g.moveTo(B.x0-10,0);for(let y=0;y<=1080;y+=20)g.lineTo(xa+Math.sin(y*.05+t*3)*14,y);g.lineTo(B.x0-10,1080);g.closePath();g.fill()}
        g.restore()}
      g.strokeStyle='rgba(0,0,0,.35)';g.lineWidth=2;g.beginPath();xs.forEach((x,j)=>g.lineTo(x,L[j][i]));g.stroke()}
    // caverna (sal): forma arredondada que enche de baixo (ev.encher)
    if(p.caverna){const c=p.caverna,cx=B.x0+(B.x1-B.x0)*(c.x||.5),cy=B.y0+H0*(c.y||.55),w=(B.x1-B.x0)*(c.w||.08),h=H0*(c.h||.4);
      g.save();g.beginPath();g.ellipse(cx,cy,w/2,h/2,0,0,Math.PI*2);g.fillStyle='#17110e';g.fill();g.clip();
      const nv=ev.encher!=null?k(t,ev.encher,ev.encher+3,'inout'):(c.nivel||0);g.fillStyle=c.fluido==='agua'?'#2a8a84':'#3a2618';g.fillRect(cx-w,cy+h/2-h*nv,w*2,h*nv);g.restore();
      g.strokeStyle='rgba(255,255,255,.25)';g.lineWidth=3;g.beginPath();g.ellipse(cx,cy,w/2,h/2,0,0,Math.PI*2);g.stroke()}
    // poços: um tubo que desce até o reservatório; injetor é azul
    pocos.forEach((q,i)=>{const x=B.x0+(B.x1-B.x0)*q.o.x,j=Math.round((x-B.x0)/24);const yA=L[Math.max(0,Math.min(j,L.length-1))][0],yB=L[Math.max(0,Math.min(j,L.length-1))][res]+30;
      const a=k(t,q.t0,q.t0+1.6,'inout');const yb=mix(yA,yB,a);g.fillStyle=q.o.tipo==='injetor'?'#4cc6d8':'#d9d4cc';g.fillRect(x-6,yA-60,12,yb-yA+60);
      g.fillStyle='#333';g.fillRect(x-16,yA-70,32,14);if(q.o.tipo==='injetor'&&a>=1){g.fillStyle='rgba(76,198,216,.35)';g.beginPath();g.arc(x,yb,30+12*Math.sin(t*3),0,Math.PI*2);g.fill()}
      const r=rotPoco[i];if(r){r.style.left=(x+20)+'px';r.style.top=(yA-90)+'px';op(r,k(t,q.t0,q.t0+.4))}});
    // régua de profundidade à esquerda
    if(reg){const x=B.x0+(frente?160:-40),a=k(t,ev.regua!=null?ev.regua:.6,(ev.regua!=null?ev.regua:.6)+.8,'inout'),y0=L[0][0],y1=mix(y0,L[0][res+1],a);
      g.strokeStyle='rgba(255,255,255,.85)';g.lineWidth=2;g.beginPath();g.moveTo(x,y0);g.lineTo(x,y1);g.moveTo(x-10,y0);g.lineTo(x+10,y0);g.moveTo(x-10,y1);g.lineTo(x+10,y1);g.stroke();
      reg.style.left=(x+18)+'px';reg.style.top=((y0+y1)/2-16)+'px';op(reg,a)}
    // luz: vinheta de cima e brilho de borda
    const gr=g.createLinearGradient(0,0,0,1080);gr.addColorStop(0,'rgba(255,240,220,.05)');gr.addColorStop(1,'rgba(0,0,0,.35)');g.fillStyle=gr;g.fillRect(0,0,1920,1080);
    txt(t)}};

// ---------- GRÃOS: rocha vista de perto (poros entre os grãos), fluido que troca, compactação ----------
// params: fluido: petroleo|agua|vazio, n (grãos, 70), escala {rotulo:'UM FIO DE CABELO'}, texto/textos, selo
// ev: agua (a água ocupa os poros), espreme (os grãos se apertam), mostrar_poros (escurece os grãos e acende os poros)
MODELOS.graos=(el,p,ev,dur)=>{
  const cv=canvas(el);const g=cv.getContext('2d');const n=p.n||70;
  const gs=[];const cols=Math.ceil(Math.sqrt(n*16/9)),rows=Math.ceil(n/cols);
  for(let r=0;r<=rows;r++)for(let c=0;c<=cols;c++){const s=r*97+c*13;const x=(c+.5+(rnd(s)-.5)*.55)*1920/cols,y=(r+.5+(rnd(s+1)-.5)*.55)*1080/rows;
    const R=(Math.min(1920/cols,1080/rows)*.5)*(.82+rnd(s+2)*.32);const pts=[...Array(11)].map((_,i)=>{const a=i/11*Math.PI*2,rr=R*(.82+rnd(s+i*3)*.22);return [Math.cos(a)*rr,Math.sin(a)*rr]});
    // sprite sombreado de cada grão
    const sp=document.createElement('canvas');sp.width=sp.height=Math.ceil(R*2.4);const q=sp.getContext('2d');q.translate(sp.width/2,sp.height/2);
    const sh=q.createRadialGradient(R*.08,R*.12,R*.6,R*.08,R*.12,R*1.18);sh.addColorStop(0,'rgba(0,0,0,.5)');sh.addColorStop(1,'rgba(0,0,0,0)');
    q.fillStyle=sh;q.fillRect(-R*1.2,-R*1.2,R*2.4,R*2.4); // sombra de contato no fluido (volume, sem filtro de desfoque)
    q.beginPath();pts.forEach((v,i)=>i?q.lineTo(v[0],v[1]):q.moveTo(v[0],v[1]));q.closePath();
    const rg=q.createRadialGradient(-R*.35,-R*.4,R*.1,0,0,R*1.1);rg.addColorStop(0,'#f2eadc');rg.addColorStop(.6,'#cbbca5');rg.addColorStop(1,'#7d705f');q.fillStyle=rg;q.fill();
    q.save();q.clip();for(let i=0;i<60;i++){q.fillStyle=`rgba(${rnd(s+i)>.5?'255,255,255':'60,50,40'},${(.05+rnd(s+i*5)*.12).toFixed(2)})`;q.fillRect((rnd(s+i*7)-.5)*2*R,(rnd(s+i*11)-.5)*2*R,2+rnd(i)*6,1+rnd(i+3)*3)}q.restore();
    q.strokeStyle='rgba(40,30,22,.5)';q.lineWidth=2;q.stroke();gs.push({x,y,sp,r:rnd(s+5)*Math.PI*2})}
  const brilho=H('div','position:absolute;inset:0;background:radial-gradient(ellipse at 30% 25%,rgba(255,245,225,.12),rgba(0,0,0,.45) 85%);pointer-events:none',null,el);
  const esc=p.escala?H('div',`position:absolute;left:0;right:0;top:820px;text-align:center;font-family:${MONT};font-weight:800;font-size:26px;color:#fff;letter-spacing:.08em;text-transform:uppercase;text-shadow:0 2px 8px #000;opacity:0`,
    `<div style="width:420px;height:3px;background:#fff;margin:0 auto 14px;box-shadow:0 0 6px #000"></div>${unid(p.escala.rotulo||'')}`,el):null;
  const txt=manchetes(el,p,ev);selo(el,p.selo===undefined?'ILUSTRAÇÃO':p.selo,'baixo');
  const cor=p.fluido==='agua'?'#2c8e88':p.fluido==='vazio'?'#14110f':'#2a1c14';
  return t=>{const fa=ev.agua!=null?k(t,ev.agua,ev.agua+3,'inout'):0,es=ev.espreme!=null?k(t,ev.espreme,ev.espreme+2.5,'inout'):0;
    const z=1+.05*k(t,0,dur,'inout');
    g.fillStyle=cor;g.fillRect(0,0,1920,1080);
    if(fa>0){const xa=-200+2400*fa;const gr=g.createLinearGradient(xa-260,0,xa,0);gr.addColorStop(0,'#2c8e88');gr.addColorStop(1,'rgba(44,142,136,0)');g.fillStyle='#2c8e88';g.fillRect(0,0,Math.max(0,xa-260),1080);g.fillStyle=gr;g.fillRect(xa-260,0,260,1080)}
    // brilho do fluido que se mexe
    g.fillStyle='rgba(255,255,255,.04)';for(let i=0;i<6;i++){g.beginPath();g.ellipse((i*380+t*30)%2200-140,200+i*150+Math.sin(t+i)*30,160,40,0,0,Math.PI*2);g.fill()}
    g.save();g.translate(960,540);g.scale(z,z);g.translate(-960,-540);
    gs.forEach(o=>{const x=mix(o.x,960+(o.x-960)*.9,es),y=mix(o.y,540+(o.y-540)*.9,es),s=1+es*.1;g.save();g.translate(x,y);g.rotate(o.r);g.scale(s,s);
      g.shadowColor='rgba(0,0,0,.55)';g.shadowBlur=0;g.drawImage(o.sp,-o.sp.width/2,-o.sp.height/2);g.restore()});
    g.restore();if(esc)op(esc,k(t,.6,1.1));txt(t)}};

// ---------- GRÁFICO DE LINHA: fundo escuro, eixo de anos, linha que se desenha, ponto final e fonte ----------
// params: titulo, serie [[x,y],...], x:[min,max,passo], y:[min,max,passo], y_rotulo (ex.: '{v} m'), y_unid ('({f} ft)' opcional:
// f = v*3.28), marca {x,rotulo}, destaque (texto embaixo, ex.: '−60 cm POR ANO (2 ft)'), fonte, cor
// ev: linha (começa a desenhar), marca, destaque
MODELOS.grafico_linha=(el,p,ev,dur)=>{
  fundoEscuro(el,'#1b1d21');
  const X0=360,X1=1600,Y0=330,Y1=790;const [xa,xb,xp]=p.x||[0,10,2],[ya,yb,yp]=p.y||[0,10,2];
  const px=x=>X0+(x-xa)/(xb-xa)*(X1-X0),py=y=>Y0+(yb-y)/(yb-ya)*(Y1-Y0);
  const svg=S('svg',{viewBox:'0 0 1920 1080'},el);
  const tit=H('div',`position:absolute;left:0;right:0;top:190px;text-align:center;font-family:${MONT};font-weight:800;font-size:44px;color:#fff;letter-spacing:.03em;text-transform:uppercase;opacity:0`,unid(p.titulo||''),el);
  for(let y=ya;y<=yb+1e-9;y+=yp){S('line',{x1:X0,x2:X1,y1:py(y),y2:py(y),stroke:'rgba(255,255,255,.12)','stroke-width':2},svg);
    const lab=(p.y_rotulo||'{v}').replace('{v}',+y.toFixed(2))+(p.y_unid?' '+p.y_unid.replace('{f}',Math.round(y*3.28)):'');
    H('div',`position:absolute;left:${X0-260}px;width:240px;top:${py(y)-15}px;text-align:right;font-family:${MONT};font-size:24px;color:rgba(255,255,255,.8)`,unid(lab),el)}
  for(let x=xa;x<=xb+1e-9;x+=xp)H('div',`position:absolute;left:${px(x)-60}px;width:120px;top:${Y0-50}px;text-align:center;font-family:${MONT};font-size:24px;color:rgba(255,255,255,.8)`,String(x),el);
  const s=p.serie||[[xa,ya],[xb,yb]];const P2=s.map(v=>[px(v[0]),py(v[1])]);
  let d=`M${P2[0][0]} ${P2[0][1]}`;for(let i=1;i<P2.length;i++){const p0=P2[i-2]||P2[i-1],p1=P2[i-1],p2=P2[i],p3=P2[i+1]||p2;
    d+=` C${p1[0]+(p2[0]-p0[0])/6} ${p1[1]+(p2[1]-p0[1])/6} ${p2[0]-(p3[0]-p1[0])/6} ${p2[1]-(p3[1]-p1[1])/6} ${p2[0]} ${p2[1]}`}
  const cor=p.cor||'#f5b54a';
  const halo=S('path',{d,fill:'none',stroke:cor,'stroke-width':12,opacity:.18,'stroke-linecap':'round'},svg),lin=S('path',{d,fill:'none',stroke:cor,'stroke-width':4,'stroke-linecap':'round'},svg);
  const th=tracar(halo),tl=tracar(lin);const dot=S('circle',{r:9,fill:cor,opacity:0},svg);const L=lin.getTotalLength();
  let mk=null;if(p.marca){const mx=px(p.marca.x);let my=py(s[s.length-1][1]);for(let i=1;i<s.length;i++)if(s[i][0]>=p.marca.x){const a=(p.marca.x-s[i-1][0])/(s[i][0]-s[i-1][0]);my=py(mix(s[i-1][1],s[i][1],a));break}
    mk=S('circle',{cx:mx,cy:my,r:16,fill:'none',stroke:'#fff','stroke-width':3,opacity:0},svg)}
  const dest=p.destaque?H('div',`position:absolute;left:0;right:0;top:850px;text-align:center;font-family:${MONT};font-weight:800;font-size:46px;color:#fff;text-transform:uppercase;opacity:0`,unid(p.destaque),el):null;
  if(p.fonte)H('div',`position:absolute;right:120px;top:${Y1+40}px;font-family:${MONT};font-size:20px;color:rgba(255,255,255,.55)`,'Fonte: '+p.fonte,el);
  const tl0=ev.linha!=null?ev.linha:.6,tld=p.duracao_linha||Math.min(4,Math.max(2,dur*.45));
  return t=>{op(tit,k(t,0,.5));const a=k(t,tl0,tl0+tld,'inout');tl(a);th(a);const q=lin.getPointAtLength(L*a);dot.setAttribute('cx',q.x);dot.setAttribute('cy',q.y);op(dot,a>0?1:0);
    if(mk){const tm=ev.marca!=null?ev.marca:tl0+tld+.3;op(mk,k(t,tm,tm+.3));mk.setAttribute('r',(16+8*(1-k(t,tm,tm+.5))).toFixed(1))}
    if(dest){const td=ev.destaque!=null?ev.destaque:tl0+tld*.6;op(dest,k(t,td,td+.4))}}};

// ---------- LIVRO: livro didático aberto (perspectiva) com um diagrama e o carimbo "IDEIA EQUIVOCADA" ----------
// params: titulo_pagina, legenda_figura, diagrama: 'poco' (torre + "lago" de petróleo) ou imagem (jpg), carimbo ('IDEIA EQUIVOCADA')
// ev: carimbo, zoom (aproxima do diagrama)
MODELOS.livro=(el,p,ev,dur)=>{
  H('div','position:absolute;inset:0;background:radial-gradient(ellipse at 50% 40%,#5a1418 0%,#24070a 85%)',null,el);
  const cena=H('div','position:absolute;inset:0;perspective:1600px',null,el);
  const liv=H('div',`position:absolute;left:330px;top:200px;width:1260px;height:760px;transform-origin:50% 60%;transform:rotateX(38deg) rotateZ(-8deg);
    box-shadow:0 60px 90px rgba(0,0,0,.6)`,null,cena);
  const pg=(lado)=>H('div',`position:absolute;top:0;${lado}:0;width:630px;height:760px;background:linear-gradient(${lado==='left'?'90deg':'270deg'},#d9d0bd 0%,#efe8d8 12%,#f4eee1 100%);
    ${lado==='left'?'border-radius:10px 0 0 10px':'border-radius:0 10px 10px 0'}`,null,liv);
  const esq=pg('left'),dir=pg('right');
  H('div',`position:absolute;left:70px;top:70px;font-family:Georgia,serif;font-size:46px;color:#2b2b2b;font-style:italic`,p.titulo_pagina||'O petróleo',esq);
  for(let i=0;i<14;i++)H('div',`position:absolute;left:70px;top:${160+i*34}px;width:${380+rnd(i)*100}px;height:9px;background:rgba(60,60,60,.25);border-radius:4px`,null,esq);
  const svg=S('svg',{viewBox:'0 0 630 760',style:'position:absolute;inset:0;width:630px;height:760px'},dir);
  if(p.imagem){const im=H('img','position:absolute;left:50px;top:90px;width:530px;height:420px;object-fit:cover',null,dir);im.src=p.imagem}
  else{['#d9b48a','#c99a6b','#b5835c','#a57250'].forEach((c,i)=>S('path',{d:`M40 ${260+i*70} Q315 ${235+i*70} 590 ${262+i*70} L590 ${330+i*70} Q315 ${305+i*70} 40 ${332+i*70}Z`,fill:c},svg));
    S('ellipse',{cx:330,cy:470,rx:180,ry:48,fill:'#1d1714'},svg);S('path',{d:'M300 250 L322 70 L338 70 L360 250 M305 210 L355 210 M310 170 L350 170 M315 130 L345 130 M305 210 L350 170 L310 130 M355 210 L310 170 L350 130',fill:'none',stroke:'#333','stroke-width':4},svg);
    S('path',{d:'M330 250 L330 440',stroke:'#b23a2e','stroke-width':8},svg);
    (p.rotulos||['Torre de perfuração','Poço','Petróleo']).map((tx,i)=>[tx,[400,90,400][i],[110,300,520][i]]).forEach(([tx,x,y])=>{const e=S('text',{x,y,'font-family':'Georgia,serif','font-size':26,fill:'#333','font-style':'italic'},svg);e.textContent=tx})}
  H('div',`position:absolute;left:50px;top:560px;width:530px;font-family:Georgia,serif;font-size:20px;color:#7a1f1f`,'<b>FIGURA 4.7</b> '+(p.legenda_figura||'Modelo hipotético de um reservatório.'),dir);
  const lap=H('div','position:absolute;left:1420px;top:520px;width:18px;height:360px;background:linear-gradient(90deg,#d7a13a,#f2c35a,#b8862c);transform:rotate(18deg);border-radius:4px',null,el);
  const car=H('div',`position:absolute;left:0;right:0;top:850px;text-align:center;font-family:${MONT};font-weight:800;font-size:46px;color:#fff;letter-spacing:.04em;text-transform:uppercase;text-shadow:0 2px 12px #000;opacity:0`,p.carimbo||'IDEIA EQUIVOCADA',el);
  const tc=ev.carimbo!=null?ev.carimbo:1.2;const txt=manchetes(el,p,ev);
  return t=>{txt(t);const z=ev.zoom!=null?k(t,ev.zoom,ev.zoom+2,'inout'):k(t,0,dur,'inout')*.4;
    liv.style.transform=`rotateX(${mix(38,30,z)}deg) rotateZ(${mix(-8,-4,z)}deg) translate(${mix(0,-260,z)}px,${mix(0,-60,z)}px) scale(${mix(1,1.45,z)})`;
    op(car,k(t,tc,tc+.3));car.style.transform=`scale(${mix(1.25,1,k(t,tc,tc+.35,'out')).toFixed(3)})`;void lap}};

// ---------- RÉGUA: profundidade/altura que desce até o valor ("−9 METROS (30 ft)") ----------
// params: inicio ('ANTES'), valor (texto), fracao (0..1 até onde desce), marcas (n)
MODELOS.regua=(el,p,ev,dur)=>{
  fundoEscuro(el,'#1c1e22');const svg=S('svg',{viewBox:'0 0 1920 1080'},el);const x=960,y0=200,y1=880,n=p.marcas||5;
  S('line',{x1:x,x2:x,y1:y0,y2:y1,stroke:'rgba(255,255,255,.7)','stroke-width':3},svg);
  for(let i=0;i<=n;i++)S('line',{x1:x-14,x2:x+14,y1:mix(y0,y1,i/n),y2:mix(y0,y1,i/n),stroke:'rgba(255,255,255,.7)','stroke-width':3},svg);
  H('div',`position:absolute;left:${x-100}px;width:200px;top:${y0-44}px;text-align:center;font-family:${MONT};font-weight:800;font-size:20px;color:rgba(255,255,255,.75);letter-spacing:.1em`,p.inicio||'ANTES',el);
  const m=S('path',{d:'M-22 0 L0 -12 L0 12Z',fill:'#fff'},svg);
  const v=H('div',`position:absolute;width:520px;text-align:right;font-family:${MONT};font-weight:800;font-size:44px;color:#fff;text-transform:uppercase;opacity:0`,unid(p.valor||''),el);
  const t0=ev.desce!=null?ev.desce:.5;const txt=manchetes(el,p,ev);
  return t=>{txt(t);const a=k(t,t0,t0+2.2,'inout'),y=mix(y0,mix(y0,y1,p.fracao!=null?p.fracao:1),a);tr(m,x-18,y);v.style.left=(x-560)+'px';v.style.top=(y-28)+'px';op(v,k(t,t0+.3,t0+.8))}};

// ---------- FOTO: imagem real em tela cheia, gradação escura, aproximação lenta, crédito no canto e manchete ----------
// params: imagem, credito, foco ('50% 50%'), texto/textos
MODELOS.foto=(el,p,ev,dur)=>{
  const im=H('img',`position:absolute;inset:0;width:1920px;height:1080px;object-fit:cover;object-position:${p.foco||'50% 50%'};filter:saturate(.75) contrast(1.05) brightness(.82)`,null,el);im.src=p.imagem;
  H('div','position:absolute;inset:0;background:linear-gradient(rgba(0,0,0,.25),rgba(0,0,0,0) 30%,rgba(0,0,0,0) 65%,rgba(0,0,0,.45))',null,el);
  selo(el,p.credito,'cima');const txt=manchetes(el,p,ev);
  return t=>{im.style.transform=`scale(${(1.02+.06*k(t,0,dur,'lin')).toFixed(4)})`;txt(t)}};

// Os modelos acima já têm movimento próprio; o reenquadramento automático vale para os que não cortam texto
['globo','mapa','corte','graos'].forEach(m=>REENQ.add(m));
})();
