"""Acervo de FOTOS REAIS por tema, para pôr mais imagem verdadeira nos vídeos (sobretudo de atualidades).

Fontes, todas grátis, sem chave e testadas na nuvem em 2026-11-29:
- Wikimedia Commons por CATEGORIA ("Category:2026 Iran war") ou por busca. Para fatos recentes é a melhor fonte:
  fotos do governo dos EUA (domínio público), de agências com licença CC BY (Tasnim, Mehr, Fars, kremlin.ru,
  president.gov.ua) e de fotógrafos. A categoria traz só o que é do assunto (a busca por palavra traz homônimos).
- Flickr pelo Openverse (U.S. Department of Defense, DVIDSHUB, U.S. Naval Forces Central, President of Ukraine...):
  o índice do Openverse está parado em ~2023-2024, então serve para contexto (navios, lugares, líderes), não para o
  fato do mês.
- NASA (images-api): satélite, órbita, Terra vista de cima.

Uso:
  python -m automacao.fotos_reais acervo <pasta> "Category:2026 Iran war" "Strait of Hormuz" ...
      baixa miniaturas para <pasta>/acervo/ e monta folhas numeradas (acervo_folha_1.jpg, ...). Termo começando
      com "Category:" lista a categoria (e as subcategorias diretas); "nasa:termo" busca na NASA; "flickr:termo" só no
      Openverse (Flickr e outros, sem o Commons); o resto busca no
      Commons e no Flickr/Openverse. --max=N limita as fotos por termo (padrão 60). Na nuvem o Commons manda
      uma rajada e depois pede 600 s de espera (a ferramenta espera): rodar em segundo plano logo depois do roteiro.
      No Windows não há esse limite.
  python -m automacao.fotos_reais usar <pasta> '{"12": 3, "40": 17}'
      baixa a foto nº 3 do acervo para a cena 12 (visuais/cena_012_r.jpg, 1920x1080) e grava o crédito no roteiro.

Sempre abrir as folhas antes de escolher: pessoa real só em foto real dela, e nada de foto de outro assunto.
"""
import io
import json
import os
import re
import sys
import time
from pathlib import Path

import requests
from PIL import Image, ImageDraw, ImageFilter, ImageFont

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from automacao import config, visuais  # noqa: E402

H = {"User-Agent": config.USER_AGENT}
OPENVERSE = "https://api.openverse.org/v1/images/"
NASA = "https://images-api.nasa.gov/search"
POR_FOLHA = 30
# Em 2026-11-29 a nuvem levou 429 de 600 s em quase toda foto do Commons depois da primeira rajada (6 fotos em 40 min):
# depois de ESPERAS_COMMONS esperas, desiste do Commons nesta rodada e segue com as outras fontes
ESPERAS_COMMONS = 2
_commons_bloqueado = [0]


def _limpa(s):
    return re.sub(r"<[^>]+>", "", s or "").strip()


def _commons(**params):
    """Chamada à API do Commons respeitando o Retry-After (a nuvem leva 429 de ~15-40 s)."""
    for _ in range(8):
        r = requests.get(visuais.WIKI_API, headers=H, timeout=60, params={"action": "query", "format": "json", **params})
        if r.status_code == 200 and r.text.startswith("{"):
            return r.json()
        time.sleep(int(r.headers.get("Retry-After") or 30) + 2)
    return {}


def _infos_commons(titulos):
    saida = []
    for i in range(0, len(titulos), 50):
        j = _commons(titles="|".join(titulos[i:i + 50]), prop="imageinfo", iiprop="url|size|extmetadata",
                     iiurlwidth=1920)
        for p in j.get("query", {}).get("pages", {}).values():
            info = (p.get("imageinfo") or [{}])[0]
            meta = info.get("extmetadata", {})
            licenca = _limpa(meta.get("LicenseShortName", {}).get("value"))
            # largura mínima: 700 px; COMMONS_MIN_LARGURA baixa o limite para um retrato que só existe pequeno
            # (Hemedti tem 656 px; antes era descartado em silêncio como "sem licença livre")
            if info.get("width", 0) < int(os.environ.get("COMMONS_MIN_LARGURA", 700)) or not visuais.WIKI_LICENCAS.search(licenca):
                continue
            url = info.get("thumburl") or info.get("url")
            # Na nuvem o upload.wikimedia.org libera uma rajada de fotos e depois bloqueia 600 s: em vez de baixar
            # miniatura e depois a foto, o acervo já baixa a de 1280 px, que serve para a folha e para o vídeo
            saida.append({"fonte": "commons", "url": url, "preview": re.sub(r"/1920px-", "/1280px-", url),
                          "titulo": p["title"].removeprefix("File:"),
                          "credito": {"arquivo": p["title"].removeprefix("File:"),
                                      "autor": _limpa(meta.get("Artist", {}).get("value"))[:80] or "desconhecido",
                                      "licenca": licenca, "url": info.get("descriptionurl", "")}})
    return saida


def _categoria(cat, profundidade=1):
    titulos, subcats, cont = [], [], {}
    while True:
        j = _commons(list="categorymembers", cmtitle=cat, cmtype="file|subcat", cmlimit=200, **cont)
        for m in j.get("query", {}).get("categorymembers", []):
            if m["ns"] == 14:
                subcats.append(m["title"])
            elif m["title"].lower().endswith((".jpg", ".jpeg", ".png", ".webp", ".tif", ".tiff")):
                titulos.append(m["title"])
        if "continue" not in j or len(titulos) > 400:
            break
        cont = j["continue"]
    if profundidade > 0:
        for s in subcats[:25]:
            titulos += [t for t in _categoria_titulos(s) if t not in titulos]
    return titulos


def _categoria_titulos(cat):
    j = _commons(list="categorymembers", cmtitle=cat, cmtype="file", cmlimit=60)
    return [m["title"] for m in j.get("query", {}).get("categorymembers", [])
            if m["title"].lower().endswith((".jpg", ".jpeg", ".png", ".webp", ".tif", ".tiff"))]


def _busca_commons(termo, n=40):
    j = _commons(list="search", srsearch=f"{termo} filetype:bitmap", srnamespace=6, srlimit=n)
    return [x["title"] for x in j.get("query", {}).get("search", [])]


_OPENVERSE_ESGOTADO = False  # cota diária anônima acabou (Retry-After de horas): parar de pedir nesta execução


def _openverse(termo, n=20):  # anônimo: no máximo 20 por página
    global _OPENVERSE_ESGOTADO
    hits = []
    if _OPENVERSE_ESGOTADO:
        return []
    for tentativa in range(4):  # 429 vinha como "0 fotos": esperar o Retry-After e repetir
        try:
            r = requests.get(OPENVERSE, headers=H, timeout=60, params={
                "q": termo, "license": "pdm,cc0,by,by-sa", "page_size": n, "mature": "false"})
        except requests.RequestException:
            time.sleep(10 * (tentativa + 1))
            continue
        if r.status_code == 429 or r.status_code >= 500:
            espera = r.headers.get("Retry-After")
            espera = int(espera) if espera and espera.isdigit() else 30 * (tentativa + 1)
            if espera > 900:
                _OPENVERSE_ESGOTADO = True
                print(f"  openverse: cota anônima do dia esgotada (volta em ~{espera // 3600} h); "
                      "use museus/Commons até lá", flush=True)
                return []
            print(f"  openverse {r.status_code}: esperando {espera} s", flush=True)
            time.sleep(min(espera, 300))
            continue
        try:
            hits = r.json().get("results", []) if r.status_code == 200 else []
        except ValueError:
            hits = []
        break
    saida = []
    for x in hits:
        if (x.get("width") or 0) < 700:
            continue
        saida.append({"fonte": "openverse", "url": x["url"], "preview": x.get("thumbnail") or x["url"],
                      "titulo": x.get("title") or "",
                      "credito": {"arquivo": (x.get("title") or "")[:90], "autor": x.get("creator") or "desconhecido",
                                  "licenca": f"{x['license'].upper()} {x.get('license_version') or ''}".strip()
                                  .replace("PDM", "Public Domain Mark").replace("CC0", "CC0") if x["license"] in
                                  ("pdm", "cc0") else f"CC {x['license'].upper()} {x.get('license_version') or ''}".strip(),
                                  "url": x.get("foreign_landing_url", "")}})
    return saida


def _nasa(termo, n=30):
    try:
        j = requests.get(NASA, headers=H, timeout=60, params={"q": termo, "media_type": "image"}).json()
    except (requests.RequestException, ValueError):
        return []
    saida = []
    for it in j.get("collection", {}).get("items", [])[:n]:
        d = (it.get("data") or [{}])[0]
        prev = next((l["href"] for l in it.get("links", []) if l.get("rel") == "preview"), None)
        if not prev:
            continue
        saida.append({"fonte": "nasa", "url": prev.replace("~thumb", "~large"), "preview": prev,
                      "titulo": d.get("title", ""),
                      "credito": {"arquivo": d.get("title", "")[:90], "autor": d.get("center") or "NASA",
                                  "licenca": "Public domain (NASA)",
                                  "url": f"https://images.nasa.gov/details/{d.get('nasa_id', '')}"}})
    return saida


def _unsplash(termo, n=20):
    """Unsplash (limite da chave demo: 50 pedidos/hora; licença Unsplash: uso comercial grátis, sem atribuição obrigatória; o crédito vai assim mesmo).
    Na nuvem a chave é um segredo do ambiente (o proxy injeta no cabeçalho); no Windows vem do .env."""
    chave = os.environ.get("UNSPLASH_ACCESS_KEY") or "proxy-injected"
    cab = {**H, "Authorization": f"Client-ID {chave}"}
    try:
        j = requests.get("https://api.unsplash.com/search/photos", headers=cab, timeout=60,
                         params={"query": termo, "per_page": min(n, 30), "orientation": "landscape"}).json()
    except (requests.RequestException, ValueError):
        return []
    saida = []
    for f in j.get("results", []):
        nome = (f.get("user") or {}).get("name", "Unsplash")
        saida.append({"fonte": "unsplash", "url": f["urls"]["raw"] + "&w=1920&q=85&fm=jpg", "preview": f["urls"]["small"],
                      "titulo": f.get("alt_description") or "", "aviso": (f.get("links") or {}).get("download_location"),
                      "credito": {"arquivo": (f.get("alt_description") or "Unsplash photo")[:90], "autor": nome,
                                  "licenca": "Unsplash License", "url": f["links"]["html"]}})
    return saida


def _ajustar(im):
    """1920x1080 sem faixas: corta se a foto já é quase 16:9; senão, foto inteira sobre fundo desfocado dela."""
    im = im.convert("RGB")
    prop = im.width / im.height
    if 1.55 <= prop <= 1.95:
        esc = max(1920 / im.width, 1080 / im.height)
        im = im.resize((round(im.width * esc), round(im.height * esc)), Image.LANCZOS)
        x, y = (im.width - 1920) // 2, (im.height - 1080) // 2
        return im.crop((x, y, x + 1920, y + 1080))
    fundo = im.resize((1920, 1080)).filter(ImageFilter.GaussianBlur(40)).point(lambda v: int(v * 0.5))
    esc = min(1920 / im.width, 1080 / im.height)
    im = im.resize((round(im.width * esc), round(im.height * esc)), Image.LANCZOS)
    fundo.paste(im, ((1920 - im.width) // 2, (1080 - im.height) // 2))
    return fundo


def _folhas(pasta, itens):
    try:
        fonte = ImageFont.truetype(str(config.FONTE_TITULO), 34) if hasattr(config, "FONTE_TITULO") else None
    except OSError:
        fonte = None
    fonte = fonte or ImageFont.load_default(size=34)
    fonte_peq = ImageFont.load_default(size=16)
    for k in range(0, len(itens), POR_FOLHA):
        grupo = itens[k:k + POR_FOLHA]
        folha = Image.new("RGB", (6 * 320, ((len(grupo) + 5) // 6) * 200), (20, 20, 20))
        for i, it in enumerate(grupo):
            x, y = (i % 6) * 320, (i // 6) * 200
            try:
                im = Image.open(pasta / "acervo" / f"{it['n']:03d}.jpg").convert("RGB")
                im.thumbnail((316, 176))
                folha.paste(im, (x + 2 + (316 - im.width) // 2, y + 2))
            except OSError:
                pass
            d = ImageDraw.Draw(folha)
            d.text((x + 6, y + 4), str(it["n"]), font=fonte, fill="yellow", stroke_width=3, stroke_fill="black")
            d.text((x + 4, y + 180), f"{it['fonte']}: {it['titulo'][:34]}", font=fonte_peq, fill="white")
        destino = pasta / f"acervo_folha_{k // POR_FOLHA + 1}.jpg"
        folha.save(destino, quality=88)
        print("folha:", destino)


def acervo(pasta, termos, maximo=60):
    pasta = Path(pasta)
    (pasta / "acervo").mkdir(exist_ok=True)
    arq = pasta / "acervo.json"
    itens = json.loads(arq.read_text(encoding="utf-8")) if arq.exists() else []
    vistos = {it["url"] for it in itens}
    for termo in termos:
        if termo.startswith("Category:"):
            novos = _infos_commons(_categoria(termo))
        elif termo.startswith("nasa:"):
            novos = _nasa(termo[5:])
        elif termo.startswith("unsplash:"):
            novos = _unsplash(termo[9:], maximo)
        elif termo.startswith("flickr:"):  # só Openverse (sem o Commons, quando ele está bloqueando)
            novos = _openverse(termo[7:])
        else:
            novos = _infos_commons(_busca_commons(termo)) + _openverse(termo)
        print(f"{termo}: {len(novos)} fotos (baixando até {maximo})", flush=True)
        for it in novos[:maximo]:
            if it["url"] in vistos:
                continue
            vistos.add(it["url"])
            it["n"] = len(itens) + 1
            it["termo"] = termo
            if it["fonte"] == "commons" and _commons_bloqueado[0] >= ESPERAS_COMMONS:
                continue
            try:
                for _ in range(2):
                    r = requests.get(it["preview"], headers=H, timeout=60)
                    if r.status_code != 429:
                        break
                    espera = int(r.headers.get("Retry-After") or 60)
                    if it["fonte"] == "commons":
                        _commons_bloqueado[0] += 1
                        if _commons_bloqueado[0] >= ESPERAS_COMMONS:
                            print("  Commons bloqueado (429 de 600 s repetido): seguindo só com Openverse/NASA", flush=True)
                            break
                    print(f"  limite do servidor: esperando {espera} s", flush=True)
                    time.sleep(espera + 2)
                r.raise_for_status()
                Image.open(io.BytesIO(r.content)).convert("RGB").save(pasta / "acervo" / f"{it['n']:03d}.jpg", quality=85)
            except (requests.RequestException, OSError):
                continue
            itens.append(it)
            arq.write_text(json.dumps(itens, ensure_ascii=False, indent=1), encoding="utf-8")
            time.sleep(0.6)
        arq.write_text(json.dumps(itens, ensure_ascii=False, indent=1), encoding="utf-8")
    _folhas(pasta, itens)
    print(f"{len(itens)} fotos no acervo de {pasta.name}")


def usar(pasta, escolhas):
    pasta = Path(pasta)
    itens = {it["n"]: it for it in json.loads((pasta / "acervo.json").read_text(encoding="utf-8"))}
    rot = json.loads((pasta / "roteiro.json").read_text(encoding="utf-8"))
    cenas = {str(c["id"]): c for c in rot["cenas"]}
    (pasta / "visuais").mkdir(exist_ok=True)  # projeto novo ainda sem a pasta
    for cena, n in escolhas.items():
        it, c = itens[int(n)], cenas[str(cena)]
        if c.get("visual") == "motion" and "--forcar" not in sys.argv:  # não apagar cena de motion (Asiria, 2026-12-23)
            print(cena, "é cena de motion: pulada (use --forcar para trocar)"); continue
        destino = pasta / "visuais" / f"cena_{int(cena):03d}_r.jpg"
        bruto = destino.with_suffix(".bruto")
        local = pasta / "acervo" / f"{int(n):03d}.jpg"
        try:
            if it["fonte"] == "commons" and local.exists():
                _ajustar(Image.open(local)).save(destino, quality=92)  # já é a foto de 1280 px
                bruto = None
            else:
                urls = [it["url"]]
                if it["fonte"] == "nasa":  # nem toda imagem da NASA tem a versão ~large (403): tenta as outras
                    urls += [it["url"].replace("~large", s) for s in ("~orig", "~medium")] + [it["preview"]]
                for i, u in enumerate(urls):
                    try:
                        visuais._baixar(u, bruto, headers=H)
                        break
                    except requests.RequestException:
                        if i == len(urls) - 1:
                            raise
                _ajustar(Image.open(bruto)).save(destino, quality=92)
        except Exception as e:  # noqa: BLE001
            print(cena, "falhou:", e)
            continue
        finally:
            if bruto:
                bruto.unlink(missing_ok=True)
        for k in ("prompt_animacao", "efeito", "paleta", "busca_wiki", "busca_stock", "busca_segura"):
            c.pop(k, None)
        c.update(visual="stock", visual_arquivo=f"visuais/{destino.name}", visual_tipo="imagem",
                 credito=it["credito"])
        if it.get("aviso"):  # Unsplash: a API pede avisar cada foto usada (só as usadas: o aviso conta no limite/hora)
            try:
                requests.get(it["aviso"], headers={**H, "Authorization": "Client-ID " + (os.environ.get("UNSPLASH_ACCESS_KEY") or "proxy-injected")}, timeout=30)
            except requests.RequestException:
                pass
        print(cena, "<-", n, it["titulo"][:60])
        time.sleep(1)
    (pasta / "roteiro.json").write_text(json.dumps(rot, ensure_ascii=False, indent=1), encoding="utf-8")


if __name__ == "__main__":
    if len(sys.argv) >= 4 and sys.argv[1] == "acervo":
        termos = [t for t in sys.argv[3:] if not t.startswith("--max=")]
        maximo = next((int(t[6:]) for t in sys.argv[3:] if t.startswith("--max=")), 60)
        acervo(sys.argv[2], termos, maximo)
    elif len(sys.argv) == 4 and sys.argv[1] == "usar":
        usar(sys.argv[2], json.loads(sys.argv[3]))
    else:
        print(__doc__)
