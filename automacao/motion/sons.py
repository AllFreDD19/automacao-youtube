"""Efeitos sonoros nas ações da tela (2026-12-24, guia de ofício do HyperFrames, `skills/hyperframes/references/sound.md`).

Poucos e exatos: todo efeito tem causa na tela. whoosh só em troca de cena com movimento (whip, zoom, íris); pop quando
um selo, ícone, número ou balão pousa; riser + impacto UMA vez no vídeo (cena com "climax": true, a revelação). O pico
do som cai junto com o pico da imagem; 2-3 versões do mesmo som se alternam (tom levemente diferente) para não soar
repetido. Faixa única `sfx.wav`, misturada no render abaixo da voz.

Sons: `sons/kit/` (SFX Kit da Wyzowl, CC0, 320 sons com ponto de sincronia e nível medidos; ver LEIA.md e
catalogo.md, 2026-12-25) e os antigos de `sons/sfx/` (Pixabay Content License, vieram do HyperFrames, ver CREDITS.md).
Cena pode pedir efeitos à mão: "sfx": [{"som": "pop", "ev": "nome"} | {"som": "click-soft", "t": 1.2, "ganho": -3}]
(t em segundos desde o início da cena; ev = nome de um evento da cena). "sfx": false no storyboard desliga tudo.
"""
import json
import subprocess
import wave
from pathlib import Path

import numpy as np

from .. import config

PASTA = Path(__file__).resolve().parents[2] / "sons" / "sfx"
KIT = Path(__file__).resolve().parents[2] / "sons" / "kit"  # SFX Kit (Wyzowl, CC0), 320 sons com dados de sincronia
SR = 48000
FUSAO = 0.5
# sons antigos (sons/sfx): pico desejado na mistura (dBFS); a voz fica perto de -3 e a música bem abaixo dela
PICO = {"whoosh": -17, "whoosh-cinematic": -19, "whoosh-short": -20, "pop": -17, "click-soft": -20, "click": -20,
        "impact-bass-1": -12, "impact-bass-2": -13, "riser": -19, "sparkle": -23, "key-press": -23, "chime": -24,
        "ping": -22}
# sons do kit: o arquivo já vem nivelado (efeito médio ~ -20,5 LUFS para voz a -16); a nossa voz fica ~3 dB abaixo
# disso e o canal é calmo: AJUSTE_KIT dB em todos + o "sob_voz" de cada som (quanto abaixar sob a fala)
AJUSTE_KIT = -1.5
TAXAS = [1.0, 0.94, 1.06]
_cache = {}
_kit = None


def kit():
    global _kit
    if _kit is None:
        f = KIT / "sons.json"
        _kit = json.loads(f.read_text(encoding="utf-8")) if f.exists() else {}
    return _kit


def _arquivo(nome):
    if nome.startswith("passo-") or nome.startswith("amb-"):
        return "sintetizado"
    if nome in kit() and (KIT / f"{nome}.ogg").exists():
        return KIT / f"{nome}.ogg"
    f = PASTA / f"{nome}.mp3"
    return f if f.exists() else None


def _passo(n):
    """Passo sintetizado (o kit não tem passos): calcanhar (baque grave) + ponta do pé 70 ms depois, sola macia.
    4 versões diferentes; o render ainda varia a altura. Gerado aqui, sem licença de terceiros."""
    rng = np.random.default_rng(100 + n)
    dur = int(0.22 * SR)
    t = np.arange(dur) / SR
    def toque(t0, grave, brilho, nivel):
        u = np.clip(t - t0, 0, None)
        env = np.where(t >= t0, np.exp(-u / 0.018), 0)
        ruido = rng.standard_normal(dur)
        ruido = np.convolve(ruido, np.ones(brilho) / brilho, mode="same")  # abafa (sola de sapato)
        corpo = np.sin(2 * np.pi * grave * u) * np.where(t >= t0, np.exp(-u / 0.03), 0)
        return nivel * (env * ruido * 0.6 + corpo)
    x = toque(0.004, 85 + 12 * n, 6 + n, 1.0) + toque(0.07 + 0.01 * n, 140 + 9 * n, 4, 0.45)
    x = x / (np.abs(x).max() or 1) * 10 ** (-17 / 20)
    return x.astype(np.float32)


def _ambiente(nome):
    """Som ambiente sintetizado (2026-12-27, modelo paisagem; o kit não tem mar/vento): 8 s com entrada e saída suaves,
    para emendar um no outro a cada 7 s. amb-mar (ondas que crescem e quebram), amb-vento, amb-fundo (debaixo d'água,
    grave + bolhas), amb-fogo (estalos). Gerado aqui, sem licença de terceiros."""
    tipo = nome.split("-", 1)[1]
    rng = np.random.default_rng(7 + len(tipo))
    n = int(8 * SR)
    t = np.arange(n) / SR
    ruido = rng.standard_normal(n).astype(np.float32)

    def passa_baixa(x, k):
        return np.convolve(x, np.ones(k) / k, mode="same")
    if tipo == "mar":
        grave = passa_baixa(passa_baixa(ruido, 30), 30)
        onda = (0.25 + 0.75 * np.sin(np.pi * ((t / 4.0) % 1)) ** 4)  # cresce e quebra a cada 4 s
        x = grave * onda * 3 + passa_baixa(ruido, 3) * onda ** 2 * 0.25
    elif tipo == "fundo":
        x = passa_baixa(passa_baixa(passa_baixa(ruido, 120), 120), 60) * 30
        for _ in range(14):  # bolhas: pios curtos que sobem
            t0 = rng.uniform(0.3, 7.5)
            u = np.clip(t - t0, 0, None)
            env = np.where(t >= t0, np.exp(-u / 0.03), 0)
            x += 0.15 * env * np.sin(2 * np.pi * (500 + 2500 * u) * u + rng.uniform(0, 6))
    elif tipo == "fogo":
        x = passa_baixa(ruido, 60) * 4
        for _ in range(90):
            i = int(rng.uniform(0, n - 400))
            x[i:i + 200] += rng.uniform(.2, 1) * np.exp(-np.arange(200) / 25) * rng.standard_normal(200)
    else:  # vento
        lento = np.interp(t, np.linspace(0, 8, 9), rng.uniform(0.3, 1.0, 9))
        x = passa_baixa(passa_baixa(ruido, 18), 18) * lento * 4
    fade = np.minimum(1, np.minimum(t / 0.6, (8 - t) / 0.6))
    x = x * fade
    x = x / (np.abs(x).max() or 1) * 10 ** (-24 / 20)
    return x.astype(np.float32)


def _som(nome):
    """(amostras, amostra que deve cair no momento da tela, faixa de taxa permitida)."""
    if nome.startswith("passo-") and nome not in _cache:
        _cache[nome] = (_passo(int(nome.split("-")[1])), int(0.004 * SR), [0.9, 1.12])
    if nome.startswith("amb-") and nome not in _cache:
        _cache[nome] = (_ambiente(nome), 0, [1, 1])
    if nome not in _cache:
        arq = _arquivo(nome)
        bruto = subprocess.run([config.ffmpeg(), "-v", "error", "-i", str(arq), "-f", "f32le",
                                "-ac", "1", "-ar", str(SR), "-"], capture_output=True, check=True).stdout
        x = np.frombuffer(bruto, dtype=np.float32).copy()
        info = kit().get(nome) if arq.parent == KIT else None
        if info:  # kit: nível próprio + ponto de sincronia medido
            x *= 10 ** ((AJUSTE_KIT + float(info.get("sob_voz") or 0)) / 20)
            _cache[nome] = (x, int(float(info["sync"]) * SR), info.get("taxa") or [1, 1])
        else:
            pico = float(np.abs(x).max()) or 1.0
            x *= 10 ** (PICO.get(nome, -20) / 20) / pico
            env = np.convolve(np.abs(x), np.ones(480) / 480, mode="same")
            _cache[nome] = (x, int(env.argmax()), [0.94, 1.06])  # pico do som = momento da imagem
    return _cache[nome]


MARCADOR = {"sublinhar": "writing-marker-draw", "circulo": "writing-marker-draw", "marca": "writing-marker-tick",
            "riscar": "writing-scribble"}


def pistas(dados):
    """Lista de (segundo em que o som deve cair, nome, ganho extra em dB). Cada efeito tem causa na tela.
    Relógio da cena: o tempo local 0 é o início da fusão (ini = t0 - 0,5); os "ev" são relativos ao t0."""
    cues, cont = [], {}

    def add(t, nome, ganho=0.0):
        cues.append((t, nome, ganho))

    def vez(chave, opcoes):  # alterna 2-3 versões do mesmo gesto
        n = cont.get(chave, 0)
        cont[chave] = n + 1
        return opcoes[n % len(opcoes)]

    for i, c in enumerate(dados["cenas"]):
        t0, ev, m, p = c["t0"], c.get("ev") or {}, c["modelo"], c.get("params") or {}
        off = FUSAO if i else 0
        ini = t0 - off
        dur = c["t1"] - c["t0"] + off

        def em(nome, local):  # evento da cena (ev, relativo ao t0) ou o padrão do modelo (tempo local)
            return t0 + ev[nome] if nome in ev else ini + local

        tr = c.get("trans")
        if tr == "whip":
            add(ini + 0.25, vez("whip", ["whoosh-medium-soft", "whoosh-fast-soft"]))
        elif tr == "zoom":
            add(ini + 0.3, "whoosh-slow-soft")
        elif tr == "circulo":
            add(ini + 0.2, "reverse-whoosh-short-soft", -2)
            add(ini + 0.45, "whoosh-fast-soft", -3)
        elif tr == "iris":
            add(ini + 0.5, "reverse-whoosh-short-soft")
        if c.get("climax"):
            add(t0 + 0.05, "riser-2s-soft", 2)
            add(t0 + 0.05, "boom-hit-medium", 4)
        if m == "pergunta":
            add(ini + 0.32, "pop-medium-in")
        elif m == "ano":
            add(ini + 0.1, "data-countup-medium", -2)
            add(ini + 1.3, "data-number-land")
        elif m == "icones":
            for j in range(len(p.get("itens") or [])):
                add(em(f"icone{j}", 0.3 + j * 0.7) + 0.05, f"tone-step-{min(j, 4) + 1}")
        elif m == "lista":
            for j in range(len(p.get("itens") or [])):
                add(em(f"item{j}", 0.5 + j), f"tone-step-{min(j, 4) + 1}")
        elif m == "tarefas":
            add(em("interromper", dur * 0.5), "pop-medium-in")
        elif m == "barras":
            for j in range(len(p.get("itens") or [])):
                add(em(f"barra{j}", 0.5 + j * 0.8) + 0.3, "data-bar-grow")
        elif m == "meta":
            add(ini + 0.3, "data-chart-reveal", -2)
            for j in range(len(p.get("linhas") or [])):
                add(em(f"resumo{j}", 1.5 + j * 2), "data-number-land", -2)
        elif m == "estudo":
            add(ini + 0.05, "props-page-turn")
        elif m == "abas":
            if "salvar" in ev:
                add(t0 + ev["salvar"] + 0.2, "whoosh-medium-soft")
                add(t0 + ev["salvar"] + 1.0, "notification-success-soft", -2)
        elif m == "frase":
            if p.get("marcador") and p.get("destaque"):
                add(em("destaque", 1) + 0.12, MARCADOR.get(p["marcador"], "writing-marker-draw"))
        elif m == "nuvem":
            tf = em("fugir", dur * 0.5)
            add(tf + 0.15, "whoosh-fast-soft")
            add(tf + 0.25, "pop-small-in")
            if "conta" in ev:
                add(t0 + ev["conta"], "notification-error-soft", -2)
        elif m == "futuro":
            if "estranho" in ev:
                add(t0 + ev["estranho"], "faller-1s-soft")
            if "perto" in ev:
                add(t0 + ev["perto"] + 0.2, "shimmer-medium-soft")
        elif m == "cerebro":
            if "fechar" in ev:
                add(t0 + ev["fechar"], "shimmer-short-soft")
        elif m == "cena_personagem":
            acao = p.get("acao") or "chegar"
            ent = p.get("entrada") or ("andar" if acao in ("chegar", "bandeja") else "parado")
            tc = em("chega", 0 if ent == "parado" else 1.6)
            if acao == "digitar":
                add(tc + 0.2, "keyboard-typing-steady-medium", -2)
            if p.get("balao") and "balao" in ev:
                add(t0 + ev["balao"] + 0.15, "pop-small-in")
            for j in range(len(p.get("icones") or [])):
                if f"icone{j}" in ev:
                    add(t0 + ev[f"icone{j}"] + 0.15, "pop-small-in", -2)
        elif m == "apresentacao":
            if "nome" in ev:
                add(t0 + ev["nome"] + 0.1, "pop-medium-in")
            if "canal" in ev:
                add(t0 + ev["canal"] + 0.25, "shimmer-medium-bright", -2)
        elif m == "encerramento":
            add(ini + 0.6, "shimmer-medium-soft")
        for s in c.get("sfx") or []:
            t = t0 + (ev[s["ev"]] if s.get("ev") in ev else float(s.get("t", 0)))
            add(t, s["som"], float(s.get("ganho", 0)))
    # sons ligados ao que a tela realmente fez (passos, salto, entrada/saída do quadro), gravados pelo palco.html
    for t, nome, ganho in dados.get("sons_tela") or []:
        add(float(t), nome, float(ganho))
    return cues


def montar(dados, destino, de=0.0, ate=None):
    ate = ate or dados["cenas"][-1]["t1"]
    buf = np.zeros(int((ate - de + 3) * SR), dtype=np.float32)
    ultimo, n = {}, 0
    for t, nome, ganho in sorted(pistas(dados)):
        if _arquivo(nome) is None:
            print(f"  aviso: efeito sonoro inexistente: {nome}")
            continue
        fam = nome.split("-")[0]
        if fam not in ("passo", "amb") and t - ultimo.get(fam, -9) < 0.5:  # dois sons iguais colados soam como erro
            continue
        ultimo[fam] = t
        x, pk, faixa = _som(nome)
        taxa = min(max(TAXAS[n % len(TAXAS)], faixa[0]), faixa[1])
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
