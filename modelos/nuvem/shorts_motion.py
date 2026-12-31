"""Shorts verticais (1080x1920) tirados de um vídeo de motion (motion.mp4), sem re-renderizar as cenas.

O quadro 16:9 entra ampliado no meio (perde só ~150 px de cada lado do original, onde quase nunca há nada), com o
fundo desfocado do próprio vídeo, o gancho em cima e a chamada para o canal embaixo.

Uso: python3 modelos/nuvem/shorts_motion.py <pasta> '[{"de": 158.4, "ate": 202.8, "gancho": "...", "rodape": "..."}]'
Saída: <pasta>/short_1.mp4, short_2.mp4 ...
"""
import json
import subprocess
import sys
import textwrap
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
from automacao import config  # noqa: E402

FONTE = str(Path(__file__).resolve().parents[2] / 'fontes' / 'Montserrat-Bold.ttf')


def _txt(pasta, nome, texto, largura):
    arq = pasta / nome
    arq.write_text("\n".join(textwrap.wrap(texto, largura)), encoding="utf-8")
    return str(arq).replace("\\", "/").replace(":", "\\:")


def limpo(pasta, de, ate, janelas=4):
    """Vídeo do trecho SEM a legenda pequena (usa os dados do render e refaz só essas cenas): (arquivo, tempo inicial dele)."""
    from automacao.motion import render
    pasta = Path(pasta)
    dados, sb, _ = render.montar_dados(pasta)
    render.golpes(dados["cenas"])
    dados["legendas"] = []
    ids = {i for i, c in enumerate(dados["cenas"]) if c["t1"] > de and c["t0"] < ate}
    tmp = pasta / "_short"
    tmp.mkdir(exist_ok=True)
    render.render_partes(tmp, dados, sb, janelas, "", ids)
    arqs = [tmp / "partes" / f"c{i:03d}_{render._digital(dados, i)}.mp4" for i in sorted(ids)]
    lista = tmp / "lista.txt"
    lista.write_text("".join(f"file '{a.resolve()}'\n" for a in arqs))
    saida = tmp / f"trecho_{de:.0f}.mp4"
    subprocess.run([config.ffmpeg(), "-y", "-v", "error", "-f", "concat", "-safe", "0", "-i", str(lista), "-c", "copy", str(saida)], check=True)
    return saida, round(dados["cenas"][min(ids)]["t0"] * 30) / 30


def _ass(pasta, de, ate, arq):
    """Legenda grande de celular: 1 a 3 palavras por vez, a palavra falada em amarelo."""
    exato = Path(pasta) / "narracao_usuario_palavras.json"
    bruto = json.loads((exato if exato.exists() else Path(pasta) / "palavras.json").read_text())
    w = []
    for x in bruto if isinstance(bruto, list) else bruto["palavras"]:
        if w and x["w"][:1] in "-%":  # o Whisper separa "to -do" e "80 %"
            w[-1] = {**w[-1], "w": w[-1]["w"] + x["w"], "e": x["e"]}
        else:
            w.append(x)
    w = [x for x in w if x["s"] >= de - .05 and x["e"] <= ate + .1]
    h = lambda t: f"0:{int(t // 60):02d}:{t % 60:05.2f}"
    grupos, g = [], []
    for i, x in enumerate(w):
        g.append(x)
        prox = w[i + 1]["s"] if i + 1 < len(w) else 1e9
        if len(g) == 3 or prox - x["e"] > .25 or sum(len(y["w"]) for y in g) > 15:
            grupos.append(g)
            g = []
    if g:
        grupos.append(g)
    L = []
    for k, g in enumerate(grupos):
        fim = min(g[-1]["e"] + .5, grupos[k + 1][0]["s"] if k + 1 < len(grupos) else 1e9)
        for j, x in enumerate(g):
            t0, t1 = max(0, x["s"] - de), (g[j + 1]["s"] if j + 1 < len(g) else fim) - de
            txt = " ".join(("{\\c&H1AE1FF&}%s{\\c&HFFFFFF&}" if m == j else "%s") % y["w"].upper() for m, y in enumerate(g))
            L.append(f"Dialogue: 0,{h(t0)},{h(t1)},P,,0,0,0,,{txt}")
    Path(arq).write_text("""[Script Info]
PlayResX: 1080
PlayResY: 1920
[V4+ Styles]
Format: Name, Fontname, Fontsize, PrimaryColour, OutlineColour, BackColour, Bold, Outline, Shadow, Alignment, MarginL, MarginR, MarginV
Style: P,Bangers,118,&H00FFFFFF,&H00100A05,&H00000000,0,9,4,8,40,40,1335
[Events]
Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text
""" + "\n".join(L), encoding="utf-8")


def fazer(pasta, lista, video="motion.mp4"):
    pasta = Path(pasta)
    fonte = FONTE if Path(FONTE).exists() else config.FONTE_NEGRITO if hasattr(config, "FONTE_NEGRITO") else FONTE
    for i, s in enumerate(lista, 1):
        g = _txt(pasta, f"_short{i}_gancho.txt", s["gancho"], 22)
        r = _txt(pasta, f"_short{i}_rodape.txt", s.get("rodape", "Full video on the channel"), 30)
        if s.get("hq"):  # estilo HQ (2026-12-31): letra de quadrinho amarela com contorno grosso
            fonte, cor, tam, borda = str(Path(FONTE).parent / "Bangers-Regular.ttf"), "0xFFE11A", 104, 11
        else:
            cor, tam, borda = "0xFFC25C", 72, 5
        filtro = (
            "[0:v]split=2[a][b];"
            "[a]scale=-2:1920,crop=1080:1920,boxblur=30:2,eq=brightness=-0.25[fundo];"
            "[b]scale=1250:-2,crop=1080:ih[meio];"
            "[fundo][meio]overlay=(W-w)/2:(H-h)/2[v1];"
            f"[v1]drawtext=fontfile='{fonte}':textfile='{g}':fontcolor={cor}:fontsize={tam}:line_spacing=14:"
            "x=(w-text_w)/2:y=290:borderw=%d:bordercolor=0x050912," % borda +
            f"drawtext=fontfile='{fonte}':textfile='{r}':fontcolor=0xFFF4DC:fontsize=46:line_spacing=10:"
            "x=(w-text_w)/2:y=h-420:borderw=4:bordercolor=0x050912[v]"
        )
        destino = pasta / f"short_{s.get('n', i)}.mp4"
        dur, fonte_v, mapa = s["ate"] - s["de"], [], "0:a"
        if s.get("hq"):
            limpa, t0 = limpo(pasta, s["de"], s["ate"])
            _ass(pasta, s["de"], s["ate"], pasta / "_short" / "leg.ass")
            pf = str(Path(FONTE).parent).replace(":", "\\:")
            filtro = filtro.replace("scale=1250:-2,crop=1080:ih", "scale=1130:-2,crop=1080:ih").replace("line_spacing=14:", "line_spacing=6:text_align=C:").replace("y=h-420", "y=h-300")
            filtro = filtro[:-3] + f"[v2];[v2]ass='{pasta / '_short' / 'leg.ass'}':fontsdir='{pf}'[v]"
            fonte_v, mapa = ["-ss", f"{s['de'] - t0:.3f}", "-t", f"{dur:.3f}", "-i", str(limpa)], "1:a"
        subprocess.run([config.ffmpeg(), "-y", "-v", "error", *fonte_v, "-ss", str(s["de"]), "-t", f"{dur:.3f}", "-i",
                        str(pasta / video), "-filter_complex", filtro, "-map", "[v]", "-map", mapa,
                        "-af", "afade=t=in:d=0.3,afade=t=out:st=%f:d=0.6" % max(s["ate"] - s["de"] - 0.6, 0),
                        "-c:v", "libx264", "-crf", "20", "-preset", "medium", "-pix_fmt", "yuv420p",
                        "-c:a", "aac", "-b:a", "160k", str(destino)], check=True)
        print(destino)


if __name__ == "__main__":
    fazer(sys.argv[1], json.loads(sys.argv[2]))
