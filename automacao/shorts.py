"""Shorts verticais (1080x1920, 30-60 s) tirados de um documentário já narrado (pedido do dono em 2026-12-01).

Uso: python -m automacao.shorts <pasta> <cena_de> <cena_ate> "<GANCHO>" [nome]
  - usa o áudio de cada cena (audio/cena_XXX.wav), as imagens/animações (visuais) e o tempo de cada palavra
    (`tempos`, gravado pelo alinhar): não precisa do vídeo final, então dá para fazer shorts de vídeos antigos;
  - imagem no centro (largura toda, zoom lento) com a mesma imagem desfocada preenchendo em cima e embaixo;
  - legenda grande, 3 palavras por vez, no meio de baixo; GANCHO no topo nos primeiros 3,5 s; chamada para o vídeo
    completo nos últimos 2,5 s; música do clima do vídeo bem baixa.
Saída: <pasta>/shorts/<nome>.mp4 (+ <nome>.txt com título e descrição curta, se o roteiro tiver "shorts").
"""
import json
import subprocess
import sys
from pathlib import Path

from automacao import config

L, A, FPS = 1080, 1920, 30
ALT_FRENTE = 810  # imagem do centro em 4:3 (recorte do meio da cena 16:9): maior na tela do celular
FONTE = str(config.PASTA_FONTES / "Anton-Regular.ttf")
CTA = {"le-disciple": "VIDÉO COMPLÈTE SUR LA CHAÎNE", "imperios": "VIDEO COMPLETO EN EL CANAL",
       "coreano": "전체 영상은 채널에서"}
# short avulso (personagem, reflexão, fato curioso: não é trecho de um vídeo)
CTA_AVULSO = {"le-disciple": "ABONNEZ-VOUS POUR PLUS", "imperios": "SÍGUENOS PARA MÁS HISTORIA",
              "coreano": "구독하고 매일 밤 함께해요"}


def _dur(f):
    r = subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", str(f)],
                       capture_output=True, text=True)
    return float(r.stdout.strip())


def _ff(args):
    r = subprocess.run(["ffmpeg", "-y", "-hide_banner", "-loglevel", "error", *args], capture_output=True, text=True)
    if r.returncode:
        raise RuntimeError(r.stderr[-1200:])


def _esc(t):
    return t.replace("\\", "\\\\").replace(":", "\\:").replace("'", "’").replace("%", "\\%")


def _quebra(texto, n=16):
    linhas, atual = [], ""
    for p in texto.split():
        if atual and len(atual) + 1 + len(p) > n:
            linhas.append(atual)
            atual = p
        else:
            atual = f"{atual} {p}".strip()
    return linhas + ([atual] if atual else [])


def _srt_tempo(s):
    h, s = divmod(s, 3600)
    m, s = divmod(s, 60)
    return f"{int(h):02d}:{int(m):02d}:{s:06.3f}".replace(".", ",")


def gerar(pasta, de, ate, gancho, nome=None, avulso=False):
    pasta = Path(pasta)
    r = json.loads((pasta / "roteiro.json").read_text(encoding="utf-8"))
    canal = r.get("canal", "imperios")
    cenas = [c for c in r["cenas"] if int(de) <= int(c["id"]) <= int(ate)]
    nome = nome or f"short_{int(de):03d}_{int(ate):03d}"
    saida_dir = pasta / "shorts"
    tmp = saida_dir / f"_{nome}"
    tmp.mkdir(parents=True, exist_ok=True)

    partes, legendas, t0 = [], [], 0.0
    for i, c in enumerate(cenas):
        wav = pasta / c["audio"]
        dur = _dur(wav)
        img = pasta / c.get("visual_arquivo", "")
        q = int(dur * FPS) + 1
        zoom = "min(1.0+0.0009*on,1.15)" if i % 2 == 0 else "max(1.15-0.0009*on,1.0)"
        filtro = (f"[0:v]split[a][b];"
                  f"[a]scale={L}:{A}:force_original_aspect_ratio=increase,crop={L}:{A},boxblur=30:3,eq=brightness=-0.12[fundo];"
                  f"[b]scale=-2:{ALT_FRENTE*2},zoompan=z='{zoom}':d={q}:x='iw/2-(iw/zoom/2)':y='ih/2-(ih/zoom/2)':s={ALT_FRENTE*16//9}x{ALT_FRENTE}:fps={FPS},crop={L}:{ALT_FRENTE}[frente];"
                  f"[fundo]loop=loop=-1:size=1,fps={FPS},trim=duration={dur:.3f}[f2];"
                  f"[f2][frente]overlay=0:(H-h)/2-150:shortest=1,format=yuv420p[v]")
        entrada = ["-loop", "1", "-i", str(img)]
        if img.suffix == ".mp4":  # cena de vídeo real (videos_arquivo.py): o próprio movimento, sem zoom
            entrada = ["-stream_loop", "-1", "-i", str(img)]
            filtro = (f"[0:v]split[a][b];"
                      f"[a]scale={L}:{A}:force_original_aspect_ratio=increase,crop={L}:{A},boxblur=30:3,eq=brightness=-0.12,fps={FPS}[fundo];"
                      f"[b]scale=-2:{ALT_FRENTE},crop={L}:{ALT_FRENTE},fps={FPS}[frente];"
                      f"[fundo]trim=duration={dur:.3f}[f2];"
                      f"[f2][frente]overlay=0:(H-h)/2-150:shortest=1,format=yuv420p[v]")
        parte = tmp / f"p{i:03d}.mp4"
        _ff(entrada + ["-i", str(wav), "-filter_complex", filtro, "-map", "[v]", "-map", "1:a",
             "-t", f"{dur:.3f}", "-c:v", "libx264", "-preset", "veryfast", "-crf", "21", "-c:a", "aac", "-b:a", "160k",
             "-ar", "44100", str(parte)])
        partes.append(parte)
        # legenda: palavras do texto com o tempo real (relativo ao começo da cena), 3 por vez
        palavras = c["narracao"].split()
        tempos = c.get("tempos") or []
        if tempos and len(tempos) == len(palavras):
            base = tempos[0][0]
            for k in range(0, len(palavras), 3):
                ini = t0 + max(0.0, tempos[k][0] - base)
                fim = t0 + max(0.0, tempos[min(k + 2, len(palavras) - 1)][1] - base)
                legendas.append((ini, max(fim, ini + 0.3), " ".join(palavras[k:k + 3])))
        else:  # sem tempos: divide por igual
            grupos = [" ".join(palavras[k:k + 3]) for k in range(0, len(palavras), 3)]
            for k, g in enumerate(grupos):
                legendas.append((t0 + dur * k / len(grupos), t0 + dur * (k + 1) / len(grupos), g))
        t0 += dur

    lista = tmp / "lista.txt"
    lista.write_text("".join(f"file '{p.name}'\n" for p in partes))
    junto = tmp / "junto.mp4"
    _ff(["-f", "concat", "-safe", "0", "-i", str(lista), "-c", "copy", str(junto)])

    ko = canal == "coreano"  # canal coreano: fontes com hangul (Black Han Sans no gancho, NanumGothic na legenda)
    # coreano: o libass quebra a linha entre sílabas (쇼펜하우/어는); quebrar à mão só nos espaços
    srt = tmp / "leg.srt"
    srt.write_text("".join(f"{n}\n{_srt_tempo(a)} --> {_srt_tempo(b)}\n"
                           f"{chr(10).join(_quebra(t, 8)) if ko else t.upper()}\n\n"
                           for n, (a, b, t) in enumerate(legendas, 1)), encoding="utf-8")
    fonte = str(config.PASTA_FONTES / "BlackHanSans-Regular.ttf") if ko else FONTE
    largura = 9 if ko else 16
    estilo = (f"FontName={'NanumGothic' if ko else 'Anton'},FontSize=26,PrimaryColour=&H0000FFFF,OutlineColour=&H00000000,"
              "BorderStyle=1,Outline=3,Shadow=1,Alignment=2,MarginV=78")
    total = t0
    txt = []
    for j, linha in enumerate(_quebra(gancho.upper(), largura)):
        txt.append(f"drawtext=fontfile='{fonte}':text='{_esc(linha)}':fontsize=96:fontcolor=white:borderw=8:"
                   f"bordercolor=black:x=(w-text_w)/2:y={170 + j * 120}:enable='lt(t,3.5)'")
    for j, linha in enumerate(_quebra((CTA_AVULSO if avulso else CTA).get(canal, CTA["imperios"]), largura)):
        txt.append(f"drawtext=fontfile='{fonte}':text='{_esc(linha)}':fontsize=84:fontcolor=yellow:borderw=7:"
                   f"bordercolor=black:x=(w-text_w)/2:y={230 + j * 110}:enable='gt(t,{total - 2.5:.2f})'")
    vf = f"subtitles={srt.name}:fontsdir={config.PASTA_FONTES}:force_style='{estilo}'," + ",".join(txt)

    entradas, mix = ["-i", junto.name], "[0:a]anull[a]"
    clima = r.get("tom_musica") or config.MUSICA_CANAIS.get(canal)
    faixas = sorted((config.RAIZ / "musicas" / clima).glob("*.mp3")) if clima and clima != "nenhuma" else []
    if faixas:
        entradas += ["-stream_loop", "-1", "-i", str(faixas[hash(nome) % len(faixas)])]
        mix = "[1:a]volume=0.07[m];[0:a][m]amix=inputs=2:duration=first:normalize=0[a]"
    destino = saida_dir / f"{nome}.mp4"
    subprocess.run(["ffmpeg", "-y", "-hide_banner", "-loglevel", "error", *entradas, "-filter_complex",
                    f"[0:v]{vf}[v];{mix}", "-map", "[v]", "-map", "[a]", "-t", f"{total:.3f}", "-c:v", "libx264",
                    "-preset", "veryfast", "-crf", "20", "-c:a", "aac", "-b:a", "192k", "-movflags", "+faststart",
                    str(destino.resolve())], cwd=tmp, check=True)
    for f in tmp.iterdir():
        f.unlink()
    tmp.rmdir()
    print(f"{destino} ({total:.1f} s)")
    return destino


if __name__ == "__main__":
    if len(sys.argv) < 5:
        print(__doc__)
        sys.exit(1)
    gerar(sys.argv[1], sys.argv[2], sys.argv[3], sys.argv[4], sys.argv[5] if len(sys.argv) > 5 else None)
