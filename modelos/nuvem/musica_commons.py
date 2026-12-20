"""musica_commons.py — baixa faixas de Kevin MacLeod (CC BY 4.0) do Wikimedia Commons quando o incompetech.com
não responde (2026-12-20: conexão derrubada daqui). Um arquivo por vez, respeitando o Retry-After; normaliza como
automacao/musica.py e grava o crédito ao lado. Uso: python3 modelos/nuvem/musica_commons.py"""
import subprocess, sys, time
from pathlib import Path
import requests
sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
from automacao import config, musica  # noqa: E402

FAIXAS = {  # clima: [(título, arquivo no Commons)]
    "tenso": [("Lightless Dawn", "File:Lightless Dawn (ISRC USUAN1100655).mp3"), ("Aftermath", "File:Aftermath (ISRC USUAN1100575).mp3"),
              ("Ossuary 6 - Air", "File:Ossuary 6 - Air (ISRC USUAN1500048).mp3"), ("Crypto", "File:Crypto (ISRC USUAN1600013).mp3")],
    "sereno": [("Clean Soul", "File:Kevin MacLeod - Clean Soul.ogg"), ("Long Note Two", "File:Long Note Two (ISRC USUAN1100420).mp3"),
               ("Healing", "File:Healing (Kevin MacLeod) (ISRC USUAN1200048).oga")],
    "misterio": [("Ossuary 5 - Rest", "File:Ossuary 5 - Rest (ISRC USUAN1500047).mp3")],
    "melancolico": [("Heartbreaking", "File:Heartbreaking (ISRC USUAN1100208).mp3")],
}
H = {"User-Agent": config.USER_AGENT}


def pedir(url, **kw):
    while True:
        r = requests.get(url, headers=H, timeout=180, **kw)
        if r.status_code == 429:
            espera = int(r.headers.get("Retry-After", 60)); print(f"  429: esperando {espera} s", flush=True); time.sleep(espera); continue
        return r


for clima, lista in FAIXAS.items():
    pasta = config.PASTA_MUSICAS / clima; pasta.mkdir(parents=True, exist_ok=True)
    for titulo, arquivo in lista:
        destino = pasta / f"{titulo}.mp3"
        if destino.exists():
            continue
        info = pedir("https://commons.wikimedia.org/w/api.php", params={"action": "query", "titles": arquivo, "prop": "imageinfo",
                                                                         "iiprop": "url", "format": "json"}).json()
        pg = next(iter(info["query"]["pages"].values()))
        if "imageinfo" not in pg:
            print(f"  {titulo}: não achado"); continue
        r = pedir(pg["imageinfo"][0]["url"])
        if not r.ok:
            print(f"  {titulo}: erro {r.status_code}"); continue
        bruto = pasta / ("_" + titulo + Path(arquivo).suffix)
        bruto.write_bytes(r.content)
        subprocess.run([config.ffmpeg(), "-y", "-loglevel", "error", "-i", str(bruto), "-af",
                        f"loudnorm=I={musica.ALVO_LUFS}:TP=-2:LRA=11", "-ar", "48000", "-b:a", "192k", str(destino)], check=True)
        bruto.unlink()
        destino.with_suffix(".txt").write_text(musica.CREDITO.format(titulo=titulo), encoding="utf-8")
        print(f"  {clima}/{titulo}", flush=True)
