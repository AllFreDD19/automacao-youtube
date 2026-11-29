"""Busca e baixa direto do Commons, devagar. Uso: wiki_busca.py <pasta> '<json {cena: busca}>' <saida.json>"""
import json, sys, time, requests
sys.path.insert(0, '/home/user/automacao-youtube'); sys.path.insert(0, __import__('os').path.dirname(__file__))
from automacao import config
from wiki_direto import baixar
H = {"User-Agent": config.USER_AGENT}
pasta, pedidos, saida = sys.argv[1], json.loads(sys.argv[2]), sys.argv[3]
res = {}
for cena, q in pedidos.items():
    titulo = None
    if q.startswith("File:"):
        titulo = q[5:]
    else:
        for t in range(8):
            r = requests.get("https://commons.wikimedia.org/w/api.php", params=dict(action="query", list="search", srsearch=q + " filetype:bitmap", srnamespace=6, srlimit=5, format="json"), headers=H, timeout=60)
            if r.status_code == 200 and r.text.startswith("{"):
                hits = [x["title"][5:] for x in r.json()["query"]["search"] if x["title"].lower().endswith((".jpg", ".jpeg", ".png", ".tif", ".tiff"))]
                titulo = hits[0] if hits else None
                break
            time.sleep(int(r.headers.get("Retry-After", 30 * (t + 1))) + 2)
    if not titulo:
        print(cena, "sem resultado", q, flush=True); continue
    for t in range(3):
        try:
            c = baixar(titulo, f"{pasta}/visuais/cena_{int(cena):03d}_w.jpg")
            if c: res[cena] = c; print(cena, titulo, flush=True)
            break
        except Exception as e:
            print(cena, "erro", e, flush=True); time.sleep(60 * (t + 1))
    json.dump(res, open(saida, "w"), ensure_ascii=False)
    time.sleep(40)
print("FIM")
