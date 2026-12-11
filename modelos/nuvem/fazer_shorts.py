"""fazer_shorts.py <pasta>: gera os shorts listados no meta.json do projeto (campo "shorts") e um .txt de cada um.
Formato: "shorts": [{"de": 58, "ate": 61, "gancho": "LA PHRASE QUI CHANGE TOUT", "titulo": "...", "descricao": "..."}]
Escolher trechos de 30-60 s que se sustentam sozinhos (revelação, número marcante, frase de impacto), começando
numa frase completa. Short avulso (mini projeto só para o short): "avulso": true troca a chamada
final "vídeo completo" por "siga o canal". Saída em <pasta>/shorts/short_N.mp4 e short_N.txt; o pacote.py põe tudo no zip."""
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
from automacao.shorts import gerar  # noqa: E402

for pasta in map(Path, sys.argv[1:]):
    meta = json.loads((pasta / "meta.json").read_text(encoding="utf-8"))
    for n, s in enumerate(meta.get("shorts", []), 1):
        nome = f"short_{n}"
        gerar(pasta, s["de"], s["ate"], s["gancho"], nome, avulso=s.get("avulso", False))
        (pasta / "shorts" / f"{nome}.txt").write_text(f"{s['titulo']}\n\n{s['descricao']}\n", encoding="utf-8")
