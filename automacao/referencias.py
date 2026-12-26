"""Referências de outros canais: medir, guardar o histórico e comparar com os nossos vídeos (2026-12-26).

  python -m automacao.referencias medir <video.mp4> --nome "Kurzgesagt - Habits" [--canal-ref kurzgesagt] [--nosso]
      Mede o ritmo de um vídeo: câmera andando, imagem parada, maior trecho parado, cortes por minuto, plano médio,
      silêncios por minuto (pulse.py da skill reverse-engineer-video + modelos/nuvem/camera_video.py). Gera as folhas
      de 1 quadro por segundo em referencias_canais/<nome>/ e acrescenta a linha em referencias_canais/metricas.jsonl.
      --nosso marca o vídeo como nosso (entra na comparação como "nós").

  python -m automacao.referencias tabela
      Tabela com todas as referências medidas x os nossos vídeos (média de cada grupo e a diferença).

  python -m automacao.referencias buscar "<termo>"
      Procura no Internet Archive vídeos COM LICENÇA declarada (Creative Commons/domínio público) para estudo.

De onde vêm os vídeos: o YouTube e o Vimeo bloqueiam downloads daqui (nuvem). Caminhos certos: (1) o dono manda o
arquivo pelo chat ou deixa em referencias_canais/entrada/; (2) material com licença no Internet Archive (`buscar`).
Os vídeos de referência servem SÓ para medir e estudar o estilo: nada deles entra nos nossos vídeos.
"""
import json
import re
import subprocess
import sys
import time
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent
PASTA = RAIZ / "referencias_canais"
HIST = PASTA / "metricas.jsonl"
SKILL = RAIZ / ".claude" / "skills" / "reverse-engineer-video" / "scripts"


def _slug(s):
    return re.sub(r"[^a-z0-9]+", "-", s.lower()).strip("-")[:60] or "video"


def medir(video, nome, canal_ref="", nosso=False):
    from . import config
    video = Path(video)
    dest = PASTA / _slug(nome)
    dest.mkdir(parents=True, exist_ok=True)
    leve = dest / "leve.mp4"  # 640x360 a 25 q/s: medir rápido e igual para todos
    subprocess.run([config.ffmpeg(), "-v", "error", "-y", "-i", str(video), "-vf", "scale=640:360,fps=25", "-c:v",
                    "libx264", "-preset", "veryfast", "-crf", "23", "-c:a", "aac", "-ac", "1", str(leve)], check=True)
    subprocess.run([sys.executable, str(SKILL / "pulse.py"), str(leve), str(dest / "pulse")], check=True,
                   capture_output=True)
    p = json.loads((dest / "pulse" / "pulse.json").read_text())
    cam = subprocess.run([sys.executable, str(RAIZ / "modelos/nuvem/camera_video.py"), str(leve)],
                         capture_output=True, text=True, check=True).stdout.strip().splitlines()[-1]
    c = json.loads(cam)
    linha = {"nome": nome, "canal": canal_ref, "nosso": nosso, "data": time.strftime("%Y-%m-%d"),
             "duracao_s": round(p["duration"], 1), "camera_pct": c["camera_andando_pct"],
             "zoom_por_s_pct": c["zoom_medio_por_s_pct"], "parado_pct": c["imagem_toda_parada_pct"],
             "maior_parado_s": c["maior_parado_s"], "cortes_min": p["cuts_per_min"], "plano_medio_s": p["avg_shot_s"],
             "movimento": p["motion_mean"], "silencios_min": round(len(p["silent_runs_ge_0.5s"]) / p["duration"] * 60, 2)}
    leve.unlink(missing_ok=True)
    with open(HIST, "a", encoding="utf-8") as f:
        f.write(json.dumps(linha, ensure_ascii=False) + "\n")
    print(json.dumps(linha, ensure_ascii=False, indent=1))
    print(f"Folhas (1 quadro/s): {dest / 'pulse'}/sheet_*.jpg — abrir e anotar O QUE faz o ritmo (não só os números).")
    return linha


COLS = [("camera_pct", "Câmera andando %"), ("parado_pct", "Imagem parada %"), ("maior_parado_s", "Maior parado s"),
        ("cortes_min", "Cortes/min"), ("plano_medio_s", "Plano médio s"), ("silencios_min", "Silêncios/min")]


def tabela():
    if not HIST.exists():
        print("Nada medido ainda.")
        return
    ls = [json.loads(x) for x in HIST.read_text(encoding="utf-8").splitlines() if x.strip()]
    out = ["| Vídeo | " + " | ".join(n for _, n in COLS) + " |", "|---|" + "---|" * len(COLS)]
    for l in ls:
        out.append(f"| {'**nós** ' if l['nosso'] else ''}{l['nome']} | " + " | ".join(str(l[k]) for k, _ in COLS) + " |")
    refs, nos = [l for l in ls if not l["nosso"]], [l for l in ls if l["nosso"]]
    med = lambda g, k: round(sum(x[k] for x in g) / len(g), 1) if g else None  # noqa: E731
    if refs:
        out.append("| **média das referências** | " + " | ".join(str(med(refs, k)) for k, _ in COLS) + " |")
    if nos:
        out.append("| **média dos nossos** | " + " | ".join(str(med(nos, k)) for k, _ in COLS) + " |")
    print("\n".join(out))
    return out


def buscar(termo, n=15):
    import requests
    from . import config
    r = requests.get("https://archive.org/advancedsearch.php",
                     params={"q": f"({termo}) AND mediatype:movies AND licenseurl:*", "rows": n, "output": "json",
                             "fl[]": ["identifier", "title", "licenseurl", "creator"]},
                     headers={"User-Agent": config.USER_AGENT}, timeout=40)
    for d in r.json()["response"]["docs"]:
        print(f"{d.get('identifier')} | {str(d.get('title'))[:70]} | {d.get('creator')} | {d.get('licenseurl')}")
    print("Baixar: https://archive.org/details/<identifier> (conferir que quem publicou é o dono do canal).")


def main():
    a = sys.argv[1:]
    if not a or a[0] not in ("medir", "tabela", "buscar"):
        print(__doc__)
        return
    op = {k[2:]: v for k, v in zip(a, a[1:]) if k.startswith("--")}
    if a[0] == "medir":
        medir(a[1], op.get("nome", Path(a[1]).stem), op.get("canal-ref", ""), "--nosso" in a)
    elif a[0] == "tabela":
        tabela()
    else:
        buscar(a[1])


if __name__ == "__main__":
    main()
