"""Reserva de imagens quando o Wikimedia está limitando (429), todas grátis e sem chave, testadas na nuvem em 2026-11-28:
Cleveland Museum of Art e Metropolitan Museum (CC0: pinturas, esculturas, objetos antigos), Wellcome Collection
(domínio público/CC BY: gravuras, mapas, história, medicina, arte) e Library of Congress (fotos e gravuras históricas;
só itens com "No known restrictions").

2026-12-05: + Rijksmuseum (Linked Art, sem chave).
2026-12-02: + Art Institute of Chicago (CC0, cabeçalho AIC-User-Agent) e SMK, Statens Museum for Kunst (domínio público).
Modo ACERVO (preferir: o 1o resultado erra muito): junta vários candidatos de TODAS as fontes numa folha numerada,
e depois se escolhe pelo número, como no fotos_reais:
  python -m automacao.museus acervo <pasta> "Ishtar Gate" "Babylon lion relief" --max=4
  python -m automacao.museus usar <pasta> '{"12": 3, "40": 7}'      (grava visuais/cena_XXX_m.jpg e o crédito)

Uso antigo:  python -m automacao.museus <pasta_projeto> '{"12": "Diogenes", "40": "Inca khipu"}' saida.json
Para cada cena, baixa a 1a obra de domínio público com imagem e grava visuais/cena_XXX_m.jpg (1920x1080, a obra
inteira sobre um fundo desfocado dela mesma). saida.json = {cena: crédito}. Revisar a folha antes de usar.
"""
import io
import json
import os
import sys
import time
from pathlib import Path

import requests
from PIL import Image, ImageFilter

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from automacao import config  # noqa: E402

H = {"User-Agent": config.USER_AGENT}
HD = {"User-Agent": config.USER_AGENT, "AIC-User-Agent": config.USER_AGENT}  # download (o AIC exige o 2o)
MET = "https://collectionapi.metmuseum.org/public/collection/v1.1"
MET_OBJ = "https://collectionapi.metmuseum.org/public/collection/v1"
CMA = "https://openaccess-api.clevelandart.org/api/artworks/"


def _met_varios(q, n=4):
    """Met: a busca saiu da v1 em 2026-10-01 (agora v1.1, paginada); os objetos continuam na v1."""
    r = requests.get(f"{MET}/search", params={"q": q, "hasImages": "true", "limit": n * 4}, headers=H, timeout=60)
    out = []
    for oid in (r.json().get("objectIDs") or []):
        o = requests.get(f"{MET_OBJ}/objects/{oid}", headers=H, timeout=60).json()
        img = o.get("primaryImageSmall") or o.get("primaryImage")
        if o.get("isPublicDomain") and img:
            out.append((img, {"arquivo": o.get("title", "")[:90], "autor": o.get("artistDisplayName") or "Unknown",
                              "licenca": "CC0 (The Metropolitan Museum of Art)", "url": o.get("objectURL", "")}))
            if len(out) >= n:
                break
        time.sleep(0.3)
    return out


def _met(q, maximo=8):
    lista = _met_varios(q, 1)
    return lista[0] if lista else (None, None)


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


def _aic(q, n=4):
    hd = dict(H, **{"AIC-User-Agent": config.USER_AGENT})  # a API pede este cabeçalho (sem ele, 403)
    r = requests.get("https://api.artic.edu/api/v1/artworks/search", headers=hd, timeout=60,
                     params={"q": q, "limit": 12, "fields": "id,title,image_id,is_public_domain,artist_display"})
    out = []
    for a in r.json().get("data", []):
        if a.get("is_public_domain") and a.get("image_id"):
            out.append((f"https://www.artic.edu/iiif/2/{a['image_id']}/full/843,/0/default.jpg",
                        {"arquivo": (a.get("title") or "")[:90], "autor": (a.get("artist_display") or "Unknown").split("\n")[0],
                         "licenca": "CC0 (Art Institute of Chicago)", "url": f"https://www.artic.edu/artworks/{a['id']}"}))
        if len(out) >= n:
            break
    return out


def _smk(q, n=4):
    r = requests.get("https://api.smk.dk/api/v1/art/search/", headers=H, timeout=60,
                     params={"keys": q, "rows": 12, "filters": "[public_domain:true],[has_image:true]"})
    out = []
    for a in r.json().get("items", []):
        img = a.get("image_thumbnail")
        if img:
            img = img.replace("!1024,", "!1920,")
            titulo = ((a.get("titles") or [{}])[0]).get("title", "")
            autor = ((a.get("production") or [{}])[0]).get("creator", "Unknown")
            out.append((img, {"arquivo": titulo[:90], "autor": autor, "licenca": "Public Domain (SMK, Statens Museum for Kunst)",
                              "url": "https://open.smk.dk/artwork/image/" + a.get("object_number", "")}))
        if len(out) >= n:
            break
    return out


def _rijks(q, n=4):
    """Rijksmuseum (2026-12-05): API Linked Art sem chave. A busca devolve ids; cada obra é outro pedido (JSON-LD),
    com a imagem num servidor IIIF (micr.io). Obras com imagem disponível são de domínio público (dados abertos CC0)."""
    r = requests.get("https://data.rijksmuseum.nl/search/collection", headers=H, timeout=60,
                     params={"description": q, "imageAvailable": "true"})
    if not r.json().get("orderedItems"):
        r = requests.get("https://data.rijksmuseum.nl/search/collection", headers=H, timeout=60,
                         params={"title": q, "imageAvailable": "true"})
    out = []
    for item in r.json().get("orderedItems", [])[:n * 2]:
        try:
            o = requests.get(item["id"], headers=dict(H, Accept="application/ld+json"), timeout=60).json()
        except (requests.RequestException, ValueError):
            continue
        img = None
        for s_ in o.get("subject_of", []) or []:
            for d in s_.get("digitally_carried_by", []) or []:
                for a in d.get("access_point", []) or []:
                    if "iiif" in a.get("id", ""):
                        img = a["id"].replace("/full/max/", "/full/1600,/")
        if not img:
            continue
        nomes = [i.get("content", "") for i in o.get("identified_by", []) if i.get("type") == "Name"]
        titulo = next((x for x in nomes if x), "Rijksmuseum")
        out.append((img, {"arquivo": titulo[:90], "autor": "Rijksmuseum", "licenca": "Public Domain (Rijksmuseum, CC0)",
                          "url": item["id"]}))
        if len(out) >= n:
            break
        time.sleep(0.3)
    return out


def _lista(fonte, q, n):
    """Adapta as fontes antigas (devolvem 1) e as novas (devolvem lista)."""
    if fonte in (_aic, _smk, _rijks):
        return fonte(q, n)
    url, cred = fonte(q)
    return [(url, cred)] if url else []


def _cma_varios(q, n=4):
    r = requests.get(CMA, params={"q": q, "has_image": 1, "cc0": 1, "limit": n}, headers=H, timeout=60)
    out = []
    for a in r.json().get("data", []):
        img = ((a.get("images") or {}).get("web") or (a.get("images") or {}).get("print") or {}).get("url")
        if img:
            autor = ", ".join(c.get("description", "").split("(")[0].strip() for c in a.get("creators", [])) or "Unknown"
            out.append((img, {"arquivo": a.get("title", "")[:90], "autor": autor,
                              "licenca": "CC0 (Cleveland Museum of Art)", "url": a.get("url", "")}))
    return out


def acervo(pasta, termos, maximo=4):
    """Candidatos de todas as fontes (CMA, AIC, SMK, Met, Wellcome, LoC) numa folha numerada para escolher."""
    pasta = Path(pasta); (pasta / "museus_acervo").mkdir(exist_ok=True)
    arq = pasta / "museus_acervo.json"
    itens = json.loads(arq.read_text(encoding="utf-8")) if arq.exists() else []
    vistos = {it["img"] for it in itens}
    for q in termos:
        achados = 0
        for nome, fonte in (("cma", _cma_varios), ("aic", _aic), ("smk", _smk), ("rijks", _rijks), ("met", _met_varios), ("wellcome", _wellcome), ("loc", _loc)):
            if nome in os.environ.get("MUSEUS_SEM", "").split(","):  # fonte fora do ar (ex.: MUSEUS_SEM=smk)
                continue
            try:
                cands = fonte(q, maximo) if fonte in (_cma_varios, _aic, _smk, _rijks, _met_varios) else _lista(fonte, q, 1)
            except (requests.RequestException, ValueError, KeyError) as e:
                print(f"  {nome}: falhou ({str(e)[:60]})", flush=True)
                continue
            for url, cred in cands:
                if url in vistos:
                    continue
                try:
                    im = Image.open(io.BytesIO(requests.get(url, headers=HD, timeout=120).content)).convert("RGB")
                except Exception:  # noqa: BLE001
                    continue
                n = len(itens) + 1
                im.thumbnail((1280, 1280)); im.save(pasta / "museus_acervo" / f"{n:03d}.jpg", quality=88)
                vistos.add(url); itens.append({"n": n, "img": url, "termo": q, "fonte": nome, **cred}); achados += 1
                arq.write_text(json.dumps(itens, ensure_ascii=False, indent=1), encoding="utf-8")
        print(f"{q}: {achados} obras", flush=True)
    _folha(pasta, itens)
    print(f"{len(itens)} obras no acervo de museus de {pasta.name}")


def _folha(pasta, itens, por=24):
    from PIL import ImageDraw, ImageFont
    try:
        fonte = ImageFont.truetype(str(Path(__file__).resolve().parents[1] / "fontes" / "Anton-Regular.ttf"), 26)
    except OSError:
        fonte = ImageFont.load_default()
    for k in range(0, len(itens), por):
        grupo = itens[k:k + por]
        folha = Image.new("RGB", (6 * 320, ((len(grupo) + 5) // 6) * 220), (20, 20, 20))
        d = ImageDraw.Draw(folha)
        for i, it in enumerate(grupo):
            x, y = (i % 6) * 320, (i // 6) * 220
            im = Image.open(pasta / "museus_acervo" / f"{it['n']:03d}.jpg"); im.thumbnail((316, 180))
            folha.paste(im, (x + 2 + (316 - im.width) // 2, y + 2))
            d.text((x + 6, y + 4), str(it["n"]), fill=(255, 230, 0), font=fonte, stroke_width=2, stroke_fill=(0, 0, 0))
            d.text((x + 4, y + 186), f"{it['fonte']}: {it['arquivo'][:34]}", fill=(230, 230, 230))
        destino = pasta / f"museus_folha_{k // por + 1}.jpg"; folha.save(destino, quality=88); print("folha:", destino)


def usar(pasta, escolhas, de=None):
    """de: outra pasta com o acervo (ex.: projetos/coreano-acervo-arte, os acervos fixos do canal coreano)."""
    pasta = Path(pasta)
    itens = {it["n"]: it for it in json.loads((Path(de or pasta) / "museus_acervo.json").read_text(encoding="utf-8"))}
    rot = json.loads((pasta / "roteiro.json").read_text(encoding="utf-8"))
    cenas = {str(c["id"]): c for c in rot["cenas"]}
    (pasta / "visuais").mkdir(exist_ok=True)
    for cena, n in escolhas.items():
        it, c = itens[int(n)], cenas[str(cena)]
        destino = pasta / "visuais" / f"cena_{int(cena):03d}_m.jpg"
        try:
            preparar(requests.get(it["img"], headers=HD, timeout=120).content, destino)
        except Exception as e:  # noqa: BLE001
            print(cena, "falhou:", e); continue
        for k in ("prompt_animacao", "efeito", "paleta", "busca_wiki", "busca_stock", "busca_segura"):
            c.pop(k, None)
        c.update(visual="stock", visual_arquivo=f"visuais/cena_{int(cena):03d}_m.jpg", visual_tipo="imagem",
                 credito={k: it[k] for k in ("arquivo", "autor", "licenca", "url")})
        print(cena, "<-", n, it["arquivo"])
    (pasta / "roteiro.json").write_text(json.dumps(rot, ensure_ascii=False, indent=1), encoding="utf-8")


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
        for fonte in (_cma, _aic, _smk, _met, _wellcome, _loc):
            try:
                l = _lista(fonte, q, 1)
                url, cred = l[0] if l else (None, None)
            except (requests.RequestException, ValueError, KeyError):
                url = None
            if url:
                break
        if not url:
            print(cena, "sem resultado:", q, flush=True)
            continue
        try:
            dados = requests.get(url, headers=HD, timeout=120).content
            (Path(pasta) / "visuais").mkdir(exist_ok=True)  # projeto novo ainda sem a pasta (2026-11-29)
            preparar(dados, Path(pasta) / "visuais" / f"cena_{int(cena):03d}_m.jpg")
            res[cena] = cred
            print(cena, cred["arquivo"], "|", cred["licenca"], flush=True)
        except Exception as e:  # noqa: BLE001
            print(cena, "erro:", e, flush=True)
    return res


if __name__ == "__main__":
    if sys.argv[1] == "acervo":
        termos = [t for t in sys.argv[3:] if not t.startswith("--max=")]
        acervo(sys.argv[2], termos, next((int(t[6:]) for t in sys.argv[3:] if t.startswith("--max=")), 4))
        sys.exit()
    if sys.argv[1] == "usar":
        usar(sys.argv[2], json.loads(sys.argv[3]), next((a[5:] for a in sys.argv[4:] if a.startswith("--de=")), None)); sys.exit()
    pasta, pedidos, saida = sys.argv[1], json.loads(sys.argv[2]), sys.argv[3]
    json.dump(buscar(pasta, pedidos), open(saida, "w"), ensure_ascii=False)
    print("FIM")
