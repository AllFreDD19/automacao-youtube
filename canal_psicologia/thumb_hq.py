"""Thumb em estilo HQ: desenho da arte_ia + texto gigante em Bangers.
python canal_psicologia/thumb_hq.py <desenho.png> <saida.png> "LINHA 1|LINHA 2" [x y largura tamanho rot]"""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from automacao.motion import render  # noqa: E402

FONTE = (Path(__file__).resolve().parents[1] / "fontes" / "Bangers-Regular.ttf").as_uri()
CORES = ["#ffe11a", "#ffffff", "#ff4a30"]


def fazer(desenho, saida, texto, x=660, y=150, larg=600, tam=190, rot=-5, corte=0):
    """corte > 0: usa só os primeiros `corte` px do desenho, num quadro com borda diagonal, e o resto vira fundo de raios."""
    from playwright.sync_api import sync_playwright
    linhas = "".join(f'<div style="color:{CORES[i % 3]}">{t}</div>' for i, t in enumerate(texto.split("|")))
    fundo, recorte = "", ""
    if corte:
        c = corte
        fundo = (f'<div style="position:absolute;inset:0;background:radial-gradient(circle,rgba(0,0,0,.5) 0 3px,transparent 4px) 0 0/14px 14px,'
                 f'repeating-conic-gradient(from 3deg at {c + (1280 - c) / 2}px 50%,#d8261c 0 7deg,#8e0f12 7deg 14deg)"></div>'
                 f'<div style="position:absolute;inset:0;background:radial-gradient(circle at {c + (1280 - c) / 2}px 50%,transparent 30%,rgba(0,0,0,.65))"></div>'
                 f'<div style="position:absolute;inset:0;background:#fff;clip-path:polygon(0 0,{c + 12}px 0,{c - 78}px 100%,0 100%)"></div>')
        recorte = f"position:absolute;left:0;top:0;clip-path:polygon(0 0,{c}px 0,{c - 90}px 100%,0 100%)"
    html = f"""<style>@font-face{{font-family:B;src:url({FONTE})}}body{{margin:0;width:1280px;height:720px;overflow:hidden;position:relative}}
    img{{width:1280px;height:720px;object-fit:cover;filter:contrast(1.08) saturate(1.2)}}
    #t{{position:absolute;left:{x}px;top:{y}px;width:{larg}px;text-align:center;font:{tam}px/.98 B;transform:rotate({rot}deg);
    -webkit-text-stroke:{tam * .13}px #0a0a0a;paint-order:stroke fill;filter:drop-shadow(9px 10px 0 #0a0a0a);white-space:nowrap}}</style>
    {fundo}<img src="{Path(desenho).resolve().as_uri()}" style="{recorte}"><div id=t>{linhas}</div>"""
    arq = Path(saida).with_suffix(".tmp.html")
    arq.write_text(html, encoding="utf-8")
    with sync_playwright() as p:
        n = p.chromium.launch(executable_path=render._chromium())
        pg = n.new_page(viewport={"width": 1280, "height": 720})
        pg.goto(arq.resolve().as_uri())
        pg.evaluate("document.fonts.ready")
        larg_real = pg.evaluate("Math.max(...[...document.querySelectorAll('#t div')].map(d=>{const r=document.createRange();r.selectNodeContents(d);return r.getBoundingClientRect().width}))")
        pg.screenshot(path=str(saida))
        n.close()
    arq.unlink()
    print(saida, f"texto {larg_real:.0f} de {larg} px")


if __name__ == "__main__":
    fazer(*sys.argv[1:4], *map(float, sys.argv[4:]))
