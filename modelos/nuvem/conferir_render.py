"""Confere o vídeo de motion pronto contra um navegador novo (2026-12-31): acha cena que saiu sem desenho (WebGL perdido) e
letra/etiqueta cortada na borda. Uso: python modelos/nuvem/conferir_render.py projetos/<pasta> [--so-texto] [k/n = parte k de n]
Saída: nº da cena, tempo e problema; no fim, a lista pronta para `motion.render --partes 4 --refazer <lista>`."""
import io
import subprocess
import sys
from pathlib import Path

import numpy as np
from PIL import Image

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
from automacao.motion import render as r  # noqa: E402

TEXTO = """()=>{const R=[];document.querySelectorAll('.cena').forEach(c=>{if(c.style.display==='none')return;
 const w=document.createTreeWalker(c,NodeFilter.SHOW_TEXT);const vis=new Map();
 while(w.nextNode()){const n=w.currentNode;if(!n.data.trim())continue;const g=document.createRange();g.selectNodeContents(n);const b=g.getBoundingClientRect();
  let e=n.parentElement,o=1;while(e&&e!==c){const s=getComputedStyle(e);o*=+s.opacity;if(s.display==='none'||s.visibility==='hidden')o=0;e=e.parentElement}
  if(o>.6&&b.width>4&&(b.right>1916||b.left<4||b.top<0||b.bottom>1080)&&b.right>0&&b.left<1920)R.push([n.data.trim().slice(0,30),Math.round(b.left),Math.round(b.top),Math.round(b.right),Math.round(b.bottom)])}});return R}"""


def main():
    pasta = Path(sys.argv[1])
    so_texto = "--so-texto" in sys.argv
    k, n = next((map(int, a.split("/")) for a in sys.argv[2:] if "/" in a), (1, 1))
    from playwright.sync_api import sync_playwright
    dados, _, _ = r.montar_dados(pasta)
    r.golpes(dados["cenas"])
    ruins, meu = [], [i for i in range(len(dados["cenas"])) if i % n == k - 1]
    with sync_playwright() as p:
        nav = None
        for j, i in enumerate(meu):
            if j % 6 == 0:
                if nav:
                    nav.close()
                nav, pg = r._abrir(p, dados)
            c = dados["cenas"][i]
            for f in ((.95,) if so_texto else (.55, .95)):
                q = round((c["t0"] + (c["t1"] - c["t0"]) * f) * 30)
                pg.evaluate(f"quadro({q / 30})")
                if r._gl_perdido(pg):  # o próprio conferidor perdeu o WebGL: navegador novo
                    nav.close()
                    nav, pg = r._abrir(p, dados)
                    pg.evaluate(f"quadro({q / 30})")
                t = pg.evaluate(TEXTO) if c["modelo"] != "hq_ano" else []
                if t:
                    print(f"{i:3d} {q / 30:6.1f}s texto na borda: {t}", flush=True)
                if so_texto:
                    continue
                a = Image.open(io.BytesIO(pg.screenshot(type="jpeg", quality=90))).convert("L").resize((320, 180))
                b = subprocess.run([r.config.ffmpeg(), "-v", "error", "-ss", f"{q / 30 + .004:.3f}", "-i", str(pasta / "motion.mp4"), "-frames:v", "1",
                                    "-vf", "scale=320:180", "-f", "rawvideo", "-pix_fmt", "gray", "-"], capture_output=True).stdout
                d = float(np.abs(np.asarray(a, "f4") - np.frombuffer(b, "u1").reshape(180, 320)).mean())
                if d > 12:
                    print(f"{i:3d} {q / 30:6.1f}s DIFERENTE do esperado ({d:.0f})", flush=True)
                    ruins.append(i)
    print("refazer:", ",".join(map(str, sorted(set(ruins)))) or "nada")


if __name__ == "__main__":
    main()
