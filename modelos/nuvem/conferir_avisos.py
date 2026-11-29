"""conferir_avisos.py <pastas...>: acha imagens de cena que são o aviso "NSFW content detected" do Pollinations
(vem com status 200 no lugar da imagem). Apaga com --apagar para a fila refazer."""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
from automacao.fila_animacoes import _parece_aviso
for p in [a for a in sys.argv[1:] if not a.startswith("--")]:
    for f in sorted(Path(p, "visuais").glob("cena_*.jpg")):
        if _parece_aviso(f):
            print("aviso:", f)
            if "--apagar" in sys.argv:
                f.unlink()
