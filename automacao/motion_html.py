"""Cenas de motion graphics (o vídeo do dono é só REFERÊNCIA de que dá para fazer: não copiar o visual dele) em HTML/CSS renderizadas quadro a quadro (motion/render.js, Playwright + ffmpeg).

Estilo de referência do dono (2026-12-22, vídeo "O universo é mental"): fundo escuro azul/roxo com vinheta, dourado,
títulos em versalete, traço fino que se desenha, revelações em sequência (arcos I-II-III, cartões, réguas),
obras reais em moldura dourada, frases-chave tipográficas. Cada função devolve o HTML de UMA cena; `renderizar` grava o mp4.

Uso rápido:
  from automacao import motion
  motion.renderizar(motion.arcos(["A CRIAÇÃO MENTAL", "O PARADOXO", "A ALQUIMIA"], dur=7), 7, "cena.mp4")
"""
import html as _h
import subprocess
import tempfile
from pathlib import Path

RAIZ = Path(__file__).resolve().parents[1]
FONTES = RAIZ / "fontes"

# Cor pela MENSAGEM do vídeo (dono, 2026-12-22): mesmas paletas e psicologia das cores de animacao.PALETAS.
# fundo, fundo2 (vinheta), destaque, texto, texto suave, acento 2 (listas/alertas), fonte dos títulos
TEMAS = {
    "investigacao": ("#1c0a0d", "#060203", "#d8453b", "#f3e6e3", "#a88a8a", "#e8b75a", "Playfair"),   # crime, segredo
    "reflexao": ("#24190f", "#0b0805", "#e8b75a", "#f6ead2", "#b9a688", "#c9714a", "Marcellus"),      # livros, filosofia
    "aprendizado": ("#0c1830", "#03070f", "#5cc8f0", "#eef4fb", "#8ea6c4", "#f2c14e", "Liberation"),  # ciência, explicação
    "natureza": ("#0f2219", "#040a07", "#8fd6a0", "#eef6ef", "#94b3a0", "#e8c76a", "Marcellus"),      # calma, saúde
    "misterio": ("#15132b", "#08070f", "#b9a8ff", "#f1edfb", "#9c95b8", "#e8b75a", "Cinzel"),         # oculto, cosmos
    "melancolia": ("#161b22", "#07090c", "#a9bcd3", "#e9edf2", "#8793a3", "#d9b38c", "Marcellus"),    # perda, fim de era
    "epico": ("#17110a", "#060403", "#e8b75a", "#f6ecdc", "#a8977d", "#c8452f", "Cinzel"),            # impérios, guerra
}
TEMAS_CANAIS = {"imperios": "epico", "le-disciple": "reflexao"}


def tema_do_roteiro(roteiro):
    """Tema escolhido no roteiro (`paleta_motion`, senão `paleta_animacao`), senão o do canal."""
    t = roteiro.get("paleta_motion") or roteiro.get("paleta_animacao") or TEMAS_CANAIS.get(roteiro.get("canal", ""), "aprendizado")
    return t if t in TEMAS else "aprendizado"


def _base(corpo, tema="reflexao", extra_css=""):
    f, f2, d, t, s, a2, ft = TEMAS[tema]
    ft = {"Liberation": "'Liberation Sans'", "Playfair": "Playfair"}.get(ft, ft)
    return f"""<!doctype html><html><head><meta charset="utf-8"><style>
@font-face{{font-family:Cinzel;src:url('file://{FONTES}/Cinzel-Black.ttf')}}
@font-face{{font-family:Marcellus;src:url('file://{FONTES}/Marcellus-Regular.ttf')}}
@font-face{{font-family:Playfair;src:url('file://{FONTES}/PlayfairDisplay-Black.ttf')}}
html,body{{margin:0;width:1920px;height:1080px;overflow:hidden;background:radial-gradient(ellipse at 50% 45%,{f} 0%,{f2} 85%);
color:{t};font-family:Marcellus,serif}}
:root{{--d:{d};--t:{t};--s:{s};--a2:{a2}}}
.grao{{position:absolute;inset:0;opacity:.07;background-image:radial-gradient(#fff 0.6px,transparent 0.7px);background-size:3px 3px;}}
.sc{{font-family:{ft},serif;letter-spacing:.12em;text-transform:uppercase}}
@keyframes surge{{from{{opacity:0;transform:translateY(18px)}}to{{opacity:1;transform:none}}}}
@keyframes some{{from{{opacity:1}}to{{opacity:0}}}}
@keyframes zoom{{from{{transform:scale(1)}}to{{transform:scale(1.06)}}}}
@keyframes traco{{from{{stroke-dashoffset:var(--L)}}to{{stroke-dashoffset:0}}}}
@keyframes enche{{from{{opacity:0}}to{{opacity:1}}}}
@keyframes brilha{{0%,100%{{opacity:.55}}50%{{opacity:1}}}}
@keyframes estrela{{0%,100%{{opacity:.2}}50%{{opacity:.9}}}}
{extra_css}
</style></head><body><div class="grao"></div>{corpo}</body></html>"""


def _estrelas(n=70, semente=3):
    import random
    r = random.Random(semente)
    pts = "".join(
        f'<circle cx="{r.uniform(0, 1920):.0f}" cy="{r.uniform(0, 1080):.0f}" r="{r.uniform(.6, 1.8):.1f}" fill="#fff" '
        f'style="animation:estrela {r.uniform(2.5, 6):.1f}s ease-in-out {-r.uniform(0, 6):.1f}s infinite"/>' for _ in range(n))
    return f'<svg width="1920" height="1080" style="position:absolute;inset:0">{pts}</svg>'


def frase(linhas, destaque=None, dur=6, tema="reflexao", pequeno=None):
    """Frase-chave tipográfica centralizada; palavras em `destaque` saem douradas; `pequeno` = rótulo em cima."""
    destaque = {w.lower() for w in (destaque or [])}
    html_linhas = []
    for k, l in enumerate(linhas):
        ws = " ".join(f'<span style="color:var(--d)">{_h.escape(w)}</span>' if w.lower().strip(".,:;!?") in destaque
                      else _h.escape(w) for w in l.split())
        tam = min(78, int(1650 / (max(len(l), 1) * 0.72)))  # linha longa encolhe para caber em 1920 px
        html_linhas.append(f'<div class="sc" style="font-size:{tam}px;margin:14px 0;padding:0 80px;opacity:0;'
                           f'animation:surge .9s ease-out {0.4 + 0.7 * k:.1f}s forwards">{ws}</div>')
    topo = (f'<div class="sc" style="font-size:26px;color:var(--s);margin-bottom:30px;opacity:0;animation:surge .8s ease-out .1s forwards">'
            f'— {_h.escape(pequeno)} —</div>' if pequeno else "")
    corpo = (_estrelas() + f'<div style="position:absolute;inset:0;display:flex;flex-direction:column;align-items:center;'
             f'justify-content:center;text-align:center;animation:zoom {dur}s linear forwards">{topo}{"".join(html_linhas)}</div>')
    return _base(corpo, tema)


def arcos(rotulos, dur=7, tema="reflexao", titulo=None):
    """Arcos (portas) numerados que se desenham e depois se enchem de luz um a um: 'o caminho tem três partes'."""
    n = len(rotulos)
    larg, alt, gap = 230, 330, 110
    x0 = (1920 - (n * larg + (n - 1) * gap)) / 2
    itens, L = [], 2 * alt + larg * 1.6
    t_desenho = 1.2
    for k, r in enumerate(rotulos):
        x = x0 + k * (larg + gap)
        path = f"M{x},{700} L{x},{700 - alt + larg / 2} A{larg / 2},{larg / 2} 0 0 1 {x + larg},{700 - alt + larg / 2} L{x + larg},700 Z"
        t_luz = t_desenho + 0.6 + k * (dur - t_desenho - 1.6) / max(n, 1)
        itens.append(
            f'<path d="{path}" fill="url(#luz)" style="opacity:0;animation:enche 1s ease-out {t_luz:.2f}s forwards"/>'
            f'<path d="{path}" fill="none" stroke="var(--d)" stroke-width="3" style="--L:{L:.0f};stroke-dasharray:{L:.0f};'
            f'stroke-dashoffset:{L:.0f};animation:traco {t_desenho}s ease-in-out {0.2 * k:.1f}s forwards"/>'
            f'<text x="{x + larg / 2}" y="{700 - alt - 30}" text-anchor="middle" fill="var(--d)" class="sc" font-size="30">'
            f'{["I", "II", "III", "IV", "V", "VI"][k]}</text>'
            f'<text x="{x + larg / 2}" y="760" text-anchor="middle" fill="var(--t)" class="sc" font-size="26" '
            f'letter-spacing="3" style="opacity:.35;animation:enche .6s ease-out {t_luz:.2f}s forwards">{_h.escape(r)}</text>')
    tit = (f'<text x="960" y="200" text-anchor="middle" fill="var(--s)" class="sc" font-size="34" letter-spacing="6" '
           f'style="opacity:0;animation:enche 1s ease-out .2s forwards">{_h.escape(titulo)}</text>' if titulo else "")
    svg = (f'<svg width="1920" height="1080" style="position:absolute;inset:0"><defs><linearGradient id="luz" x1="0" y1="1" x2="0" y2="0">'
           f'<stop offset="0" stop-color="var(--d)" stop-opacity=".95"/><stop offset="1" stop-color="var(--d)" stop-opacity=".2"/>'
           f'</linearGradient></defs>{tit}{"".join(itens)}</svg>')
    return _base(_estrelas(40) + svg, tema)


def quadro(imagem, legenda="", sub="", dur=7, tema="reflexao"):
    """Obra real numa moldura dourada fina, com aproximação lenta e legenda em versalete."""
    img = Path(imagem).resolve()
    corpo = f"""<div style="position:absolute;inset:0;display:flex;flex-direction:column;align-items:center;justify-content:center;
animation:zoom {dur}s linear forwards">
<div style="padding:14px;border:2px solid var(--d);box-shadow:0 0 60px rgba(0,0,0,.4),inset 0 0 0 6px rgba(0,0,0,.6);
opacity:0;animation:surge 1.2s ease-out .2s forwards"><img src="file://{img}" style="display:block;max-height:640px;max-width:1100px"></div>
<div class="sc" style="margin-top:34px;font-size:34px;color:var(--d);opacity:0;animation:surge 1s ease-out .9s forwards">{_h.escape(legenda)}</div>
<div style="margin-top:8px;font-size:24px;color:var(--s);letter-spacing:.2em;opacity:0;animation:surge 1s ease-out 1.2s forwards">{_h.escape(sub)}</div>
</div>"""
    return _base(corpo, tema)


def reguas(pares, dur=7, tema="reflexao", nota=""):
    """Réguas de polaridade (FRIO—CALOR, MEDO—CORAGEM): o marcador desliza do início ao fim de cada uma."""
    linhas = []
    for k, (esq, dir_, ini, fim) in enumerate(pares):
        y = 420 + k * 190
        t0 = 0.6 + k * 0.5
        css = f"@keyframes m{k}{{from{{left:{ini * 100:.0f}%}}to{{left:{fim * 100:.0f}%}}}}"
        linhas.append((css, f"""<div style="position:absolute;left:330px;top:{y}px;width:1260px;height:60px;opacity:0;animation:surge .8s ease-out {t0:.1f}s forwards">
<div class="sc" style="position:absolute;left:-40px;transform:translateX(-100%);top:8px;font-size:30px;color:var(--s)">{_h.escape(esq)}</div>
<div class="sc" style="position:absolute;right:-40px;transform:translateX(100%);top:8px;font-size:30px;color:var(--d)">{_h.escape(dir_)}</div>
<div style="position:absolute;left:0;right:0;top:26px;height:10px;border-radius:5px;background:linear-gradient(90deg,var(--s),var(--d))"></div>
<div style="position:absolute;top:-4px;left:{ini * 100:.0f}%;width:0;height:0;border-left:13px solid transparent;border-right:13px solid transparent;
border-top:20px solid var(--t);transform:translateX(-13px);animation:m{k} {max(dur - t0 - 1.5, 1):.1f}s ease-in-out {t0 + .8:.1f}s both"></div></div>"""))
    nota_html = (f'<div class="sc" style="position:absolute;width:100%;top:{420 + len(pares) * 190}px;text-align:center;font-size:24px;'
                 f'color:var(--s);opacity:0;animation:surge 1s ease-out 1.5s forwards">{_h.escape(nota)}</div>' if nota else "")
    return _base("".join(h for _, h in linhas) + nota_html, tema, "".join(c for c, _ in linhas))


def cartoes(titulo, itens, dur=8, tema="reflexao"):
    """Cartões numerados que entram um a um ('OS 3 SINAIS'), em vermelho/dourado."""
    n = len(itens)
    w, gap = 300, 60
    x0 = (1920 - (n * w + (n - 1) * gap)) / 2
    cs = "".join(f"""<div style="position:absolute;left:{x0 + k * (w + gap):.0f}px;top:400px;width:{w}px;height:330px;border:2px solid var(--a2);
border-radius:10px;box-shadow:0 0 40px rgba(0,0,0,.35);display:flex;flex-direction:column;align-items:center;justify-content:center;
text-align:center;opacity:0;animation:surge .8s ease-out {0.8 + k * (dur - 2.5) / max(n, 1):.1f}s forwards">
<div class="sc" style="font-size:52px;color:var(--a2)">{["I", "II", "III", "IV", "V"][k]}</div>
<div class="sc" style="font-size:28px;margin-top:22px;line-height:1.35;padding:0 22px">{_h.escape(t)}</div></div>""" for k, t in enumerate(itens))
    tit = f'<div class="sc" style="position:absolute;width:100%;top:250px;text-align:center;font-size:40px;color:var(--a2);opacity:0;animation:surge 1s ease-out .2s forwards">{_h.escape(titulo)}</div>'
    return _base(tit + cs, tema)


def capitulo(numero, nome, parte="", dur=5, tema="reflexao"):
    """Cartão de capítulo: numeral romano grande dourado + nome em versalete."""
    corpo = f"""{_estrelas(50)}<div style="position:absolute;inset:0;display:flex;flex-direction:column;align-items:center;justify-content:center;animation:zoom {dur}s linear forwards">
<div class="sc" style="font-size:24px;color:var(--s);opacity:0;animation:surge .8s ease-out .2s forwards">{_h.escape(parte)}</div>
<div class="sc" style="font-size:230px;line-height:1;color:var(--d);opacity:0;animation:surge 1.2s ease-out .4s forwards;filter:drop-shadow(0 0 30px rgba(0,0,0,.5))">{_h.escape(numero)}</div>
<div class="sc" style="font-size:52px;margin-top:10px;opacity:0;animation:surge 1s ease-out 1s forwards">{_h.escape(nome)}</div></div>"""
    return _base(corpo, tema)


def cabeca(texto_baixo="", dur=6, tema="reflexao"):
    """Perfil de cabeça em traço fino que se desenha, com um universo de estrelas girando dentro."""
    perfil = ("M820,860 C820,780 800,740 760,700 C700,640 690,540 720,460 C760,350 870,290 990,300 C1110,310 1190,390 1200,500 "
              "C1205,540 1230,570 1250,610 C1262,632 1240,640 1225,642 C1230,670 1225,690 1215,700 C1222,715 1215,735 1195,740 "
              "C1190,780 1160,800 1110,795 C1090,800 1085,830 1085,860")
    L = 2600
    import random
    r = random.Random(5)
    pts = "".join(f'<circle cx="{960 + r.gauss(0, 90):.0f}" cy="{520 + r.gauss(0, 70):.0f}" r="{r.uniform(.8, 2.4):.1f}" fill="var(--t)" '
                  f'style="animation:estrela {r.uniform(2, 5):.1f}s ease-in-out {-r.uniform(0, 5):.1f}s infinite"/>' for _ in range(160))
    extra = "@keyframes gira{from{transform:rotate(0deg)}to{transform:rotate(40deg)}}"
    svg = (f'<svg width="1920" height="1080" style="position:absolute;inset:0"><defs><clipPath id="c"><path d="{perfil}"/></clipPath>'
           f'<radialGradient id="g"><stop offset="0" stop-color="var(--d)" stop-opacity=".35"/><stop offset="1" stop-color="var(--d)" stop-opacity="0"/></radialGradient></defs>'
           f'<g clip-path="url(#c)" style="opacity:0;animation:enche 2s ease-out 1s forwards"><ellipse cx="960" cy="520" rx="260" ry="200" fill="url(#g)"/>'
           f'<g style="transform-origin:960px 520px;animation:gira {dur}s linear forwards">{pts}</g></g>'
           f'<path d="{perfil}" fill="none" stroke="var(--d)" stroke-width="2.5" style="--L:{L};stroke-dasharray:{L};stroke-dashoffset:{L};'
           f'animation:traco 1.8s ease-in-out .1s forwards"/></svg>')
    baixo = (f'<div class="sc" style="position:absolute;width:100%;top:920px;text-align:center;font-size:36px;color:var(--d);'
             f'opacity:0;animation:surge 1s ease-out 1.6s forwards">{_h.escape(texto_baixo)}</div>' if texto_baixo else "")
    return _base(svg + baixo, tema, extra)


def renderizar(html, dur, saida, fps=30):
    """Grava a cena em mp4 (1920x1080). ~0,1 s por quadro no processador."""
    with tempfile.NamedTemporaryFile("w", suffix=".html", delete=False, encoding="utf-8") as f:
        f.write(html)
    subprocess.run(["node", str(RAIZ / "motion" / "render.js"), f.name, str(dur), str(Path(saida).resolve()), str(fps)], check=True,
                   cwd="/tmp")
    Path(f.name).unlink(missing_ok=True)
    return saida


def com_legenda(html, texto, dur_fala, destaques=(), inicio=0.0, palavras_por_bloco=5, tempos=None):
    """Põe a legenda da referência (branca, embaixo, palavras-chave douradas) em blocos de ~5 palavras.
    `tempos` (lista de (ini, fim) por palavra, do alinhar) dá o tempo exato; sem ele divide por igual."""
    ws = texto.split()
    dest = {d.lower() for d in destaques}
    blocos = [ws[i:i + palavras_por_bloco] for i in range(0, len(ws), palavras_por_bloco)]
    partes, k = [], 0
    for b in blocos:
        if tempos:
            t0, t1 = tempos[k][0], tempos[min(k + len(b), len(tempos)) - 1][1]
        else:
            t0 = inicio + dur_fala * k / len(ws)
            t1 = inicio + dur_fala * (k + len(b)) / len(ws)
        k += len(b)
        txt = " ".join(f'<span style="color:#f2c14e">{_h.escape(w)}</span>' if w.lower().strip(".,:;!?«»") in dest
                       else _h.escape(w) for w in b)
        partes.append(f'<div style="position:absolute;width:100%;bottom:70px;text-align:center;font-family:\'Liberation Sans\',Arial,sans-serif;'
                      f'font-weight:700;font-size:40px;color:#fff;text-shadow:0 2px 6px #000,0 0 2px #000;opacity:0;'
                      f'animation:enche .12s linear {t0:.2f}s forwards,some .12s linear {t1:.2f}s forwards">{txt}</div>')
    return html.replace("</body>", "".join(partes) + "</body>")
