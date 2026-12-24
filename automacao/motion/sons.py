"""Efeitos sonoros nas ações da tela (2026-12-24, guia de ofício do HyperFrames, `skills/hyperframes/references/sound.md`).

Poucos e exatos: todo efeito tem causa na tela. whoosh só em troca de cena com movimento (whip, zoom, íris); pop quando
um selo, ícone, número ou balão pousa; riser + impacto UMA vez no vídeo (cena com "climax": true, a revelação). O pico
do som cai junto com o pico da imagem; 2-3 versões do mesmo som se alternam (tom levemente diferente) para não soar
repetido. Faixa única `sfx.wav`, misturada no render abaixo da voz.

Sons: `sons/sfx/` (Pixabay Content License: uso comercial, sem atribuição; vieram do HyperFrames, ver CREDITS.md).
Cena pode pedir efeitos à mão: "sfx": [{"som": "pop", "ev": "nome"} | {"som": "click-soft", "t": 1.2, "ganho": -3}]
(t em segundos desde o início da cena; ev = nome de um evento da cena). "sfx": false no storyboard desliga tudo.
"""
import subprocess
import wave
from pathlib import Path

import numpy as np

from .. import config

PASTA = Path(__file__).resolve().parents[2] / "sons" / "sfx"
SR = 48000
FUSAO = 0.5
# pico desejado de cada som na mistura (dBFS); a voz fica perto de -3 e a música bem abaixo dela
PICO = {"whoosh": -17, "whoosh-cinematic": -19, "whoosh-short": -20, "pop": -17, "click-soft": -20, "click": -20,
        "impact-bass-1": -12, "impact-bass-2": -13, "riser": -19, "sparkle": -23, "key-press": -23, "chime": -24,
        "ping": -22}
TAXAS = [1.0, 0.94, 1.06]
_cache = {}


def _som(nome):
    if nome not in _cache:
        bruto = subprocess.run([config.ffmpeg(), "-v", "error", "-i", str(PASTA / f"{nome}.mp3"), "-f", "f32le",
                                "-ac", "1", "-ar", str(SR), "-"], capture_output=True, check=True).stdout
        x = np.frombuffer(bruto, dtype=np.float32).copy()
        pico = float(np.abs(x).max()) or 1.0
        x *= 10 ** (PICO.get(nome, -20) / 20) / pico
        env = np.convolve(np.abs(x), np.ones(480) / 480, mode="same")
        _cache[nome] = (x, int(env.argmax()))  # amostra do pico (para alinhar com a imagem)
    return _cache[nome]


def pistas(dados):
    """Lista de (segundo do PICO do som, nome, ganho extra em dB)."""
    cues, cont = [], {}

    def add(t, nome, ganho=0.0, pico=True):
        cues.append((t, nome, ganho, pico))

    for i, c in enumerate(dados["cenas"]):
        t0, ev, m, p = c["t0"], c.get("ev") or {}, c["modelo"], c.get("params") or {}
        ini = t0 - (FUSAO if i else 0)
        tr = c.get("trans")
        if tr == "whip":
            add(ini + 0.26, ["whoosh", "whoosh-short"][cont.setdefault("w", 0) % 2])
            cont["w"] += 1
        elif tr == "zoom":
            add(ini + 0.32, "whoosh-cinematic", -2)
        elif tr == "iris":
            add(ini + 0.3, "whoosh-short", -5)
        if c.get("climax"):
            add(t0 + 0.02, "riser", 0, pico=True)
            add(t0 + 0.05, "impact-bass-1")
        if m == "pergunta":
            add(ini + 0.32, "pop", -4)
        elif m == "ano":
            add(ini + 1.25, "pop", -2)
        elif m == "icones":
            for j in range(len(p.get("itens") or [])):
                tj = t0 + ev[f"icone{j}"] if f"icone{j}" in ev else ini + 0.3 + j * 0.7
                add(tj + 0.12, "pop", -3)
        elif m == "cena_personagem":
            if p.get("balao") and "balao" in ev:
                add(t0 + ev["balao"] + 0.15, "pop", -4)
            for j in range(len(p.get("icones") or [])):
                if f"icone{j}" in ev:
                    add(t0 + ev[f"icone{j}"] + 0.15, "pop", -5)
        elif m == "apresentacao":
            if "nome" in ev:
                add(t0 + ev["nome"] + 0.1, "pop", -2)
            if "canal" in ev:
                add(t0 + ev["canal"] + 0.25, "whoosh-cinematic", -4)
        elif m == "estudo":
            add(ini + 0.5, "click-soft", -2)
        for s in c.get("sfx") or []:
            t = t0 + (ev[s["ev"]] if s.get("ev") in ev else float(s.get("t", 0)))
            add(t, s["som"], float(s.get("ganho", 0)))
    return cues


def montar(dados, destino, de=0.0, ate=None):
    ate = ate or dados["cenas"][-1]["t1"]
    buf = np.zeros(int((ate - de + 3) * SR), dtype=np.float32)
    ultimo, n = {}, 0
    for t, nome, ganho, _ in sorted(pistas(dados)):
        if not (PASTA / f"{nome}.mp3").exists():
            continue
        fam = nome.split("-")[0]
        if t - ultimo.get(fam, -9) < 0.5:  # dois sons iguais colados soam como erro
            continue
        ultimo[fam] = t
        x, pk = _som(nome)
        taxa = TAXAS[n % len(TAXAS)]
        n += 1
        if taxa != 1.0:  # versão levemente mais grave/aguda (2-3 versões do mesmo som)
            idx = np.arange(0, len(x) - 1, taxa)
            x, pk = np.interp(idx, np.arange(len(x)), x).astype(np.float32), int(pk / taxa)
        x = x * 10 ** (ganho / 20)
        ini = int((t - de) * SR) - pk
        a, b = max(ini, 0), min(ini + len(x), len(buf))
        if b > a:
            buf[a:b] += x[a - ini:b - ini]
    if not n:
        return None
    buf = np.clip(buf, -1, 1)
    est = (np.repeat(buf[:, None], 2, axis=1) * 32767).astype(np.int16)
    with wave.open(str(destino), "wb") as w:
        w.setnchannels(2)
        w.setsampwidth(2)
        w.setframerate(SR)
        w.writeframes(est.tobytes())
    print(f"  efeitos sonoros: {n} em {destino.name}")
    return destino
