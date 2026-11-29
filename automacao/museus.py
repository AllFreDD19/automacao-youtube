"""Reserva de imagens quando o Wikimedia está limitando (429), todas grátis e sem chave, testadas na nuvem em 2026-11-28:
Cleveland Museum of Art e Metropolitan Museum (CC0: pinturas, esculturas, objetos antigos), Wellcome Collection
(domínio público/CC BY: gravuras, mapas, história, medicina, arte) e Library of Congress (fotos e gravuras históricas;
só itens com "No known restrictions").

Uso:  python -m automacao.museus <pasta_projeto> '{"12": "Diogenes", "40": "Inca khipu"}' saida.json
Para cada cena, baixa a 1a obra de domínio público com imagem e grava visuais/cena_XXX_m.jpg (1920x1080, a obra
inteira sobre um fundo desfocado dela mesma). saida.json = {cena: crédito}. Revisar a folha antes de usar.
"""
import io
import json
import sys
import time
from pathlib import Path

import requests
from PIL import Image, ImageFilter

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from automacao import config  # noqa: E402

H = {"User-Agent": config.USER_AGENT}
MET = "https://collectionapi.metmuseum.org/public/collection/v1.1"
CMA = "https://openaccess-api.clevelandart.org/api/artworks/"


def _met(q, maximo=8):
    r = requests.get(f"{MET}/search", params={"q": q, "hasImages": "true"}, headers=H, timeout=60)
    for oid in (r.json().get("objectIDs") or [])[:maximo]:
        o = requests.get(f"{MET}/objects/{oid}", headers=H, timeout=60).json()
        if o.get("isPublicDomain") and o.get("primaryImage"):
            return o["primaryImage"], {"arquivo": o.get("title", "")[:90], "autor": o.get("artistDisplayName") or "Unknown",
                                       "licenca": "CC0 (The Metropolitan Museum of Art)", "url": o.get("objectURL", "")}
        time.sleep(0.5)
    return None, None


def _cma(q):
    r = requests.get(CMA, params={"q": q, "has_image": 1, "cc0": 1, "limit": 5}, headers=H, timeout=60)
    for a in r.json().get("data", []):
        img = ((a.get("images") or {}).get("print") or (a.get("images") or {}).get("web") or {}).get("url")
        if img:
            autor = ", ".join(c.get("description", "").split("(")[0].strip() for c in a.get("creators", [])) or "Unknown"
            return img, {"arquivo": a.get("title", "")[:90], "autor": autor,
                         "licenca": "CC0 (Cleveland Museum of Art)", "url": a.get("url", "")}
    return None, None


def _wellcome(q):
    r = requests.get("https://api.wellcomecollection.org/catalogue/v2/images", params={"query": q, "pageSize": 10},
                     headers=H, timeout=60)
    for im in r.json().get("results", []):
        loc = (im.get("locations") or [{}])[0]
        lic = (loc.get("license") or {}).get("id", "")
        if lic in ("pdm", "cc-0", "cc-by") and loc.get("url", "").endswith("/info.json"):
            url = loc["url"].replace("/info.json", "/full/!1920,1920/0/default.jpg")
            titulo = (im.get("source") or {}).get("title", "")
            return url, {"arquivo": titulo[:90], "autor": "Wellcome Collection",
                         "licenca": (loc.get("license") or {}).get("label", lic), "url": "https://wellcomecollection.org/works/" + (im.get("source") or {}).get("id", "")}
    return None, None


def _loc(q):
    r = requests.get("https://www.loc.gov/photos/", params={"q": q, "fo": "json", "c": 8}, headers=H, timeout=60)
    for x in r.json().get("results", []):
        try:
            it = requests.get(x["url"], params={"fo": "json"}, headers=H, timeout=60).json().get("item", {})
        except (requests.RequestException, ValueError, KeyError):
            continue
        direitos = " ".join(it.get("rights_advisory") or [])
        imgs = [u for u in (it.get("image_url") or []) if u.startswith("http")]
        if "No known restrictions" in direitos and imgs:
            return imgs[-1].split("#")[0], {"arquivo": (it.get("title") or "")[:90],
                                            "autor": ", ".join(it.get("contributor_names") or []) or "Library of Congress",
                                            "licenca": "No known restrictions (Library of Congress)", "url": x["url"]}
        time.sleep(1)
    return None, None


def preparar(conteudo, destino):
    im = Image.open(io.BytesIO(conteudo)).convert("RGB")
    fundo = im.resize((1920, 1080)).filter(ImageFilter.GaussianBlur(40)).point(lambda v: int(v * 0.45))
    im.thumbnail((1920, 1080))
    if im.height < 1080 and im.width < 1920:  # obra pequena: amplia até caber
        f = min(1920 / im.width, 1080 / im.height)
        im = im.resize((int(im.width * f), int(im.height * f)), Image.LANCZOS)
    fundo.paste(im, ((1920 - im.width) // 2, (1080 - im.height) // 2))
    fundo.save(destino, quality=92)


def buscar(pasta, pedidos):
    res = {}
    for cena, q in pedidos.items():
        url, cred = None, None
        for fonte in (_cma, _met, _wellcome, _loc):
            try:
                url, cred = fonte(q)
            except (requests.RequestException, ValueError):
                url = None
            if url:
                break
        if not url:
            print(cena, "sem resultado:", q, flush=True)
            continue
        try:
            dados = requests.get(url, headers=H, timeout=120).content
            (Path(pasta) / "visuais").mkdir(exist_ok=True)  # projeto novo ainda sem a pasta (2026-11-29)
            preparar(dados, Path(pasta) / "visuais" / f"cena_{int(cena):03d}_m.jpg")
            res[cena] = cred
            print(cena, cred["arquivo"], "|", cred["licenca"], flush=True)
        except Exception as e:  # noqa: BLE001
            print(cena, "erro:", e, flush=True)
    return res


if __name__ == "__main__":
    pasta, pedidos, saida = sys.argv[1], json.loads(sys.argv[2]), sys.argv[3]
    json.dump(buscar(pasta, pedidos), open(saida, "w"), ensure_ascii=False)
    print("FIM")
