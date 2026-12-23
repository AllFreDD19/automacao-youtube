"""pacote.py <pasta do projeto>: junta num só arquivo .zip tudo o que o dono precisa para publicar um vídeo
(pedido do dono em 2026-12-01: "um arquivo com o vídeo, thumb, descrição e título junto").

Conteúdo: <título>.mp4, <título>.txt (título, 3 alternativos e descrição com fontes e créditos), as 3 thumbs
(sem as versões _celular/_cena de conferência), roteiro_completo.txt, no Le Disciple entregaveis.md, e a pasta
shorts/ (short_N.mp4 + short_N.txt com título e descrição; ver fazer_shorts.py).
O mp4 vai sem recompressão (ZIP_STORED: vídeo já é comprimido; só junta). Saída: <pasta>/<título>.zip.
Entregar com SendUserFile e depois limpar o disco (retomar.py --entregue; apagar cenas/, mp4, zip e _vivo_).
"""
import re
import sys
import unicodedata
import zipfile
from pathlib import Path

FIXOS = {"para_gravar.txt", "roteiro_completo.txt", "descricao_youtube.txt", "entregue.txt"}


def simples(nome, maximo=60):
    """Nome seguro para qualquer extrator (Windows, celular): sem acento, só letras/números/hífen/_ e sem espaço no
    fim. Em 2026-12-02 o dono não conseguiu extrair os zips com nomes acentuados, com apóstrofo e cortados."""
    n = unicodedata.normalize("NFKD", nome).encode("ascii", "ignore").decode()
    n = re.sub(r"[^A-Za-z0-9]+", "_", n).strip("_")
    return n[:maximo].strip("_") or "video"


def montar(pasta):
    pasta = Path(pasta)
    videos = [f for f in pasta.glob("*.mp4") if f.name not in ("montado.mp4", "video_final.mp4")]
    if len(videos) != 1:
        raise SystemExit(f"{pasta}: esperava 1 vídeo final, achei {[v.name for v in videos]}")
    video = videos[0]
    titulo = video.stem
    txt = pasta / f"{titulo}.txt"
    thumbs = sorted(f for f in pasta.glob("thumb_*.jpg") if not f.stem.endswith(("_cena", "_celular")))
    extras = [f for f in (pasta / "roteiro_completo.txt", pasta / "entregaveis.md") if f.exists()]
    if not txt.exists() or not thumbs:
        raise SystemExit(f"{pasta}: falta {'o .txt do título' if not txt.exists() else 'thumbs'}")
    nome = simples(titulo)
    destino = pasta / f"{nome}.zip"
    with zipfile.ZipFile(destino, "w") as z:
        z.write(video, f"{nome}.mp4", compress_type=zipfile.ZIP_STORED)
        z.write(txt, "titulo_e_descricao.txt", compress_type=zipfile.ZIP_DEFLATED)
        for i, t in enumerate(thumbs, 1):
            z.write(t, f"thumb_{i}.jpg", compress_type=zipfile.ZIP_STORED)
        for f in extras:
            z.write(f, f.name, compress_type=zipfile.ZIP_DEFLATED)
        for f in sorted((pasta / "shorts").glob("short_*.*")) if (pasta / "shorts").exists() else []:
            z.write(f, f"shorts/{f.name}", compress_type=zipfile.ZIP_STORED if f.suffix == ".mp4" else zipfile.ZIP_DEFLATED)
    print(destino, f"({destino.stat().st_size / 1e6:.0f} MB, {len(thumbs)} thumbs)")
    return destino


def _caber(mp4, limite_mb=380):  # o limite de envio variou (500 e depois 400 MiB em 2026-12-23)
    """O envio pelo chat aceita no máximo 500 MiB (Asiria, 44 min, deu 672 MiB e não foi): recomprime em 2 passadas
    no tamanho certo, mantendo 1080p."""
    import subprocess, tempfile
    if mp4.stat().st_size <= limite_mb * 1024 * 1024:
        return
    dur = float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", str(mp4)],
                               capture_output=True, text=True).stdout)
    kbps = int(limite_mb * 8 * 1024 / dur) - 140  # 128k de áudio + folga
    log = tempfile.mktemp()
    tmp = mp4.with_name(mp4.stem + "_tmp.mp4")
    base = ["ffmpeg", "-v", "error", "-y", "-i", str(mp4), "-c:v", "libx264", "-preset", "slow", "-b:v", f"{kbps}k", "-passlogfile", log]
    subprocess.run(base + ["-pass", "1", "-an", "-f", "mp4", "/dev/null"], check=True)
    subprocess.run(base + ["-pass", "2", "-c:a", "aac", "-b:a", "128k", "-movflags", "+faststart", str(tmp)], check=True)
    tmp.replace(mp4)
    print(f"  vídeo recomprimido para caber no envio ({kbps} kbps): {mp4.stat().st_size / 2**20:.0f} MiB")


def soltos(pasta):
    """Entrega SEM zip (dono, 2026-12-02: não conseguia extrair): copia para entregas/<projeto>/ os arquivos com nomes
    simples e imprime a lista para mandar com SendUserFile."""
    import shutil
    pasta = Path(pasta)
    videos = [f for f in pasta.glob("*.mp4") if f.name not in ("montado.mp4", "video_final.mp4")]
    if len(videos) != 1:
        raise SystemExit(f"{pasta}: esperava 1 vídeo final, achei {[v.name for v in videos]}")
    video = videos[0]; nome = simples(video.stem)
    dest = Path(__file__).resolve().parents[2] / "entregas" / pasta.name
    shutil.rmtree(dest, ignore_errors=True); dest.mkdir(parents=True)
    # Todos os arquivos com o mesmo prefixo (tema da pasta) para o dono associar depois de baixar (dono, 2026-12-23)
    pre = simples(pasta.name.split("-", 1)[-1])
    shutil.copy(video, dest / f"{pre}_video.mp4")
    _caber(dest / f"{pre}_video.mp4")
    shutil.copy(pasta / f"{video.stem}.txt", dest / f"{pre}_titulo_e_descricao.txt")
    thumbs = sorted(f for f in pasta.glob("thumb_*.jpg") if not f.stem.endswith(("_cena", "_celular")))
    for i, t in enumerate(thumbs, 1):
        shutil.copy(t, dest / f"{pre}_thumb_{i}.jpg")
    for f, nome_f in ((pasta / "roteiro_completo.txt", "roteiro.txt"), (pasta / "entregaveis.md", "prompts_e_anuncio.md")):
        if f.exists():
            shutil.copy(f, dest / f"{pre}_{nome_f}")
    for f in sorted((pasta / "shorts").glob("short_*.*")) if (pasta / "shorts").exists() else []:
        shutil.copy(f, dest / f"{pre}_{f.stem}{'_titulo_e_descricao' if f.suffix == '.txt' else ''}{f.suffix}")
    arquivos = sorted(str(f) for f in dest.iterdir())
    print(dest, len(arquivos), "arquivos")
    return arquivos


if __name__ == "__main__":
    if sys.argv[1] == "--soltos":
        for p in sys.argv[2:]:
            soltos(p)
        sys.exit()
    for p in sys.argv[1:]:
        montar(p)
