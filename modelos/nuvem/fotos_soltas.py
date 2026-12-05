"""fotos_soltas.py <pastas...>: lista fotos reais baixadas (visuais/cena_XXX_r/_m/_w.jpg e vídeos _v.mp4) que o roteiro.json não usa.
Aconteceu no Nietzsche: as fotos aplicadas sumiram do roteiro (plano reaplicado depois) e o vídeo sairia só com animações.
_m de museus recusados também aparecem aqui: conferir e ignorar os que foram rejeitados de propósito."""
import json
import re
import sys
from pathlib import Path

for p in map(Path, sys.argv[1:]):
    cenas = {int(c["id"]): c for c in json.loads((p / "roteiro.json").read_text(encoding="utf-8"))["cenas"]}
    soltas = []
    for f in sorted(list((p / "visuais").glob("cena_*_[rmw].jpg")) + list((p / "visuais").glob("cena_*_v.mp4"))):
        n = int(re.findall(r"\d+", f.name)[0])
        if cenas.get(n, {}).get("visual_arquivo") != f"visuais/{f.name}":
            soltas.append(f.name)
    print(p.name, len(soltas), "soltas:", " ".join(soltas) or "-")
