"""Fila única das imagens das cenas animadas de vários projetos, com duas fontes grátis em paralelo.

Por que (teste de 2026-11-29): o Pollinations sem chave passou a aceitar 1 imagem a cada 45 s por IP (responde 402
"FREE_LIMIT") e entrega o modelo "sana" mesmo pedindo flux. Vários processos so_imagens em paralelo só se
atropelavam (cada um esperando e repetindo). Aqui:
- Pollinations: um pedido de cada vez, no ritmo que ele aceita (espera o "Retry after" que ele informa);
- AI Horde (rede comunitária, chave anônima): lotes de várias imagens de uma vez, em paralelo ao Pollinations.
As duas saídas passam pelo mesmo acabamento das animações (corte 16:9 + mapa de cores da paleta do vídeo).

Uso: python -m automacao.fila_animacoes projetos/a projetos/b ... [--sem-horde|--sem-pollinations|--local]   (grava visuais/cena_XXX.jpg; não mexe no
roteiro.json: depois rode registrar.py, que marca as animações prontas)
"""
import io
import json
import math
import os
import re
import sys
import threading
import time
import urllib.parse
from pathlib import Path

import requests
from PIL import Image

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from automacao import animacao, config, thumb_impacto  # noqa: E402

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


def _aviso_pollinations(im):
    """O Pollinations às vezes devolve, com status 200, uma imagem cinza escrita "NSFW content detected..." (prompt
    inocente: "a mother holding a baby by a window", 2026-11-29). Nossas cenas sempre têm cor; o aviso, não."""
    import numpy as np
    a = np.asarray(im.convert("RGB").resize((96, 54))).astype(int)
    return (a.max(2) - a.min(2)).mean() < 6


# impressão (diferença horizontal 32x32) do aviso "NSFW content detected" depois do acabamento; achou 3 casos em 2026-11-29
_AVISO_HASH = int("000001040000004200000021008008100544031816a0ac241ab955a6191b77211dbb66a115994c240a45c130318a26c4366256ca746a748971bc6891725668902b4a4cd804a5932432aac86a71d11668de953a89da9aad09d89544484495112802cf2c5308d6ad4a1ad6994c1863a5881967a4880ed6924006d65141012920a2", 16)


def _parece_aviso(destino):
    import numpy as np
    a = np.asarray(Image.open(destino).convert("L").resize((33, 32))).astype(int)
    bits = int("".join("1" if x else "0" for x in (a[:, 1:] > a[:, :-1]).flatten()), 2)
    return bin(bits ^ _AVISO_HASH).count("1") < 120


def _texto(prompt, paleta, epoca=None):
    return animacao.texto_prompt(prompt, paleta, epoca)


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
                             "epoca": r.get("epoca"), "tentativas": 0})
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


# Sem chave: 1 imagem a cada 45 s por IP. Com a chave da conta grátis (credencial do ambiente para
# image.pollinations.ai, o proxy injeta), o limite é menor: POLLINATIONS_INTERVALO=6 (o 402 ainda faz esperar).
INTERVALO_POLLINATIONS = float(os.environ.get("POLLINATIONS_INTERVALO", "46"))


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
        url = ("https://image.pollinations.ai/prompt/" + urllib.parse.quote(_texto(t["prompt"], t["paleta"], t.get("epoca")))
               + f"?width=1920&height=1080&nologo=true&model=flux&seed={t['semente']}")
        try:
            r = requests.get(url, timeout=240)
        except requests.RequestException:
            r = None
        proximo = time.time() + INTERVALO_POLLINATIONS
        if r is not None and r.ok and r.headers.get("content-type", "").startswith("image/") and \
                _aviso_pollinations(Image.open(io.BytesIO(r.content))):
            print(f"  pollinations devolveu aviso no lugar da imagem: {t['destino'].name}", flush=True)
            t["tentativas"] = max(t["tentativas"], 2)  # deixa o Horde/local tentar; o Pollinations bloqueia de novo
            r = None
        if r is not None and r.ok and r.headers.get("content-type", "").startswith("image/"):
            _acabamento(Image.open(io.BytesIO(r.content)), t["destino"], t["paleta"], corte=0.09)
            if _parece_aviso(t["destino"]):
                t["destino"].unlink()
                print(f"  pollinations devolveu aviso no lugar da imagem: {t['destino'].name}", flush=True)
                t["tentativas"] = max(t["tentativas"], 2)
                _devolver(fila, t)
                continue
            feitos.append(t["destino"])
            print(f"  pollinations ok: {t['destino'].parent.parent.name}/{t['destino'].name}", flush=True)
            continue
        if r is not None and r.status_code == 402:
            m = re.search(r"Retry after (\d+)", r.text)
            proximo = time.time() + (int(m.group(1)) + 2 if m else max(46, INTERVALO_POLLINATIONS))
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
            ims = thumb_impacto.ia_horde_lote([_texto(t["prompt"], t["paleta"], t.get("epoca")) for t in lote], largura=1344,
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


_PIPE = None


# CFG 2,0 + prompt negativo (2026-12-22): menos galeões, torres, roupas modernas; ~50% mais lento. ANIM_CFG=1 volta ao antigo.
CFG_LOCAL = float(os.environ.get("ANIM_CFG", "2.0"))


def _pipe_local():
    """Gerador local no processador (teste de 2026-11-29): DreamShaper 8 (UNet) sobre o SD 1.5 + LCM-LoRA, 5 passos,
    768x432, ~27 s por imagem com o processador livre (4 núcleos). Licenças OpenRAIL (uso comercial permitido).
    Modelos baixados sozinhos para modelos_ia/hf (~4 GB). Não rodar junto com Whisper/edição (memória)."""
    global _PIPE
    if _PIPE is None:
        import os
        os.environ.setdefault("HF_HOME", str(Path(__file__).resolve().parents[1] / "modelos_ia" / "hf"))
        import torch
        from diffusers import LCMScheduler, StableDiffusionPipeline, UNet2DConditionModel
        torch.set_num_threads(config.NUCLEOS)
        unet = UNet2DConditionModel.from_pretrained("Lykon/dreamshaper-8", subfolder="unet", variant="fp16",
                                                    torch_dtype=torch.float32)
        _PIPE = StableDiffusionPipeline.from_pretrained("stable-diffusion-v1-5/stable-diffusion-v1-5", unet=unet,
                                                        variant="fp16", torch_dtype=torch.float32,
                                                        safety_checker=None, requires_safety_checker=False)
        _PIPE.scheduler = LCMScheduler.from_config(_PIPE.scheduler.config)
        _PIPE.load_lora_weights("latent-consistency/lcm-lora-sdv1-5")
        _PIPE.fuse_lora()
        _PIPE.set_progress_bar_config(disable=True)
    return _PIPE


def trabalhador_local(fila, feitos):
    import torch
    pipe = _pipe_local()
    while True:
        lote = _pegar(fila)
        if not lote:
            return
        t = lote[0]
        if t["destino"].exists():
            continue
        try:
            im = pipe(_texto(t["prompt"], t["paleta"], t.get("epoca")), num_inference_steps=5, guidance_scale=CFG_LOCAL,
                      negative_prompt=animacao.texto_negativo(t.get("epoca")) if CFG_LOCAL > 1 else None, width=768,
                      height=432, generator=torch.Generator().manual_seed(t["semente"])).images[0]
        except Exception as e:  # noqa: BLE001
            print("  local falhou:", e, flush=True)
            _devolver(fila, t)
            continue
        im = im.crop((0, 8, im.width, im.height - 8))  # tira a faixa escura que às vezes vem na borda
        _acabamento(im, t["destino"], t["paleta"])
        feitos.append(t["destino"])
        print(f"  local ok: {t['destino'].parent.parent.name}/{t['destino'].name}", flush=True)


def rodar(pastas, horde=True, pollinations=True, local=False):
    fila, feitos = _tarefas(pastas), []
    print(f"{len(fila)} animações na fila", flush=True)
    ts = [threading.Thread(target=trabalhador_pollinations, args=(fila, feitos))] if pollinations else []
    if horde:
        ts.append(threading.Thread(target=trabalhador_horde, args=(fila, feitos)))
    if local:
        ts.append(threading.Thread(target=trabalhador_local, args=(fila, feitos)))
    for t in ts:
        t.start()
    for t in ts:
        t.join()
    print(f"FIM: {len(feitos)} imagens", flush=True)


if __name__ == "__main__":
    args = [a for a in sys.argv[1:] if not a.startswith("--")]
    # --sem-pollinations: segunda fila rodando junto com outra (o Pollinations aceita 1 imagem a cada 45 s por IP)
    rodar(args, horde="--sem-horde" not in sys.argv, pollinations="--sem-pollinations" not in sys.argv,
          local="--local" in sys.argv)
