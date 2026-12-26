"""Cenas de motion graphics dentro do vídeo normal (Impérios, Le Disciple, coreano...): no lugar da animação antiga.

Pedido do dono (2026-12-22): "em todos os momentos que usaria a animação antiga dá para usar essa", junto com as
imagens reais. No roteiro.json, a cena ganha:
  "visual": "motion",
  "motion": {"modelo": "portas", "params": {...}, "ev": {"luz0": "vérité"}, "paleta": "deserto"}
"ev" usa trechos da própria fala da cena (o tempo vem de cena["tempos"], gravado pelo `alinhar`); número = segundos.
Paleta: a da cena, senão "paleta_motion" do roteiro, senão a do canal (ver PALETAS em palco.html).

Rodar DEPOIS do alinhar e ANTES do editar:
  python -m automacao.motion.cenas projetos/<pasta> [--so 12,13] [--janelas 2]
Grava visuais/cena_XXX_m.mp4 (sem áudio) e põe em visual_arquivo/visual_tipo="video". A legenda continua a do editar.
"""
import argparse
import json
import subprocess
import sys
import time
from multiprocessing import Pool
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
from automacao import config  # noqa: E402
from automacao.motion import render  # noqa: E402

PADRAO_CANAL = {"le-disciple": "noite_dourada", "imperios": "epico", "coreano": "coreano"}
SOBRA = 1.2  # segundos extras de imagem: pausa entre cenas + transição do editar


def _eventos(cena, ev):
    palavras = cena["narracao"].split()
    tempos = cena.get("tempos")
    if tempos and len(tempos) == len(palavras):
        lista = [{"w": w, "s": t[0], "e": t[1]} for w, t in zip(palavras, tempos)]
        base = tempos[0][0] - 0.05
    else:  # sem tempos reais: reparte a duração pelas palavras
        passo = cena["duracao"] / max(len(palavras), 1)
        lista = [{"w": w, "s": i * passo, "e": (i + 1) * passo} for i, w in enumerate(palavras)]
        base = 0.0
    out = {}
    for nome, trecho in (ev or {}).items():
        if isinstance(trecho, (int, float)):
            out[nome] = float(trecho)
        else:
            i, _ = render._achar(lista, trecho, 0)
            out[nome] = round(max(lista[i]["s"] - base, 0.0), 3)
    return out


def dados_da_cena(roteiro, cena, pasta):
    m = cena["motion"]
    dur = cena["duracao"] + SOBRA
    params = dict(m.get("params") or {})
    for chave in ("imagem", "mapa", "topo", "textura_dia", "textura_noite"):  # estilo documentário (2026-12-26)
        if params.get(chave) and not str(params[chave]).startswith(("http", "file:")):
            arq = (pasta / params[chave]).resolve()
            if chave in ("mapa", "topo") and "geo" not in params and arq.with_suffix(".json").exists():
                params["geo"] = json.loads(arq.with_suffix(".json").read_text(encoding="utf-8"))
            params[chave] = arq.as_uri()
    paleta = m.get("paleta") or roteiro.get("paleta_motion") or PADRAO_CANAL.get(roteiro.get("canal"), "noite_dourada")
    params["id"] = cena["id"]
    return {"paleta": paleta, "sem_fusao": True, "legendas": [],
            "cenas": [{"modelo": m["modelo"], "t0": 0.0, "t1": dur, "params": params, "ev": _eventos(cena, m.get("ev"))}]}, dur


def _gravar(tarefa):
    dados, dur, destino, assinatura = tarefa
    from playwright.sync_api import sync_playwright
    fps = 30
    ff = subprocess.Popen([config.ffmpeg(), "-y", "-v", "error", "-f", "image2pipe", "-framerate", str(fps), "-c:v", "mjpeg",
                           "-i", "-", "-c:v", "libx264", "-preset", "medium", "-crf", "19", "-pix_fmt", "yuv420p",
                           str(destino) + ".tmp.mp4"], stdin=subprocess.PIPE)
    with sync_playwright() as p:
        nav, pg = render._abrir(p, dados)
        for i in range(int(dur * fps)):
            pg.evaluate(f"quadro({i / fps})")
            ff.stdin.write(pg.screenshot(type="jpeg", quality=93))
        nav.close()
    ff.stdin.close()
    ff.wait()
    Path(str(destino) + ".tmp.mp4").replace(destino)
    destino.with_suffix(".json").write_text(assinatura, encoding="utf-8")  # só depois de gravar inteiro
    return destino.name


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("pasta")
    ap.add_argument("--so", help="só estas cenas (ex.: 3,7,12)")
    ap.add_argument("--janelas", type=int, default=2 if config.NO_WINDOWS else 3,
                    help="navegadores gravando ao mesmo tempo")
    a = ap.parse_args()
    pasta = Path(a.pasta)
    arq = pasta / "roteiro.json"
    roteiro = json.loads(arq.read_text(encoding="utf-8"))
    so = {int(x) for x in a.so.split(",")} if a.so else None
    (pasta / "visuais").mkdir(exist_ok=True)
    tarefas = []
    for cena in roteiro["cenas"]:
        if cena.get("visual") != "motion" or not cena.get("motion") or (so and cena["id"] not in so):
            continue
        if "duracao" not in cena:
            raise SystemExit("Rode antes a narração e o alinhar (falta 'duracao' nas cenas).")
        dados, dur = dados_da_cena(roteiro, cena, pasta)
        destino = pasta / "visuais" / f"cena_{cena['id']:03d}_m.mp4"
        assinatura = json.dumps(dados, sort_keys=True)
        marca = destino.with_suffix(".json")
        if not (destino.exists() and marca.exists() and marca.read_text(encoding="utf-8") == assinatura):
            tarefas.append((dados, dur, destino, assinatura))
        cena["visual_arquivo"] = str(destino.relative_to(pasta))
        cena["visual_tipo"] = "video"
        cena["visual_extra"] = None  # a animação já muda sozinha: sem 2o visual na metade das falas longas
    t = time.time()
    if tarefas:
        print(f"gravando {len(tarefas)} cena(s) de motion em {a.janelas} janela(s)...")
        with Pool(min(a.janelas, len(tarefas))) as pool:
            for nome in pool.imap_unordered(_gravar, tarefas):
                print("  ", nome, flush=True)
    arq.write_text(json.dumps(roteiro, ensure_ascii=False, indent=2), encoding="utf-8")
    print(f"pronto ({time.time() - t:.0f} s)")


if __name__ == "__main__":
    main()
