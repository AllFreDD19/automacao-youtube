"""Quantas animações faltam em cada pasta. Uso: faltam.py <pasta> [...]"""
import json, sys
from pathlib import Path
for p in sys.argv[1:]:
    r = json.load(open(f"{p}/roteiro.json"))
    f = [c["id"] for c in r["cenas"] if c.get("visual") == "animacao" and not Path(f"{p}/visuais/cena_{c['id']:03d}.jpg").exists()]
    print(p, len(f), f[:12])
