"""Vídeos REAIS de arquivo, grátis e sem chave (2026-12-05: o Pexels pausou a emissão de chaves).

Fontes:
  - loc:  Biblioteca do Congresso (EUA), filmes e cinejornais ("The Library of Congress is not aware of any U.S.
          copyright or other restrictions in the vast majority of motion pictures in these collections")
  - ia:   Internet Archive, só as coleções `prelinger` e `universal_newsreels` (nas outras a licença costuma estar errada)
  - nasa: NASA (espaço, a Terra vista de cima, foguetes), domínio público pelas regras de mídia da NASA
  - coverr: Coverr (2026-12-05), vídeos de banco REAIS e atuais em 1080p: desertos, mares, montanhas, ruínas, cidades,
          drone, natureza, mãos, livros, velas (ótimo para o Le Disciple e para paisagens do Impérios). Precisa da
          chave do dono em Network secrets (host api.coverr.co, Authorization Bearer); pula os gerados por IA.
loc/ia/nasa: século XX e espaço, nada da Antiguidade. coverr: paisagens e cenas de hoje (sem época).

Uso:
  python -m automacao.videos_arquivo acervo <pasta> "loc:world war newsreel" "ia:atomic bomb" "nasa:earth from space" "coverr:desert ruins" --max=4
      -> videos_acervo.json + videos_folha_N.jpg (3 quadros por filme, aos 20/50/80%, com a minutagem embaixo)
  python -m automacao.videos_arquivo usar <pasta> '{"12": [3, 95], "40": [7, 12.5]}'
      -> corta o filme 3 a partir do segundo 95 com a duração da cena 12 (+1 s), em 1920x1080 sem faixas pretas e sem
         som, grava visuais/cena_012_v.mp4, marca a cena como vídeo e grava o crédito.
O corte lê o trecho direto da internet (ffmpeg com -ss antes do -i), sem baixar o filme inteiro.
Sempre abrir a folha: o nome do filme nem sempre diz o que aparece na imagem.
"""
import json
import subprocess
import sys
import time
from pathlib import Path

import requests
from PIL import Image, ImageDraw, ImageFont

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from automacao import config  # noqa: E402

H = {"User-Agent": config.USER_AGENT}
LARG, ALT = 1920, 1080


def _get(url, **params):
    for i in range(4):
        try:
            r = requests.get(url, params=params or None, headers=H, timeout=60)
            if r.status_code == 429:
                time.sleep(int(r.headers.get("Retry-After") or 30) + 1)
                continue
            r.raise_for_status()
            return r.json()
        except (requests.RequestException, ValueError):
            time.sleep(3 * (i + 1))
    return {}


def _loc(q, n):
    r = _get("https://www.loc.gov/film-and-videos/", q=q, fo="json", c=n * 3, fa="online-format:video")
    out = []
    for x in r.get("results", []):
        it = _get(x["url"], fo="json")
        for res in it.get("resources", []):
            if res.get("download_restricted"):
                continue
            mp4 = next((v.get("url") for f in (res.get("files") or []) for v in f
                        if v.get("mimetype") == "video/mp4" and v.get("url")), None)
            if mp4:
                out.append({"url": mp4, "duracao": float(res.get("duration") or 0), "fonte": "loc",
                            "credito": {"arquivo": (x.get("title") or "")[:90], "autor": "Library of Congress",
                                        "licenca": "No known restrictions (Library of Congress)", "url": x["url"]}})
                break
        if len(out) >= n:
            break
    return out


def _ia(q, n):
    r = _get("https://archive.org/advancedsearch.php", q=f"(collection:prelinger OR collection:universal_newsreels) AND ({q})",
             **{"fl[]": ["identifier", "title", "year"]}, rows=n * 2, output="json")
    out = []
    for d in r.get("response", {}).get("docs", []):
        m = _get(f"https://archive.org/metadata/{d['identifier']}")
        mp4s = [f for f in m.get("files", []) if f.get("name", "").endswith(".mp4")]
        # a de 512kb é leve; serve para conferir, e o corte em 1080 fica suave o bastante para arquivo antigo
        f = next((x for x in mp4s if "512kb" not in x["name"]), None) or (mp4s[0] if mp4s else None)
        if not f:
            continue
        out.append({"url": f"https://archive.org/download/{d['identifier']}/{f['name']}",
                    "duracao": float(f.get("length") or 0), "fonte": "ia",
                    "credito": {"arquivo": f"{d.get('title', '')} ({d.get('year', '')})"[:90], "autor": "Internet Archive",
                                "licenca": m.get("metadata", {}).get("licenseurl") or "Public Domain (Prelinger/Universal Newsreels)",
                                "url": f"https://archive.org/details/{d['identifier']}"}})
        if len(out) >= n:
            break
    return out


def _nasa(q, n):
    r = _get("https://images-api.nasa.gov/search", q=q, media_type="video")
    out = []
    for it in r.get("collection", {}).get("items", [])[:n * 2]:
        hrefs = _get(it["href"]) or []
        url = next((x for suf in ("~medium.mp4", "~large.mp4", "~orig.mp4") for x in hrefs if x.endswith(suf)), None)
        if not url:
            continue
        dados = it["data"][0]
        out.append({"url": url.replace("http://", "https://").replace(" ", "%20"), "duracao": 0, "fonte": "nasa",
                    "credito": {"arquivo": dados.get("title", "")[:90], "autor": dados.get("center") or "NASA",
                                "licenca": "Public Domain (NASA)", "url": f"https://images.nasa.gov/details/{dados.get('nasa_id', '')}"}})
        if len(out) >= n:
            break
    return out


def _coverr(q, n):
    """Coverr (2026-12-05): vídeos de banco reais em 1080p (paisagem, drone, natureza, cidades, pessoas), grátis para
    uso comercial pela licença Coverr. Chave do dono em Network secrets (host api.coverr.co, Authorization Bearer): o
    proxy troca o valor "proxy-injected". Pula vídeos verticais e os marcados como gerados por IA."""
    try:
        r = requests.get("https://api.coverr.co/videos", headers=dict(H, Authorization="Bearer proxy-injected"),
                         params={"query": q, "page_size": n * 3, "urls": "true"}, timeout=60)
        r.raise_for_status()
        hits = r.json().get("hits", [])
    except (requests.RequestException, ValueError) as e:
        print("  coverr falhou:", str(e)[:80], flush=True)
        return []
    out = []
    for h in hits:
        if h.get("is_vertical") or h.get("is_ai_generated") or h.get("is_premium"):
            continue
        url = (h.get("urls") or {}).get("mp4")
        if not url:
            continue
        out.append({"url": url, "duracao": float(h.get("duration") or 0), "fonte": "coverr", "coverr_id": h.get("id"),
                    "credito": {"arquivo": (h.get("title") or "")[:90], "autor": "Coverr",
                                "licenca": "Coverr License (uso comercial grátis)",
                                "url": f"https://coverr.co/videos/{h.get('slug', '')}"}})
        if len(out) >= n:
            break
    return out


def _ffmpeg_base():
    base = ["ffmpeg", "-v", "error", "-y"]
    return base + (["-http_proxy", config.PROXY] if config.PROXY else [])


def _duracao(url):
    cmd = ["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0"]
    cmd += (["-http_proxy", config.PROXY] if config.PROXY else []) + [url]
    try:
        return float(subprocess.run(cmd, capture_output=True, text=True, timeout=120).stdout.strip())
    except (ValueError, subprocess.TimeoutExpired):
        return 0.0


def _quadro(url, t, destino):
    cmd = _ffmpeg_base() + ["-ss", f"{t:.1f}", "-i", url, "-frames:v", "1", "-vf", "scale=320:-2", str(destino)]
    try:
        subprocess.run(cmd, capture_output=True, timeout=180)
    except subprocess.TimeoutExpired:
        pass
    return destino.exists()


def acervo(pasta, termos, maximo=4):
    pasta = Path(pasta)
    (pasta / "videos_acervo").mkdir(parents=True, exist_ok=True)
    arq = pasta / "videos_acervo.json"
    itens = json.loads(arq.read_text(encoding="utf-8")) if arq.exists() else []
    vistos = {it["url"] for it in itens}
    fontes = {"loc": _loc, "ia": _ia, "nasa": _nasa, "coverr": _coverr}
    for termo in termos:
        nome, _, q = termo.partition(":")
        if nome not in fontes:
            nome, q = "ia", termo
        achados = 0
        for v in fontes[nome](q, maximo):
            if v["url"] in vistos:
                continue
            if not v["duracao"]:
                v["duracao"] = _duracao(v["url"])
            if v["duracao"] < 3:
                continue
            v["n"] = len(itens) + 1
            v["termo"] = termo
            v["quadros"] = []
            for k, frac in enumerate((0.2, 0.5, 0.8)):
                t = v["duracao"] * frac
                d = pasta / "videos_acervo" / f"{v['n']:03d}_{k}.jpg"
                if _quadro(v["url"], t, d):
                    v["quadros"].append([d.name, round(t, 1)])
            if not v["quadros"]:
                continue
            itens.append(v)
            vistos.add(v["url"])
            achados += 1
            arq.write_text(json.dumps(itens, ensure_ascii=False, indent=1), encoding="utf-8")
        print(f"{termo}: {achados} vídeos", flush=True)
    _folhas(pasta, itens)
    print(f"{len(itens)} vídeos no acervo de {pasta.name}")


def _folhas(pasta, itens, por=8):
    try:
        fonte = ImageFont.truetype(str(Path(__file__).resolve().parents[1] / "fontes" / "Anton-Regular.ttf"), 26)
    except OSError:
        fonte = ImageFont.load_default()
    for k in range(0, len(itens), por):
        grupo = itens[k:k + por]
        folha = Image.new("RGB", (3 * 330 + 10, len(grupo) * 230), (20, 20, 20))
        d = ImageDraw.Draw(folha)
        for i, it in enumerate(grupo):
            y = i * 230
            for j, (nome, t) in enumerate(it["quadros"]):
                im = Image.open(pasta / "videos_acervo" / nome)
                im.thumbnail((326, 184))
                folha.paste(im, (j * 330 + 2, y + 2))
                d.text((j * 330 + 6, y + 188), f"{int(t // 60)}:{int(t % 60):02d}", fill=(255, 230, 0))
            d.text((6, y + 4), str(it["n"]), fill=(255, 230, 0), font=fonte, stroke_width=2, stroke_fill=(0, 0, 0))
            d.text((60, y + 188), f"{it['fonte']}: {it['credito']['arquivo'][:60]} ({int(it['duracao'] // 60)} min)",
                   fill=(230, 230, 230))
        destino = pasta / f"videos_folha_{k // por + 1}.jpg"
        folha.save(destino, quality=88)
        print("folha:", destino)


def usar(pasta, escolhas, de=None):
    """de: outra pasta com o acervo (ex.: projetos/coreano-acervo-arte, os acervos fixos do canal coreano)."""
    pasta = Path(pasta)
    itens = {it["n"]: it for it in json.loads((Path(de or pasta) / "videos_acervo.json").read_text(encoding="utf-8"))}
    rot = json.loads((pasta / "roteiro.json").read_text(encoding="utf-8"))
    cenas = {str(c["id"]): c for c in rot["cenas"]}
    (pasta / "visuais").mkdir(exist_ok=True)
    for cena, (n, inicio) in escolhas.items():
        it, c = itens[int(n)], cenas[str(cena)]
        if c.get("visual") == "motion" and "--forcar" not in sys.argv:  # não apagar cena de motion (Asiria, 2026-12-23)
            print(cena, "é cena de motion: pulada (use --forcar para trocar)"); continue
        dur = float(c.get("duracao") or 8) + 1.5
        destino = pasta / "visuais" / f"cena_{int(cena):03d}_v.mp4"
        filtro = (f"scale={LARG}:{ALT}:force_original_aspect_ratio=increase,crop={LARG}:{ALT},fps=30,format=yuv420p")
        cmd = _ffmpeg_base() + ["-ss", str(inicio), "-i", it["url"], "-t", f"{dur:.2f}", "-an", "-vf", filtro,
                                "-c:v", "libx264", "-preset", "veryfast", "-crf", "20", str(destino)]
        try:
            subprocess.run(cmd, capture_output=True, timeout=600)
        except subprocess.TimeoutExpired:
            pass
        if not destino.exists() or destino.stat().st_size < 10000:
            print(cena, "falhou ao cortar", it["credito"]["arquivo"][:50])
            continue
        for k in ("prompt_animacao", "efeito", "paleta", "busca_wiki", "busca_stock", "busca_segura"):
            c.pop(k, None)
        c.update(visual="stock", visual_arquivo=f"visuais/cena_{int(cena):03d}_v.mp4", visual_tipo="video",
                 credito=it["credito"])
        print(cena, "<-", n, f"({inicio}s)", it["credito"]["arquivo"][:60])
    (pasta / "roteiro.json").write_text(json.dumps(rot, ensure_ascii=False, indent=1), encoding="utf-8")


if __name__ == "__main__":
    if len(sys.argv) >= 4 and sys.argv[1] == "acervo":
        termos = [t for t in sys.argv[3:] if not t.startswith("--max=")]
        acervo(sys.argv[2], termos, next((int(t[6:]) for t in sys.argv[3:] if t.startswith("--max=")), 4))
    elif len(sys.argv) >= 4 and sys.argv[1] == "usar":
        usar(sys.argv[2], json.loads(sys.argv[3]), next((a[5:] for a in sys.argv[4:] if a.startswith("--de=")), None))
    else:
        print(__doc__)
