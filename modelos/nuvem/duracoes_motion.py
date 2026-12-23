"""Lista as cenas de um storyboard de motion com a duração real (pelo Whisper) e marca as curtas demais.

Uso: python3 modelos/nuvem/duracoes_motion.py projetos/<pasta> [minimo_s=5]
Dono (2026-12-23): "está num ritmo muito rápido, o nome apareceu e já sumiu". Regra: cena com texto >= 5 s;
o texto/balão principal aparece no 1o segundo e meio.
"""
import json, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
from automacao.motion import render

pasta = Path(sys.argv[1]); minimo = float(sys.argv[2]) if len(sys.argv) > 2 else 5
d = render.montar_dados(pasta)[0]
curtas = 0
for i, c in enumerate(d["cenas"]):
    du = c["t1"] - c["t0"]
    tarde = {k: v for k, v in c.get("ev", {}).items() if v > max(1.5, du * .6)}
    marca = "  CURTA" if du < minimo else ""
    curtas += bool(marca)
    print(f"{i:3d} {c['t0']:7.1f} {du:5.1f}  {c['modelo']:15s}{marca}{'  ev tarde: ' + str(tarde) if tarde else ''}")
print(f"{len(d['cenas'])} cenas, {curtas} abaixo de {minimo} s")
