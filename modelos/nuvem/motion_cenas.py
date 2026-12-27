"""Renderiza cenas de MOTION (automacao/motion.py) e marca no roteiro.json como vídeo (`visuais/cena_XXX_v.mp4`).

Uso: motion_cenas.py <pasta> <plano.py>   (rodar DEPOIS do alinhar: usa a duração real de cada cena)
O plano define MOTION = {nº_da_cena: ("tipo", {argumentos})}, tipos = funções de automacao/motion.py
(frase, arcos, quadro, reguas, cartoes, capitulo, cabeca). Sem "dur" nem "tema": vêm da cena e do roteiro
(`paleta_motion` > `paleta_animacao` > canal). A legenda NÃO entra aqui: o `editar` já queima a legenda do vídeo.
Para `quadro`, "imagem" pode ser relativa à pasta do projeto (ex.: "visuais/cena_012_r.jpg").
"""
import json
import runpy
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
from automacao import motion_html as motion  # noqa: E402  (motor simples; o novo é automacao/motion/)

pasta, plano = Path(sys.argv[1]), sys.argv[2]
MOTION = runpy.run_path(plano)["MOTION"]
r = json.loads((pasta / "roteiro.json").read_text(encoding="utf-8"))
tema = motion.tema_do_roteiro(r)
cenas = {c["id"]: c for c in r["cenas"]}
for n, (tipo, kw) in sorted(MOTION.items()):
    c = cenas[n]
    dur = round(c.get("duracao") or 6, 2) + 1.6  # + pausa e transição: o editar corta o que sobra (se faltar, repete o clipe)
    kw = dict(kw)
    if tipo == "quadro" and not Path(kw["imagem"]).is_absolute():
        kw["imagem"] = str(pasta / kw["imagem"])
    html = getattr(motion, tipo)(dur=dur, tema=kw.pop("tema", tema), **kw)
    destino = pasta / "visuais" / f"cena_{n:03d}_v.mp4"
    destino.parent.mkdir(exist_ok=True)
    motion.renderizar(html, dur, destino)
    c.update(visual="motion", visual_arquivo=f"visuais/cena_{n:03d}_v.mp4", visual_tipo="video")
    c.pop("visual_extra", None); c.pop("visual_extra_tipo", None)
    img = str(kw.get("imagem", ""))
    if tipo == "quadro" and "museus_acervo/" in img:  # obra de museu: o crédito vai para a descrição
        n_obra = int(Path(img).stem)
        obra = next(o for o in json.loads((pasta / "museus_acervo.json").read_text(encoding="utf-8")) if o["n"] == n_obra)
        c["credito"] = {k: obra[k] for k in ("arquivo", "autor", "licenca", "url") if k in obra}
    print(f"cena {n}: {tipo} ({dur:.1f} s)", flush=True)
(pasta / "roteiro.json").write_text(json.dumps(r, ensure_ascii=False, indent=1), encoding="utf-8")
