"""Conserta cenas mal alinhadas pelo Whisper usando os tempos exatos de cada parágrafo (narracao_usuario_blocos.json).

Depois do `alinhar` (doc_voz), cenas com ritmo absurdo (ex.: 0,3 s para 80 caracteres e a seguinte com 31 s) estragam
imagem e legenda. Aqui: cada cena é ligada ao seu parágrafo; num parágrafo com alguma cena fora do ritmo normal, as
cenas dele são redistribuídas por número de caracteres entre o início e o fim reais do parágrafo, e a legenda dessas
cenas passa a dividir o tempo por igual. As outras cenas ficam com o tempo do Whisper. O áudio é recortado de novo.
Uso: corrigir_alinhamento.py <pasta> [--min=8] [--max=26]   (caracteres por segundo aceitos)
"""
import json
import re
import subprocess
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
from automacao import config, narracao  # noqa: E402

pasta = Path(sys.argv[1])
opc = dict(a[2:].split("=") for a in sys.argv[2:] if a.startswith("--"))
MIN, MAX = float(opc.get("min", 8)), float(opc.get("max", 26))
r = json.loads((pasta / "roteiro.json").read_text(encoding="utf-8"))
blocos = [b for b in json.loads((pasta / "narracao_usuario_blocos.json").read_text(encoding="utf-8")) if b.get("tipo", "fala") == "fala"]
norm = lambda s: re.sub(r"\W+", "", s.lower())
cenas = r["cenas"]

# posição de cada cena no texto inteiro (as cenas podem atravessar parágrafos) e tempo real de cada posição
texto, limites = "", []
for bl in blocos:
    limites.append((len(texto), len(texto) + len(norm(bl["texto"])), bl["ini"], bl["fim"]))
    texto += norm(bl["texto"])
pos, cur = [], 0
for c in cenas:
    t = norm(c["narracao"])
    k = texto.find(t[:20], cur)
    if k < 0 or k - cur > 200:
        sys.exit(f"cena {c['id']} não achada no texto dos blocos")
    pos.append(k)
    cur = k + len(t)


def bloco_de(k):
    return next(i for i, (a, b2, _, _) in enumerate(limites) if a <= k < b2 or i == len(limites) - 1)


def tempo(k):
    a, b2, ti, tf = limites[bloco_de(k)]
    return ti + (tf - ti) * (k - a) / max(b2 - a, 1)


cortes = [0.0]
for c in cenas:
    cortes.append(cortes[-1] + c["duracao"])
ruins = set()
for i, c in enumerate(cenas):
    taxa = len(c["narracao"]) / max(c["duracao"], 0.01)
    if not MIN <= taxa <= MAX:
        ruins.update({bloco_de(pos[i]), bloco_de(min(pos[i] + len(norm(c["narracao"])) - 1, len(texto) - 1))})
mexidas = [i for i in range(len(cenas)) if bloco_de(pos[i]) in ruins]
for i in mexidas:
    cortes[i] = max(tempo(pos[i]) - 0.08, cortes[i - 1] + 0.3 if i else 0.0)
    cenas[i].pop("tempos", None)
    if i + 1 < len(cenas) and i + 1 not in mexidas:
        cortes[i + 1] = max(cortes[i + 1], cortes[i] + 0.3)
    if i > 0 and i - 1 not in mexidas:
        cenas[i - 1].pop("tempos", None)
for bi in sorted(ruins):
    print(f"bloco {blocos[bi]['bloco']} redistribuído")
cortes[-1] = narracao.duracao_audio(pasta / "narracao_usuario.mp3")

inteiro = pasta / "audio" / "_narracao_inteira.wav"
subprocess.run([config.ffmpeg(), "-y", "-v", "error", "-i", str(pasta / "narracao_usuario.mp3"), "-ac", "1", "-ar",
                "48000", "-c:a", "pcm_s16le", str(inteiro)], check=True)
for i, c in enumerate(cenas):
    novo = round(cortes[i + 1] - cortes[i], 3)
    if abs(novo - c["duracao"]) < 0.02:
        continue
    destino = pasta / c["audio"]
    subprocess.run([config.ffmpeg(), "-y", "-v", "error", "-ss", f"{cortes[i]:.3f}", "-i", str(inteiro), "-t", f"{novo:.3f}",
                    "-ac", "1", "-ar", "48000", "-c:a", "pcm_s16le", str(destino)], check=True)
    c["duracao"] = round(narracao.duracao_audio(destino), 3)
inteiro.unlink(missing_ok=True)
(pasta / "roteiro.json").write_text(json.dumps(r, ensure_ascii=False, indent=1), encoding="utf-8")
fora = [(c["id"], round(len(c["narracao"]) / c["duracao"], 1)) for c in cenas if not MIN <= len(c["narracao"]) / c["duracao"] <= MAX]
print(f"{len(ruins)} parágrafo(s) corrigido(s); ainda fora do ritmo: {fora[:10]}")
