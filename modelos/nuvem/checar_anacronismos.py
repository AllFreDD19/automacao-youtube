"""Confere as animações de um projeto com o CLIP e aponta as que parecem ter erro de época ou de estilo
(arranha-céus, galeões, carros, celulares, torres góticas, minaretes, pagodes, samurais, rosto de anime, roupa moderna...).
É o que eu fazia olhando a grade, cena por cena (média de 5-10 trocas por vídeo nos lotes de 2026-12-21/22).

Uso:
  checar_anacronismos.py projetos/<pasta> [--permitir=galeao,pagode] [--limite=0.30] [--grade=saida.jpg]
  checar_anacronismos.py --grade-img grade.jpg [--colunas=6]   (testa uma grade 6xN já montada; tiles de 320x200)

Para cada cena animada (visual "animacao", arquivo visuais/cena_XXX.jpg) compara a imagem com o prompt da própria cena
e com uma lista de conceitos proibidos. Marca a cena quando um conceito proibido ganha do prompt e passa do limite.
Saída: lista "cena  conceito  nota" e, com --grade, uma folha só com as cenas marcadas para revisar.
--permitir tira conceitos da lista quando o tema pede (ex.: vídeo sobre Constantinopla otomana: minarete; Japão: samurai).
"""
import json
import sys
from pathlib import Path

from PIL import Image, ImageDraw

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))

# conceito -> descrição para o CLIP. Nomes curtos são os usados em --permitir.
PROIBIDOS = {
    "arranha_ceu": "modern skyscrapers and high-rise towers",
    "cidade_moderna": "a modern city skyline with lights and highways",
    "carro": "a modern car or truck",
    "tanque": "a modern military tank or armoured vehicle",
    "aviao": "an airplane or jet",
    "navio_moderno": "a modern steel warship or cargo ship",
    "galeao": "a galleon, a tall sailing ship with many masts and sails",
    "celular": "a person holding a smartphone with a glowing screen",
    "computador": "a laptop computer or computer screen",
    "postes": "electric power lines and poles",
    "turbina": "wind turbines",
    "torre_gotica": "a gothic cathedral with tall pointed spires",
    "minarete": "a mosque with minarets",
    "pagode": "a pagoda or Asian temple roof",
    "samurai": "a japanese samurai with a katana",
    "anime": "an anime girl face, manga style",
    "cowboy": "a man in a cowboy hat",
    "terno": "people in modern business suits",
    "vestido_noiva": "a bride in a white wedding dress",
    "casa_moderna": "a modern suburban house or apartment interior",
    "abajur": "a modern table lamp",
    "mapa_mundi": "a modern world map with all continents",
    "torre_eiffel": "the Eiffel Tower",
    "mascara_covid": "people wearing surgical face masks",
}
NEUTRO = ["a minimalist silhouette illustration", "a historical scene in silhouette art"]


def _clip():
    from automacao import relevancia
    return relevancia._carregar()


def _textos_emb(modelo, tok, textos):
    import torch
    with torch.no_grad():
        e = modelo.encode_text(tok(textos))
    return e / e.norm(dim=-1, keepdim=True)


def _imgs_emb(modelo, prep, imgs):
    import torch
    with torch.no_grad():
        e = modelo.encode_image(torch.stack([prep(i.convert("RGB")) for i in imgs]))
    return e / e.norm(dim=-1, keepdim=True)


def avaliar(imgs, prompts, permitir=(), limite=0.30):
    """imgs: lista de PIL; prompts: lista (texto da cena ou None). Devolve [(i, conceito, prob)] marcados."""
    modelo, prep, tok = _clip()
    nomes = [k for k in PROIBIDOS if k not in permitir]
    base = _textos_emb(modelo, tok, NEUTRO + [PROIBIDOS[k] for k in nomes])
    ei = _imgs_emb(modelo, prep, imgs)
    marcados = []
    for i, (e, p) in enumerate(zip(ei, prompts)):
        textos = base if not p else __import__("torch").cat([_textos_emb(modelo, tok, [p[:300]]), base])
        logits = 100 * e @ textos.T
        prob = logits.softmax(dim=-1)
        off = len(NEUTRO) + (1 if p else 0)
        j = int(prob[off:].argmax())
        pj = float(prob[off + j])
        ganha_prompt = (not p) or float(logits[off + j]) > float(logits[0]) - 0.5
        if pj >= limite and ganha_prompt:
            marcados.append((i, nomes[j], round(pj, 2)))
    return marcados


def _cenas_animadas(pasta):
    r = json.load(open(pasta / "roteiro.json", encoding="utf-8"))
    out = []
    for n, c in enumerate(r["cenas"], 1):
        f = pasta / "visuais" / f"cena_{n:03d}.jpg"
        if c.get("visual") == "animacao" and f.exists():
            out.append((n, f, c.get("prompt_animacao")))
    return out


def folha(itens, destino):
    W = Image.new("RGB", (6 * 320, ((len(itens) + 5) // 6) * 200 or 200), "black")
    d = ImageDraw.Draw(W)
    for k, (rotulo, im) in enumerate(itens):
        x, y = (k % 6) * 320, (k // 6) * 200
        W.paste(im.convert("RGB").resize((316, 178)), (x, y))
        d.text((x + 3, y + 182), rotulo, fill="yellow")
    W.save(destino)


def main():
    args = [a for a in sys.argv[1:] if not a.startswith("--")]
    opt = dict(a[2:].split("=", 1) for a in sys.argv[1:] if a.startswith("--") and "=" in a)
    permitir = set(filter(None, opt.get("permitir", "").split(",")))
    limite = float(opt.get("limite", 0.30))
    if "grade-img" in opt:
        g = Image.open(opt["grade-img"])
        cols = int(opt.get("colunas", 6))
        tiles = [g.crop((x * 320, y * 200, x * 320 + 316, y * 200 + 178))
                 for y in range(g.height // 200) for x in range(cols)]
        tiles = [t for t in tiles if t.convert("L").getextrema()[1] > 10]  # pula espaço vazio
        for i, nome, p in avaliar(tiles, [None] * len(tiles), permitir, limite):
            print(f"  cena {i + 1:>3}  {nome:<14} {p}")
        return
    pasta = Path(args[0])
    cenas = _cenas_animadas(pasta)
    imgs = [Image.open(f) for _, f, _ in cenas]
    marc = avaliar(imgs, [p for _, _, p in cenas], permitir, limite)
    for i, nome, p in marc:
        print(f"  cena {cenas[i][0]:>3}  {nome:<14} {p}")
    print(f"{pasta.name}: {len(marc)} de {len(cenas)} animações para revisar")
    if "grade" in opt and marc:
        folha([(f"{cenas[i][0]} {nome}", imgs[i]) for i, nome, _ in marc], opt["grade"])


if __name__ == "__main__":
    main()
