"""commons_paciente.py <pasta> "File:A.jpg" "File:B.jpg" ... [--horas=4]

Baixa POUCAS fotos-chave do Commons, uma por vez, esperando o tempo que o servidor pedir (Retry-After), sem desistir
(pedido do dono em 2026-12-02: se as imagens travarem, pausar o vídeo até conseguir, em vez de trocar tudo por
animação). Nunca troca de User-Agent nem faz pedidos em paralelo: só espera. Para depois de --horas (padrão 4).
As fotos entram no acervo do projeto (acervo/NNN.jpg + acervo.json + folhas), como o fotos_reais acervo;
depois: python -m automacao.fotos_reais usar <pasta> '{"cena": n}'.
Rodar em segundo plano; acompanhar pelo log. Escolher os arquivos pelo nome exato (lista da categoria).
"""
import io
import json
import sys
import time
from pathlib import Path

import requests
from PIL import Image

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
from automacao import fotos_reais as f  # noqa: E402

pasta = Path(sys.argv[1])
titulos = [t for t in sys.argv[2:] if not t.startswith("--")]
horas = next((float(a[8:]) for a in sys.argv[2:] if a.startswith("--horas=")), 4.0)
fim = time.time() + horas * 3600

(pasta / "acervo").mkdir(parents=True, exist_ok=True)
arq = pasta / "acervo.json"
itens = json.loads(arq.read_text(encoding="utf-8")) if arq.exists() else []
vistos = {it["url"] for it in itens}

infos = []
while not infos and time.time() < fim:
    try:
        infos = f._infos_commons(titulos)
    except Exception as e:  # noqa: BLE001
        print("API do Commons falhou, esperando 120 s:", str(e)[:80], flush=True)
        time.sleep(120)
print(len(infos), "de", len(titulos), "arquivos com licença livre e largura mínima", flush=True)
for t_ in titulos:  # avisa quais ficaram de fora (licença ou largura < COMMONS_MIN_LARGURA, padrão 700 px)
    if t_.removeprefix("File:") not in {it["titulo"] for it in infos}:
        print("  fora:", t_, flush=True)

# Rodízio (2026-12-02): um arquivo cuja miniatura não está pronta pode dar 429 para sempre; depois de cada espera
# tenta o PRÓXIMO da lista, na ordem pedida (o mais importante primeiro).
ordem = {t.removeprefix("File:"): i for i, t in enumerate(titulos)}
fila = sorted((it for it in infos if it["url"] not in vistos), key=lambda x: ordem.get(x["titulo"], 99))
tentativas = {}
while fila and time.time() < fim:
    it = fila.pop(0)
    try:
        r = requests.get(it["preview"], headers=f.H, timeout=90)
    except requests.RequestException as e:
        print("  erro de rede, esperando 60 s:", str(e)[:60], flush=True)
        fila.append(it); time.sleep(60); continue
    if r.status_code == 429:
        espera = int(r.headers.get("Retry-After") or 600)
        tentativas[it["titulo"]] = tentativas.get(it["titulo"], 0) + 1
        if tentativas[it["titulo"]] >= 1 and "/1280px-" in it["preview"]:
            # a miniatura de 1280 pode nunca ter sido gerada (429 sem fim): 960 é tamanho padrão, já pronto
            it["preview"] = it["preview"].replace("/1280px-", "/960px-")
        print(f"  {it['titulo'][:50]}: servidor pediu {espera} s; esperando e passando ao próximo", flush=True)
        fila.append(it); time.sleep(espera + 5); continue
    if r.status_code == 404 and it["preview"] != it["url"]:
        it["preview"] = it["url"]; fila.insert(0, it); continue
    try:
        r.raise_for_status()
        im = Image.open(io.BytesIO(r.content)).convert("RGB")
    except Exception as e:  # noqa: BLE001
        print("  falhou:", it["titulo"][:50], str(e)[:60], flush=True)
        continue
    it["n"] = len(itens) + 1
    it["termo"] = "commons_paciente"
    im.save(pasta / "acervo" / f"{it['n']:03d}.jpg", quality=88)
    itens.append(it); vistos.add(it["url"])
    arq.write_text(json.dumps(itens, ensure_ascii=False, indent=1), encoding="utf-8")
    print(f"OK {it['n']}: {it['titulo'][:70]}", flush=True)
    time.sleep(5)
if fila:
    print("tempo esgotado; faltaram:", [x["titulo"][:40] for x in fila], flush=True)

f._folhas(pasta, itens)
print("FIM", len(itens), "fotos no acervo", flush=True)
