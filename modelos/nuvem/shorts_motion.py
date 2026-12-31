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
        destino = pasta / f"short_{i}.mp4"
        subprocess.run([config.ffmpeg(), "-y", "-v", "error", "-ss", str(s["de"]), "-to", str(s["ate"]), "-i",
                        str(pasta / video), "-filter_complex", filtro, "-map", "[v]", "-map", "0:a",
                        "-af", "afade=t=in:d=0.3,afade=t=out:st=%f:d=0.6" % max(s["ate"] - s["de"] - 0.6, 0),
                        "-c:v", "libx264", "-crf", "20", "-preset", "medium", "-pix_fmt", "yuv420p",
                        "-c:a", "aac", "-b:a", "160k", str(destino)], check=True)
        print(destino)


if __name__ == "__main__":
    fazer(sys.argv[1], json.loads(sys.argv[2]))
