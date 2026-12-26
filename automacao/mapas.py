"""Mapas de satélite e texturas do globo, SÓ de fontes em domínio público (NASA GIBS), para o estilo
"documentário de ciência" (2026-12-26, referência do dono: vídeo do petróleo com mapas de satélite, globo e cortes 3D).

  python -m automacao.mapas globo
      Baixa uma vez as texturas do globo para biblioteca/globo/: dia (Blue Marble com relevo e batimetria, NASA) e noite
      (Black Marble/VIIRS 2016, luzes das cidades, NASA). 4096x2048, equirretangular. Domínio público.

  python -m automacao.mapas mapa <pasta> <nome> <lat> <lon> [--km 25] [--fonte auto|landsat|bluemarble]
  python -m automacao.mapas mapa <pasta> <nome> "Long Beach, California" [--km 25]
      Recorta uma imagem de satélite 1920x1080 (com margem para o zoom) centrada no ponto, com --km de largura,
      e grava <pasta>/mapas/<nome>.jpg + <nome>.json (limites lat/lon). No storyboard: modelo "mapa" com
      "mapa": "mapas/<nome>.jpg"; contornos, anéis e pontos vêm em lat/lon. Até ~150 km: Landsat (30 m, mosaico
      anual sem nuvens, NASA/USGS); acima: Blue Marble (500 m). Crédito na tela: "NASA / USGS Landsat".
      Nome de lugar é procurado no Nominatim (OpenStreetMap), 1 pedido, com o User-Agent da ferramenta.

Por que não Google/Esri/EOX: a licença deles não permite uso comercial grátis (o EOX 2016 é CC BY, mas o
serviço de mapas dele só é livre para uso não comercial). A NASA é domínio público.
"""
import json
import math
import sys
from io import BytesIO
from pathlib import Path

import requests
from PIL import Image

from . import config

RAIZ = Path(__file__).resolve().parent.parent
GLOBO = RAIZ / "biblioteca" / "globo"
WMS = "https://gibs.earthdata.nasa.gov/wms/epsg4326/best/wms.cgi"
CAMADAS = {"landsat": ("Landsat_WELD_CorrectedReflectance_TrueColor_Global_Annual", "NASA / USGS Landsat (WELD)"),
           "bluemarble": ("BlueMarble_ShadedRelief_Bathymetry", "NASA Blue Marble"),
           "noite": ("VIIRS_Black_Marble", "NASA Black Marble")}


def _get(params, tentativas=4):
    for i in range(tentativas):
        try:
            r = requests.get(WMS, params=params, headers={"User-Agent": config.USER_AGENT}, timeout=120)
            if r.ok and r.headers.get("content-type", "").startswith("image"):
                return Image.open(BytesIO(r.content)).convert("RGB")
            print(f"  GIBS respondeu {r.status_code}: {r.text[:120]}")
        except requests.RequestException as e:
            print(f"  GIBS falhou ({e}); tentando de novo")
    raise SystemExit("Não consegui baixar do NASA GIBS.")


def _wms(camada, lat1, lon1, lat2, lon2, w, h, tempo=None, fmt="image/jpeg"):
    p = {"SERVICE": "WMS", "REQUEST": "GetMap", "VERSION": "1.3.0", "LAYERS": camada, "CRS": "EPSG:4326",
         "BBOX": f"{lat1},{lon1},{lat2},{lon2}", "WIDTH": w, "HEIGHT": h, "FORMAT": fmt}
    if tempo:
        p["TIME"] = tempo
    return _get(p)


def globo():
    GLOBO.mkdir(parents=True, exist_ok=True)
    for nome, camada, tempo, fmt in (("dia", CAMADAS["bluemarble"][0], None, "image/jpeg"),
                                     ("noite", CAMADAS["noite"][0], "2016-01-01", "image/png")):
        alvo = GLOBO / f"{nome}.jpg"
        if alvo.exists():
            print(f"  já existe: {alvo}")
            continue
        # 4096x2048 em 4 faixas (o WMS limita o tamanho de cada pedido)
        img = Image.new("RGB", (4096, 2048))
        for j, (la1, la2) in enumerate(((0, 90), (-90, 0))):
            for i, (lo1, lo2) in enumerate(((-180, 0), (0, 180))):
                img.paste(_wms(camada, la1, lo1, la2, lo2, 2048, 1024, tempo, fmt), (i * 2048, j * 1024))
        img.save(alvo, quality=90)
        print(f"  {alvo} ({camada})")
    (GLOBO / "CREDITOS.txt").write_text("Texturas: NASA Blue Marble Next Generation e NASA Black Marble (VIIRS 2016), "
                                        "via NASA GIBS. Domínio público.\n", encoding="utf-8")


def geocodificar(lugar):
    r = requests.get("https://nominatim.openstreetmap.org/search", params={"q": lugar, "format": "json", "limit": 1},
                     headers={"User-Agent": config.USER_AGENT}, timeout=40)
    r.raise_for_status()
    js = r.json()
    if not js:
        raise SystemExit(f"Lugar não encontrado: {lugar}")
    print(f"  {lugar} -> {js[0]['display_name'][:80]}")
    return float(js[0]["lat"]), float(js[0]["lon"])


def mapa(pasta, nome, lat, lon, km=25.0, fonte="auto"):
    pasta = Path(pasta)
    (pasta / "mapas").mkdir(parents=True, exist_ok=True)
    W, H = 2304, 1296  # 1920x1080 + 20% de margem para a câmera andar
    larg = km * 1.2
    dlon = larg / (111.32 * math.cos(math.radians(lat)))
    dlat = larg * H / W / 110.57
    if fonte == "auto":
        fonte = "landsat" if km <= 150 else "bluemarble"
    camada, credito = CAMADAS[fonte]
    lat1, lat2, lon1, lon2 = lat - dlat / 2, lat + dlat / 2, lon - dlon / 2, lon + dlon / 2
    img = _wms(camada, lat1, lon1, lat2, lon2, W, H)
    img.save(pasta / "mapas" / f"{nome}.jpg", quality=90)
    meta = {"lat1": lat1, "lat2": lat2, "lon1": lon1, "lon2": lon2, "centro": [lat, lon], "km": km,
            "credito": credito, "fonte": "NASA GIBS (domínio público)", "largura": W, "altura": H}
    (pasta / "mapas" / f"{nome}.json").write_text(json.dumps(meta, indent=1), encoding="utf-8")
    print(f"  {pasta / 'mapas' / (nome + '.jpg')} ({credito}, {km:g} km de largura)")
    return meta


def main():
    a = sys.argv[1:]
    if not a or a[0] not in ("globo", "mapa"):
        print(__doc__)
        return
    op = {k[2:]: v for k, v in zip(a, a[1:]) if k.startswith("--")}
    pos = [x for i, x in enumerate(a) if not x.startswith("--") and not (i and a[i - 1].startswith("--"))]
    if pos[0] == "globo":
        globo()
        return
    if len(pos) >= 5:
        lat, lon = float(pos[3]), float(pos[4])
    else:
        lat, lon = geocodificar(pos[3])
    mapa(pos[1], pos[2], lat, lon, float(op.get("km", 25)), op.get("fonte", "auto"))


if __name__ == "__main__":
    main()
