"""Identidade visual e thumbs do canal So Why Do We? desenhadas com as mesmas peças do motion (palco.html).
Uso: python3 canal_psicologia/desenhar.py identidade|thumbs <saida_dir>"""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from automacao.motion import render
from playwright.sync_api import sync_playwright

BASE = """
document.getElementById('leg').remove();document.getElementById('vinheta').style.display='none';
P=pal('psicologia');for(const c in P)document.documentElement.style.setProperty('--'+c,P[c]);
document.documentElement.style.setProperty('--fonte','Mont');
const palco=document.getElementById('palco');palco.innerHTML='';
const W=%d,Hh=%d;document.body.style.width=W+'px';document.body.style.height=Hh+'px';
palco.style.width=W+'px';palco.style.height=Hh+'px';
const fundoDiv=H('div',`position:absolute;inset:0;background:radial-gradient(ellipse at 50%% 42%%,${P.fundo1} 0%%,${P.fundo2} 100%%)`,null,palco);
function svgN(){return S('svg',{viewBox:`0 0 ${W} ${Hh}`,style:`position:absolute;inset:0;width:${W}px;height:${Hh}px`},palco)}
function estrelas(svg,n){for(let i=0;i<n;i++)S('circle',{cx:rnd(i)*W,cy:rnd(i+50)*Hh,r:1+rnd(i+9)*2.4,fill:P.ouro2,opacity:.15+.35*rnd(i+3)},svg)}
function lacos(g,lista){lista.forEach(([x,y,r,cor,ab],i)=>{const c=S('circle',{cx:x,cy:y,r,fill:'none',stroke:cor,'stroke-width':r*.22,'stroke-linecap':'round'},g);
  const L=2*Math.PI*r;c.style.strokeDasharray=L;c.style.strokeDashoffset=L*ab;c.setAttribute('transform',`rotate(${i*70-40} ${x} ${y})`)})}
"""

def tela(pg, w, h, js, destino):
    pg.set_viewport_size({"width": w, "height": h})
    pg.goto(render.PALCO.resolve().as_uri())
    pg.evaluate("()=>document.fonts.ready")
    pg.evaluate("()=>{" + (BASE % (w, h)) + js + "}")
    pg.wait_for_timeout(300)
    pg.screenshot(path=str(destino), type="png")
    print(destino)

CEREBRO = """
function cerebro(svg,x,y,s,brilhoForte){const c=cerebroPath(svg,x,y,s);c.des(1);c.sul.forEach(f=>f(1));
  c.g.querySelector('path').setAttribute('stroke-width',brilhoForte?8:6);return c}
"""

def identidade(pasta):
    with sync_playwright() as p:
        nav = p.chromium.launch(executable_path=render._chromium(), args=["--allow-file-access-from-files"])
        pg = nav.new_page()
        # foto de perfil (800x800, recorte circular no YouTube)
        tela(pg, 800, 800, CEREBRO + """
          const svg=svgN();estrelas(svg,30);brilho(palco,400,380,330,'rgba(255,194,92,.28)');
          const svg2=svgN();const c=cerebro(svg2,400,395,1.25,true);
          lacos(c.g,[[-95,-40,40,P.azul,.3],[25,-70,34,P.ouro2,.28],[105,5,30,P.azul,.33]]);
          const q=S('text',{x:400,y:470,'text-anchor':'middle','font-family':'Mont','font-size':150,'font-weight':700,fill:P.ouro},svg2);q.textContent='?';
        """, pasta / "perfil_800.png")
        # banner (2560x1440; área segura no meio: 1546x423)
        tela(pg, 2560, 1440, CEREBRO + """
          const svg=svgN();estrelas(svg,120);brilho(palco,1280,720,700,'rgba(95,196,214,.12)');
          const svg2=svgN();const c=cerebro(svg2,860,735,.62,true);
          lacos(c.g,[[-95,-40,40,P.azul,.3],[25,-70,34,P.ouro2,.28],[105,5,30,P.azul,.33]]);
          const t=H('div',`position:absolute;left:1030px;top:610px;font-family:Mont;font-size:112px;font-weight:700;color:${P.ouro2};letter-spacing:.01em;white-space:nowrap`,'So Why Do <span style="color:'+P.ouro+'">We?</span>',palco);
          H('div',`position:absolute;left:1036px;top:752px;font-family:Mont;font-size:40px;color:${P.texto};letter-spacing:.14em;text-transform:uppercase`,'the science behind what you do',palco);
          // laços abertos decorativos nas bordas (fora da área segura)
          const g=S('g',{opacity:.35},svg);lacos(g,[[220,300,90,P.azul,.3],[2350,1150,120,P.ouro,.3],[2300,260,60,P.ouro2,.35],[300,1180,70,P.ouro,.3]]);
        """, pasta / "banner_2560x1440.png")
        # marca d'água do YouTube (150x150, fundo transparente não necessário)
        tela(pg, 300, 300, CEREBRO + """
          const svg2=svgN();const c=cerebro(svg2,150,150,.48,true);lacos(c.g,[[-95,-40,40,P.azul,.3],[25,-70,34,P.ouro2,.28],[105,5,30,P.azul,.33]]);
        """, pasta / "marca_dagua_300.png")
        nav.close()

def thumbs(pasta):
    with sync_playwright() as p:
        nav = p.chromium.launch(executable_path=render._chromium(), args=["--allow-file-access-from-files"])
        pg = nav.new_page()
        texto = """function grande(txt,x,y,tam,cor,alin){return H('div',`position:absolute;left:${x}px;top:${y}px;width:${alin==='c'?W:640}px;${alin==='c'?'left:0;text-align:center;':''}
          font-family:Mont;font-weight:700;font-size:${tam}px;line-height:.95;color:${cor};text-transform:uppercase;letter-spacing:-.01em;
          -webkit-text-stroke:3px #050912;paint-order:stroke fill;text-shadow:0 8px 26px rgba(0,0,0,.75)`,txt,palco)}"""
        # 1) objeto: cérebro com laços abertos brilhando
        tela(pg, 1280, 720, CEREBRO + texto + """
          const svg=svgN();estrelas(svg,40);brilho(palco,420,370,420,'rgba(255,194,92,.35)');
          const s2=svgN();const c=cerebro(s2,430,380,1.35,true);c.g.querySelector('path').setAttribute('stroke-width',9);
          lacos(c.g,[[-110,-50,46,P.azul,.3],[20,-90,40,P.ouro2,.28],[120,0,38,P.azul,.33],[-30,40,34,P.ouro2,.3]]);
          grande('STILL<br>OPEN…',740,190,138,P.ouro);grande('in your head',748,490,52,P.ouro2);
        """, pasta / "thumb_1_objeto.png")
        # 2) rosto: personagem genérico acordado às 2h com balões de tarefas
        tela(pg, 1280, 720, texto + """
          P=pal('noite');document.documentElement.style.setProperty('--ouro',P.ouro);
          fundoDiv.style.background=`radial-gradient(ellipse at 40% 40%,${P.fundo1} 0%,${P.fundo2} 100%)`;
          const svg=svgN();estrelas(svg,50);S('circle',{cx:1130,cy:120,r:60,fill:'#fff3d0'},svg);S('circle',{cx:1158,cy:104,r:56,fill:P.fundo1},svg);
          brilho(palco,360,330,330,'rgba(255,194,92,.25)');
          const s2=svgN();const per=personagem(s2,{roupa:'#9fb4d6',faixa:'#2b3a5c'});per.pose(1,{});tr(per.g,330,880,1.75);per.g.querySelectorAll("ellipse").forEach(e=>{if(+e.getAttribute("rx")===6){e.setAttribute("rx",10);e.setAttribute("ry",12);e.setAttribute("fill","#fff");e.setAttribute("stroke","#2a1d18");e.setAttribute("stroke-width",3);S("circle",{cx:+e.getAttribute("cx"),cy:-98,r:5,fill:"#2a1d18"},e.parentNode)}});
          ['✉️','📞','📝','⏳'].forEach((e,i)=>{const a=[[-60,-80],[620,40],[640,330],[-40,330]][i];
            H('div',`position:absolute;left:${a[0]+40}px;top:${a[1]+130}px;width:110px;height:110px;border-radius:50%;background:rgba(255,255,255,.1);
              border:4px solid ${i%2?'#5fc4d6':'#ffc25c'};display:flex;align-items:center;justify-content:center;font-size:60px`,e,palco)});
          grande('2 AM',760,170,180,'#ffc25c');grande('brain<br>won\\'t stop',766,380,70,'#fff4dc');
        """, pasta / "thumb_2_rosto.png")
        # 3) antes/depois: 1927 x hoje
        tela(pg, 1280, 720, texto + """
          const esq=H('div',`position:absolute;left:0;top:0;width:640px;height:720px;background:radial-gradient(ellipse at 50% 45%,#3a2a1c,#120c07)`,null,palco);
          const dir=H('div',`position:absolute;left:640px;top:0;width:640px;height:720px;background:radial-gradient(ellipse at 50% 45%,#2b1a4f,#0a0616)`,null,palco);
          H('div',`position:absolute;left:632px;top:0;width:16px;height:720px;background:#ffc25c;box-shadow:0 0 30px #ffc25c`,null,palco);
          grande('1927',60,120,170,'#e6b56a');H('div',`position:absolute;left:70px;top:300px;font-size:150px`,'🧠✅',palco);
          grande('TODAY',700,120,150,'#c9a6ff');H('div',`position:absolute;left:740px;top:300px;font-size:150px`,'🧠❓',palco);
          H('div','position:absolute;left:0;right:0;top:540px;height:150px;background:rgba(5,9,18,.78)',null,palco);grande('was it wrong?',0,565,96,'#fff4dc','c');
        """, pasta / "thumb_3_antes_depois.png")
        nav.close()

TEXTO = """function grande(txt,x,y,tam,cor,alin){return H('div',`position:absolute;left:${x}px;top:${y}px;width:${alin==='c'?W:640}px;${alin==='c'?'left:0;text-align:center;':''}
  font-family:Mont;font-weight:700;font-size:${tam}px;line-height:.95;color:${cor};text-transform:uppercase;letter-spacing:-.01em;
  -webkit-text-stroke:3px #050912;paint-order:stroke fill;text-shadow:0 8px 26px rgba(0,0,0,.75)`,txt,palco)}"""


def thumbs_procrastinacao(pasta):
    """Thumbs do vídeo 2 (procrastinação, 2026-12-24): título "Why You Procrastinate (It's Not Laziness)";
    as palavras da thumb não repetem o título."""
    with sync_playwright() as p:
        nav = p.chromium.launch(executable_path=render._chromium(), args=["--allow-file-access-from-files"])
        pg = nav.new_page()
        # 1) objeto: a tarefa com a nuvem de chuva em cima
        tela(pg, 1280, 720, TEXTO + """
          const svg=svgN();estrelas(svg,40);brilho(palco,400,400,420,'rgba(95,196,214,.28)');
          const card=H('div',`position:absolute;left:190px;top:330px;width:420px;height:300px;border-radius:30px;background:rgba(255,255,255,.1);border:5px solid ${P.linha};
            display:flex;flex-direction:column;align-items:center;justify-content:center`,null,palco);
          H('div','font-size:130px;line-height:1','📄',card);H('div',`font-family:Mont;font-weight:700;font-size:46px;color:${P.ouro2};margin-top:12px`,'THE TASK',card);
          const s2=svgN();const nv=S('g',{transform:'translate(400 230) scale(1.7)'},s2);
          [[0,0,70],[-75,18,52],[80,16,58],[-30,-38,55],[38,-30,50]].forEach(([x,y,r])=>S('circle',{cx:x,cy:y,r,fill:'#4a5268'},nv));
          for(let i=0;i<7;i++)S('line',{x1:-90+i*30,y1:70,x2:-102+i*30,y2:112,stroke:'#8fb0d6','stroke-width':6,'stroke-linecap':'round'},nv);
          grande("IT'S A<br>MOOD",700,190,150,P.ouro);grande('not a flaw',708,500,58,P.ouro2);
        """, pasta / "thumb_1_objeto.png")
        # 2) rosto: personagem genérico preocupado, celular na mão, à noite
        tela(pg, 1280, 720, TEXTO + """
          P=pal('noite');fundoDiv.style.background=`radial-gradient(ellipse at 35% 40%,${P.fundo1} 0%,${P.fundo2} 100%)`;
          const svg=svgN();estrelas(svg,50);brilho(palco,350,330,330,'rgba(255,194,92,.25)');
          const s2=svgN();const per=personagem(s2,{roupa:'#9fb4d6',faixa:'#2b3a5c',barba:false});per.pose(1,{preocupado:.9,sorriso:-.6,bracoUp:.55,olhar:.6});tr(per.g,330,900,1.8);
          H('div','position:absolute;left:660px;top:470px;font-size:120px;transform:rotate(-14deg)','📱',palco);
          grande('LATER',760,190,150,'#fff4dc');grande('(again)',750,350,80,'#ffc25c');
        """, pasta / "thumb_2_rosto.png")
        # 3) antes/depois: você agora x você no futuro (um estranho)
        tela(pg, 1280, 720, TEXTO + """
          const dir=H('div',`position:absolute;left:640px;top:0;width:640px;height:720px;background:radial-gradient(ellipse at 50% 45%,#2b1a4f,#0a0616)`,null,palco);
          H('div',`position:absolute;left:632px;top:0;width:16px;height:720px;background:#ffc25c;box-shadow:0 0 30px #ffc25c`,null,palco);
          const s2=svgN();const a=personagem(s2,{roupa:'#2f7f8f',faixa:'#1d3a52'});a.pose(1,{sorriso:.7});tr(a.g,320,800,1.4);
          const gb=S('g',{},s2);const b=personagem(gb,{roupa:'#2f7f8f',faixa:'#1d3a52',cabelo:'#a3a3a3'});b.pose(1,{sorriso:-.2});tr(b.g,960,800,1.4);
          gb.style.filter='grayscale(1) brightness(.4)';
          H('div',`position:absolute;left:900px;top:190px;width:120px;text-align:center;font-family:Mont;font-weight:700;font-size:150px;color:#e8e8f0`,'?',palco);
          grande('YOU',60,60,110,P.ouro);grande('FUTURE YOU',680,70,84,'#c9a6ff');
          H('div','position:absolute;left:0;right:0;top:560px;height:140px;background:rgba(5,9,18,.8)',null,palco);grande('a stranger?',0,578,100,'#fff4dc','c');
        """, pasta / "thumb_3_antes_depois.png")
        nav.close()

def thumbs_esquecimento(pasta):
    """Thumbs do vídeo 3 (curva do esquecimento, 2026-12-28): título "Why You Forget Almost Everything You Learn";
    as palavras da thumb não repetem o título."""
    with sync_playwright() as p:
        nav = p.chromium.launch(executable_path=render._chromium(), args=["--allow-file-access-from-files"])
        pg = nav.new_page()
        # 1) objeto: a curva do esquecimento despencando
        tela(pg, 1280, 720, TEXTO + """
          const svg=svgN();estrelas(svg,40);brilho(palco,380,380,420,'rgba(255,194,92,.25)');
          const s2=svgN();S('path',{d:'M110 140 L110 600 L640 600',fill:'none',stroke:P.linha,'stroke-width':8,'stroke-linecap':'round'},s2);
          S('path',{d:'M118 160 C150 430 210 500 320 525 S520 555 630 560',fill:'none',stroke:'#ffc25c','stroke-width':16,'stroke-linecap':'round'},s2);
          S('circle',{cx:118,cy:160,r:18,fill:'#fff4dc'},s2);S('circle',{cx:630,cy:560,r:18,fill:'#ff6b5c'},s2);
          H('div',`position:absolute;left:150px;top:110px;font-family:Mont;font-weight:700;font-size:56px;color:#fff4dc`,'100%',palco);
          H('div',`position:absolute;left:520px;top:470px;font-family:Mont;font-weight:700;font-size:56px;color:#ff6b5c`,'?',palco);
          grande('GONE BY<br>TOMORROW',650,180,92,P.ouro);grande('your brain does this',656,410,44,P.ouro2);
        """, pasta / "thumb_1_objeto.png")
        # 2) rosto: personagem genérico confuso, livro aberto
        tela(pg, 1280, 720, TEXTO + """
          const svg=svgN();estrelas(svg,50);brilho(palco,350,330,330,'rgba(124,196,255,.28)');
          const s2=svgN();const per=personagem(s2,{roupa:'#4f6b8a',faixa:'#26364a',barba:false,oculos:true});per.pose(1,{surpresa:.9,bracoUp:.5,olhar:.4});tr(per.g,330,900,1.8);
          H('div','position:absolute;left:540px;top:430px;font-size:140px;transform:rotate(-10deg)','📖',palco);
          H('div',`position:absolute;left:470px;top:110px;font-family:Mont;font-weight:700;font-size:120px;color:#fff4dc`,'?',palco);
          grande('STOP<br>REREADING',660,170,86,'#fff4dc');grande('it lies to you',666,380,58,'#ffc25c');
        """, pasta / "thumb_2_rosto.png")
        # 3) antes/depois: reler x lembrar de livro fechado
        tela(pg, 1280, 720, TEXTO + """
          const dir=H('div',`position:absolute;left:640px;top:0;width:640px;height:720px;background:radial-gradient(ellipse at 50% 45%,#123a4f,#04121a)`,null,palco);
          H('div',`position:absolute;left:632px;top:0;width:16px;height:720px;background:#ffc25c;box-shadow:0 0 30px #ffc25c`,null,palco);
          H('div','position:absolute;left:180px;top:200px;font-size:250px;filter:grayscale(.7) brightness(.6)','📖',palco);
          H('div','position:absolute;left:150px;top:150px;font-size:330px;color:#ff5c5c;font-family:Mont;font-weight:700;line-height:1','✕',palco);
          H('div','position:absolute;left:790px;top:200px;font-size:250px','📕',palco);
          H('div','position:absolute;left:1010px;top:330px;font-size:150px;transform:rotate(20deg)','✏️',palco);
          grande('REREAD',60,50,100,'#9aa3b5');grande('RECALL',700,50,100,'#7cf0c0');
          H('div','position:absolute;left:0;right:0;top:560px;height:140px;background:rgba(5,9,18,.8)',null,palco);grande('do this instead',0,578,100,'#fff4dc','c');
        """, pasta / "thumb_3_antes_depois.png")
        nav.close()

CENA = """
// 2026-12-29 (dono: "melhore as thumbs, agora que as animações estão melhores"): a thumb usa uma CENA DE VERDADE do motion
// (MODELOS[modelo] montado e parado no instante t), ampliada/enquadrada, com gradação de cor e vinheta por cima.
function cena(modelo,params,ev,t,dur,zoom,ox,oy,paleta){if(paleta){P=pal(paleta);for(const c in P)document.documentElement.style.setProperty('--'+c,P[c])}
  const box=H('div',`position:absolute;left:0;top:0;width:1920px;height:1080px;transform-origin:0 0;transform:translate(${ox||0}px,${oy||0}px) scale(${(W/1920)*(zoom||1)})`,null,palco);box.className='cena';box.style.opacity=1;box.style.inset='auto';
  const up=MODELOS[modelo](box,Object.assign({id:Math.floor(Math.random()*1e6)},params),ev||{},dur||8);up(t);up(t+1/30);return box}
function vinheta(forca){H('div',`position:absolute;inset:0;background:radial-gradient(ellipse at 50% 45%,rgba(0,0,0,0) 45%,rgba(0,0,0,${forca||.7}) 100%)`,null,palco)}
function texto(txt,x,y,tam,cor,alin,larg){return H('div',`position:absolute;left:${x}px;top:${y}px;width:${larg||620}px;${alin==='c'?'left:0;width:'+W+'px;text-align:center;':''}
  font-family:Mont;font-weight:800;font-size:${tam}px;line-height:.92;color:${cor};text-transform:uppercase;letter-spacing:-.02em;
  -webkit-text-stroke:${Math.round(tam/22)}px #050912;paint-order:stroke fill;text-shadow:0 0 40px rgba(0,0,0,.6),0 10px 28px rgba(0,0,0,.85)`,txt,palco)}
"""

def thumbs_holofote(pasta):
    """Thumbs do vídeo 4 (efeito holofote, 2026-12-29): título "Why You Think Everyone Is Watching You (They're Not)";
    as palavras da thumb não repetem o título. Feitas com cenas reais do motion (modelo plateia e cena_personagem)."""
    with sync_playwright() as p:
        nav = p.chromium.launch(executable_path=render._chromium(), args=["--allow-file-access-from-files"])
        pg = nav.new_page()
        # 1) a sala: só 1 de 6 olha; enquadrado no personagem e na mesa
        tela(pg, 1280, 720, CENA + """
          cena('plateia',{notam:.25,n:4,x1:1500,expr:'preocupado'},{olhar:.2},3,8,1.25,-200,-110,'sombra_azul');vinheta(.7);
          texto('ONLY 1 IN 4',0,26,128,'#ffd166','c');texto('noticed',0,150,64,'#fff4dc','c');
        """, pasta / "thumb_1_sala.png")
        # 2) personagem sozinho no holofote, preocupado
        tela(pg, 1280, 720, CENA + """
          cena('cena_personagem',{acao:'esquecer',cenario:'nenhum',holofote:true,roupa:'#f2efe8',faixa:'#c9c2b4',barba:false,expr:'preocupado',primeiro_plano:false},{holofote:.1},4,8,1.1,-330,-40,'sombra_roxa');
          vinheta(.8);texto("IT'S ALL<br>IN YOUR<br>HEAD",690,90,128,'#fff4dc',null,580);
        """, pasta / "thumb_2_holofote.png")
        # 3) o que você imagina x a realidade (duas salas lado a lado)
        tela(pg, 1280, 720, CENA + """
          const a=H('div','position:absolute;left:0;top:0;width:640px;height:720px;overflow:hidden',null,palco);
          const b=H('div','position:absolute;left:640px;top:0;width:640px;height:720px;overflow:hidden',null,palco);
          let x=cena('plateia',{todos:true,n:3,x1:1260,expr:'preocupado'},{olhar:.2},3,8,1.6,-830,-330,'sombra_vermelha');a.appendChild(x);
          x=cena('plateia',{notam:0,n:3,x1:1260,expr:'sorriso'},{},3,8,1.6,-830,-330,'sombra_aurora');b.appendChild(x);
          H('div','position:absolute;left:634px;top:0;width:12px;height:720px;background:#ffd166;box-shadow:0 0 30px #ffd166',null,palco);
          [90,235,385].forEach(x=>{H('div',`position:absolute;left:${x}px;top:150px;font-size:64px;transform:rotate(-8deg)`,'👀',palco);
            H('div',`position:absolute;left:${x+640}px;top:170px;font-size:54px;opacity:.9`,'📱',palco)});
          texto('YOU THINK',40,40,92,'#ff8a7a',null,600);texto('REALITY',690,40,92,'#7cf0c0',null,600);
          H('div','position:absolute;left:0;right:0;top:575px;height:145px;background:rgba(5,9,18,.82)',null,palco);texto('nobody looked',0,595,104,'#fff4dc','c');
        """, pasta / "thumb_3_imagina_realidade.png")
        nav.close()

if __name__ == "__main__":
    pasta = Path(sys.argv[2]); pasta.mkdir(parents=True, exist_ok=True)
    {"identidade": identidade, "thumbs": thumbs, "thumbs-procrastinacao": thumbs_procrastinacao, "thumbs-esquecimento": thumbs_esquecimento, "thumbs-holofote": thumbs_holofote}[sys.argv[1]](pasta)
