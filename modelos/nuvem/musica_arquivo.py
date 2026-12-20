"""musica_arquivo.py — baixa faixas de Kevin MacLeod (CC BY 4.0) do Internet Archive (álbuns completos dele) quando o
incompetech.com não responde (2026-12-20: conexão derrubada daqui; o Commons também tem as faixas, mas pede 600 s
por arquivo). Rápido (segundos). Normaliza como automacao/musica.py e grava o crédito ao lado.
Uso: python3 modelos/nuvem/musica_arquivo.py"""
import subprocess, sys, urllib.parse
from pathlib import Path
import requests
sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
from automacao import config, musica  # noqa: E402

IMP, DW, CAL = "Kevin-MacLeod_Impact_2014_FullAlbum", "Kevin-MacLeod_Dark-World_2014_FullAlbum", "Kevin-MacLeod_Calming_2014_FullAlbum"
FAIXAS = {  # clima: [(título, item do Internet Archive, arquivo)]
    "tenso": [("Impact Lento", IMP, "Impact/Kevin MacLeod - 04 - Lento.mp3"), ("Impact Prelude", IMP, "Impact/Kevin MacLeod - 06 - Prelude.mp3"),
              ("Darkening Developments", DW, "Dark World/Kevin MacLeod - 01 - Darkening Developments.mp3"),
              ("Deep Haze", DW, "Dark World/Kevin MacLeod - 02 - Deep Haze.mp3"), ("Unlight", DW, "Dark World/Kevin MacLeod - 11 - Unlight.mp3")],
    "sereno": [("Clean Soul", CAL, "Calming/Kevin MacLeod - 05 - Clean Soul.mp3"),
               ("Meditation Impromptu 01", CAL, "Calming/Kevin MacLeod - 12 - Meditation Impromptu 01.mp3"),
               ("Meditation Impromptu 02", CAL, "Calming/Kevin MacLeod - 13 - Meditation Impromptu 02.mp3"),
               ("Inner Light", CAL, "Calming/Kevin MacLeod - 10 - Inner Light.mp3"),
               ("On the Passing of Time", CAL, "Calming/Kevin MacLeod - 15 - On the Passing of Time.mp3")],
}
H = {"User-Agent": config.USER_AGENT}
for clima, lista in FAIXAS.items():
    pasta = config.PASTA_MUSICAS / clima; pasta.mkdir(parents=True, exist_ok=True)
    for titulo, item, arquivo in lista:
        destino = pasta / f"{titulo}.mp3"
        if destino.exists():
            continue
        r = requests.get(f"https://archive.org/download/{item}/" + urllib.parse.quote(arquivo), headers=H, timeout=300)
        if not r.ok:
            print(f"  {titulo}: erro {r.status_code}"); continue
        bruto = pasta / f"_{titulo}.mp3"; bruto.write_bytes(r.content)
        subprocess.run([config.ffmpeg(), "-y", "-loglevel", "error", "-i", str(bruto), "-af",
                        f"loudnorm=I={musica.ALVO_LUFS}:TP=-2:LRA=11", "-ar", "48000", "-b:a", "192k", str(destino)], check=True)
        bruto.unlink()
        destino.with_suffix(".txt").write_text(musica.CREDITO.format(titulo=titulo), encoding="utf-8")
        print(f"  {clima}/{titulo}", flush=True)
