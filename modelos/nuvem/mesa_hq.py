"""Prepara as peças da "mesa de HQ" (automacao/motion/mesa.js):
  fundo:    python modelos/nuvem/mesa_hq.py fundo <saida.png> <cerebro.png> a.png b.png ...   colagem dos NOSSOS desenhos (canal R) + emblema (canal G)
  recorte:  python modelos/nuvem/mesa_hq.py recorte a.png b.png            personagem em fundo branco -> a_rec.png (contorno creme + sombra já no arquivo)
  objeto:   igual ao recorte, para COISAS: tira também a sombra do chão
  separar:  python modelos/nuvem/mesa_hq.py separar trio.png               várias pessoas numa imagem -> trio_1_rec.png, trio_2_rec.png..."""
import sys

import cv2
import numpy as np
from PIL import Image, ImageFilter


def fundo(saida, cerebro, *imgs):
    W, H = 1920, 1080
    col = Image.new("L", (W, H), 90)
    rng = np.random.default_rng(4)
    for i in range(26):
        im = Image.open(imgs[i % len(imgs)]).convert("L")
        im.thumbnail((620, 460))
        im = im.crop((6, 6, im.width - 6, im.height - 6))
        q = Image.new("L", (im.width + 16, im.height + 16), 235)
        q.paste(im, (8, 8))
        m = Image.new("L", q.size, 255).rotate(a := float(rng.uniform(-28, 28)), expand=True)
        col.paste(q.rotate(a, expand=True), (int(rng.uniform(-200, W - 250)), int((i % 4) * 290 - 160 + rng.uniform(-60, 60))), m)
    c = np.asarray(col.filter(ImageFilter.GaussianBlur(1.4))).astype("float32")
    c = np.digitize(c, [42, 88, 145, 200]) * 60.0  # 5 tons chapados: vira estampa, não foto
    b = cv2.resize(cv2.imread(cerebro), (900, 900))
    hsv = cv2.cvtColor(b, cv2.COLOR_BGR2HSV)
    quente = (((hsv[..., 0] < 26) | (hsv[..., 0] > 170)) & (hsv[..., 1] > 80) & (hsv[..., 2] > 42)).astype("uint8")
    quente = cv2.morphologyEx(quente, cv2.MORPH_CLOSE, np.ones((15, 15), "uint8"))
    n, rot, est, _ = cv2.connectedComponentsWithStats(quente)
    corpo = (rot == 1 + est[1:, 4].argmax()).astype("uint8")
    cont, _ = cv2.findContours(corpo, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_NONE)
    corpo = cv2.drawContours(np.zeros_like(corpo), cont, -1, 1, -1)
    el = cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (41, 41))
    corpo = cv2.morphologyEx(cv2.morphologyEx(corpo, cv2.MORPH_CLOSE, el), cv2.MORPH_OPEN, el)  # tira as faíscas do contorno
    corpo = (cv2.GaussianBlur(corpo.astype('float32'), (0, 0), 7) > .5).astype('uint8')
    tinta = ((cv2.GaussianBlur(b, (0, 0), 2).max(axis=2) < 92) & (corpo > 0)).astype("uint8")
    tinta = (cv2.GaussianBlur(cv2.medianBlur(tinta, 9).astype('float32'), (0, 0), 3) > .5).astype('uint8')
    emb = np.maximum(tinta, cv2.morphologyEx(corpo, cv2.MORPH_GRADIENT, np.ones((17, 17), "uint8"))) * 255
    e = np.zeros((H, W), "uint8")
    e[90:990, 510:1410] = cv2.GaussianBlur(emb, (0, 0), 1.2)
    cor = np.zeros((H, W), "uint8")
    cor[90:990, 510:1410] = corpo * 255
    cv2.imwrite(saida, cv2.merge([cor, e, cv2.GaussianBlur(c, (0, 0), .8).astype("uint8")]))


def acabar(rgba, saida):
    m = 46
    im = Image.new("RGBA", (rgba.width + 2 * m, rgba.height + 2 * m))
    im.paste(rgba, (m, m))
    if (np.asarray(rgba)[-3:, :, 3] > 200).mean() > .3:
        im = im.crop((0, 0, im.width, rgba.height + m - 2))  # corpo cortado embaixo: sem contorno na base
    a = np.asarray(im.getchannel("A"))
    k = cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (13, 13))
    borda = Image.fromarray(cv2.GaussianBlur(cv2.dilate(a, k), (0, 0), 1))
    som = cv2.GaussianBlur(cv2.dilate(a, k), (0, 0), 3) * .55
    som = Image.fromarray(cv2.warpAffine(som, np.float32([[1, 0, 16], [0, 1, 20]]), im.size).astype("uint8"))
    out = Image.composite(Image.new("RGBA", im.size, (0, 0, 0, 255)), Image.new("RGBA", im.size), som)
    out.putalpha(som)
    out.alpha_composite(Image.merge("RGBA", (*Image.new("RGB", im.size, (250, 238, 208)).split(), borda)))
    out.alpha_composite(im)
    out.save(saida)
    print(saida, out.size)


def _sem_fundo(arq, sombra=False):
    from rembg import new_session, remove  # isnet leve
    global S
    S = globals().get("S") or new_session("isnet-general-use")
    im = Image.open(arq).convert("RGB")
    ia = np.asarray(remove(im, session=S, only_mask=True))
    a = np.asarray(im)
    claro = (a.min(axis=2) > 226).astype("uint8")  # branco ligado à borda = fundo com certeza (o contorno de tinta segura)
    if sombra:  # coisa com traço fechado: a sombra do chão também é fundo; só o traço preto segura
        claro = cv2.erode((cv2.GaussianBlur(a, (0, 0), 1).max(axis=2) > 78).astype("uint8"), np.ones((5, 5), "uint8"))
    _, rot = cv2.connectedComponents(claro)
    fora = np.isin(rot, [x for x in np.unique(np.concatenate([rot[0], rot[:, 0], rot[:, -1]])) if x])
    if sombra:
        fora = cv2.dilate(fora.astype("uint8"), np.ones((5, 5), "uint8")) > 0
    if fora.mean() > .2:
        alfa = np.where(fora | ((ia < 40) & (claro > 0)), 0, 255).astype("uint8")
        alfa = cv2.GaussianBlur(cv2.erode(alfa, np.ones((3, 3), "uint8")), (0, 0), .8)
    else:
        alfa = ia
    r = im.convert("RGBA")
    r.putalpha(Image.fromarray(alfa))
    return r


if __name__ == "__main__":
    modo, *arqs = sys.argv[1:]
    if modo == "fundo":
        fundo(*arqs)
    for arq in arqs if modo != "fundo" else []:
        r = _sem_fundo(arq, modo == "objeto")
        if modo in ("recorte", "objeto"):
            al = np.asarray(r.getchannel("A"))  # migalhas soltas fora
            n, rot, est, _ = cv2.connectedComponentsWithStats((al > 60).astype("uint8"))
            bons = [i for i in range(1, n) if est[i, 4] > .05 * est[1:, 4].max()]
            r.putalpha(Image.fromarray(np.where(np.isin(rot, bons), al, 0).astype("uint8")))
            acabar(r.crop(r.getchannel("A").point(lambda v: 255 if v > 60 else 0).getbbox()), arq.replace(".png", "_rec.png"))
        else:
            al = np.asarray(r.getchannel("A"))
            n, rot, est, _ = cv2.connectedComponentsWithStats((al > 60).astype("uint8"))
            for j, i in enumerate(sorted([i for i in range(1, n) if est[i, 4] > al.size * .02], key=lambda i: est[i, 0]), 1):
                x, y, w, h = est[i, :4]
                p = r.crop((x, y, x + w, y + h))
                p.putalpha(Image.fromarray(np.where(rot[y:y + h, x:x + w] == i, al[y:y + h, x:x + w], 0).astype("uint8")))
                acabar(p, arq.replace(".png", f"_{j}_rec.png"))
