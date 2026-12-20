"""por_musica.py <entregas/pasta> <canal> — põe música de fundo num vídeo JÁ entregue que saiu sem música
(2026-12-20: o container novo estava sem musicas/ e 4 vídeos saíram mudos de trilha). A imagem é copiada
(sem re-renderizar); o áudio (só a voz) é misturado com as faixas do clima do canal pela mesma mistura da edição
(ducking) e os créditos entram na descrição (bloco "Music:" antes de "Tags:"). Grava <video>_musica.mp4 e troca."""
import subprocess, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
from automacao import config, musica  # noqa: E402

pasta, canal = Path(sys.argv[1]), sys.argv[2]
video = next(v for v in sorted(pasta.glob("*.mp4")) if not v.name.startswith("short") and not v.stem.endswith("_musica"))
dur = musica._duracao(video)
faixas, creditos = musica.escolher({"canal": canal}, dur)
if not faixas:
    sys.exit(f"sem faixas para o canal {canal}: baixe as músicas antes")
saida = video.with_name(video.stem + "_musica.mp4")
cmd = [config.ffmpeg(), "-y", "-loglevel", "error", "-i", str(video)]
for f in faixas:
    cmd += ["-i", str(f)]
cmd += ["-filter_complex", musica.filtro_mistura(len(faixas), 1, dur, canal), "-map", "0:v", "-map", "[a]",
        "-c:v", "copy", "-c:a", "aac", "-b:a", "192k", "-movflags", "+faststart", str(saida)]
subprocess.run(cmd, check=True)
saida.replace(video)
txt = pasta / "titulo_e_descricao.txt"
if txt.exists():
    t = txt.read_text(encoding="utf-8")
    if "Music:" not in t:
        bloco = "Music:\n" + "\n".join(creditos) + "\n\n"
        t = t.replace("Tags:", bloco + "Tags:", 1) if "Tags:" in t else t.rstrip() + "\n\n" + bloco
        txt.write_text(t, encoding="utf-8")
print(f"ok {video.name}: {', '.join(f.stem for f in dict.fromkeys(faixas))}")
