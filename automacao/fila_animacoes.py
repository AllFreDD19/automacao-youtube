"""Fila única das imagens das cenas animadas de vários projetos, com duas fontes grátis em paralelo.

Por que (teste de 2026-11-29): o Pollinations sem chave passou a aceitar 1 imagem a cada 45 s por IP (responde 402
"FREE_LIMIT") e entrega o modelo "sana" mesmo pedindo flux. Vários processos so_imagens em paralelo só se
atropelavam (cada um esperando e repetindo). Aqui:
- Pollinations: um pedido de cada vez, no ritmo que ele aceita (espera o "Retry after" que ele informa);
- AI Horde (rede comunitária, chave anônima): lotes de várias imagens de uma vez, em paralelo ao Pollinations.
As duas saídas passam pelo mesmo acabamento das animações (corte 16:9 + mapa de cores da paleta do vídeo).

Uso: python -m automacao.fila_animacoes projetos/a projetos/b ... [--sem-horde|--sem-pollinations]   (grava visuais/cena_XXX.jpg; não mexe no
roteiro.json: depois rode registrar.py, que marca as animações prontas)
"""
import io
import json
import math
import re
import sys
import threading
import time
import urllib.parse
from pathlib import Path

import requests
from PIL import Image

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from automacao import animacao, thumb_impacto  # noqa: E402

LOTE_HORDE = 8
NEG_ANIM = ("photo, photorealistic, text, letters, watermark, logo, signature, deformed, empty scene, blank, "
            "nudity, modern cars, skyscrapers")
_trava = threading.Lock()


def _acabamento(im, destino, paleta, corte=0.0):
    im = im.convert("RGB")
    im = im.crop((0, 0, im.width, int(im.height * (1 - corte))))
    r = max(animacao.LARGURA / im.width, animacao.ALTURA / im.height)
    im = im.resize((math.ceil(im.width * r), math.ceil(im.height * r)), Image.LANCZOS)
    x, y = (im.width - animacao.LARGURA) // 2, (im.height - animacao.ALTURA) // 2
    animacao.aplicar_paleta(im.crop((x, y, x + animacao.LARGURA, y + animacao.ALTURA)), paleta).save(destino,
                                                                                                      quality=93)


def _texto(prompt, paleta):
    return animacao.texto_prompt(prompt, paleta)


def _tarefas(pastas):
    fila = []
    for p in pastas:
        p = Path(p)
        r = json.loads((p / "roteiro.json").read_text(encoding="utf-8"))
        paleta = r.get("paleta_animacao") or "reflexao"
        (p / "visuais").mkdir(exist_ok=True)
        for c in r["cenas"]:
            d = p / "visuais" / f"cena_{c['id']:03d}.jpg"
            if c.get("visual") == "animacao" and not d.exists():
                fila.append({"destino": d, "prompt": c["prompt_animacao"], "semente": c["id"], "paleta": paleta,
                             "tentativas": 0})
    return fila


def _pegar(fila, n=1):
    with _trava:
        lote = fila[:n]
        del fila[:n]
    return lote


def _devolver(fila, t):
    t["tentativas"] += 1
    if t["tentativas"] < 4:
        with _trava:
            fila.append(t)
    else:
        print("  desisti:", t["destino"].name, flush=True)


def trabalhador_pollinations(fila, feitos):
    proximo = 0.0
    while True:
        lote = _pegar(fila)
        if not lote:
            return
        t = lote[0]
        if t["destino"].exists():  # outra fila (rodando junto) já fez esta
            continue
        espera = proximo - time.time()
        if espera > 0:
            time.sleep(espera)
        url = ("https://image.pollinations.ai/prompt/" + urllib.parse.quote(_texto(t["prompt"], t["paleta"]))
               + f"?width=1920&height=1080&nologo=true&model=flux&seed={t['semente']}")
        try:
            r = requests.get(url, timeout=240)
        except requests.RequestException:
            r = None
        proximo = time.time() + 46
        if r is not None and r.ok and r.headers.get("content-type", "").startswith("image/"):
            _acabamento(Image.open(io.BytesIO(r.content)), t["destino"], t["paleta"], corte=0.09)
            feitos.append(t["destino"])
            print(f"  pollinations ok: {t['destino'].parent.parent.name}/{t['destino'].name}", flush=True)
            continue
        if r is not None and r.status_code == 402:
            m = re.search(r"Retry after (\d+)", r.text)
            proximo = time.time() + (int(m.group(1)) + 2 if m else 46)
        _devolver(fila, t)


def trabalhador_horde(fila, feitos):
    while True:
        lote = [t for t in _pegar(fila, LOTE_HORDE) if not t["destino"].exists()]
        if not lote:
            if not fila:
                return
            continue
        neg_antigo = thumb_impacto.NEGATIVO
        thumb_impacto.NEGATIVO = NEG_ANIM  # o negativo padrão (das thumbs realistas) proíbe ilustração
        try:
            ims = thumb_impacto.ia_horde_lote([_texto(t["prompt"], t["paleta"]) for t in lote], largura=1344,
                                              altura=768, passos=25, limite_s=1500)
        finally:
            thumb_impacto.NEGATIVO = neg_antigo
        for t, im in zip(lote, ims):
            if im is not None and not t["destino"].exists():
                _acabamento(im, t["destino"], t["paleta"])
                feitos.append(t["destino"])
                print(f"  horde ok: {t['destino'].parent.parent.name}/{t['destino'].name}", flush=True)
            elif im is None:
                _devolver(fila, t)


def rodar(pastas, horde=True, pollinations=True):
    fila, feitos = _tarefas(pastas), []
    print(f"{len(fila)} animações na fila", flush=True)
    ts = [threading.Thread(target=trabalhador_pollinations, args=(fila, feitos))] if pollinations else []
    if horde:
        ts.append(threading.Thread(target=trabalhador_horde, args=(fila, feitos)))
    for t in ts:
        t.start()
    for t in ts:
        t.join()
    print(f"FIM: {len(feitos)} imagens", flush=True)


if __name__ == "__main__":
    args = [a for a in sys.argv[1:] if not a.startswith("--")]
    # --sem-pollinations: segunda fila rodando junto com outra (o Pollinations aceita 1 imagem a cada 45 s por IP)
    rodar(args, horde="--sem-horde" not in sys.argv, pollinations="--sem-pollinations" not in sys.argv)
