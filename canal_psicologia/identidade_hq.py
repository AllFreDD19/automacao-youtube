"""Perfil, banner e marca d'água do canal em estilo HQ (desenhos da arte_ia + letras Bangers).
python canal_psicologia/identidade_hq.py <pasta dos desenhos> <saida>"""
import sys
from pathlib import Path

from PIL import Image, ImageChops, ImageDraw, ImageFilter
RAIZ = Path(__file__).resolve().parents[1]


def perfil(img, saida, corte=(0, 0, 1, 1)):
    im = Image.open(img).convert("RGB")
    w, h = im.size
    im.crop((int(corte[0] * w), int(corte[1] * h), int(corte[2] * w), int(corte[3] * h))).resize((800, 800), Image.LANCZOS).save(saida)


def marca(img, saida, corte=(.1, .08, .92, .9)):
    """Só a bolha: círculo com fundo transparente, SEM borda nem aro (pedidos do dono)."""
    im = Image.open(img).convert("RGB")
    w = im.width
    im = im.crop(tuple(int(c * w) for c in corte)).resize((1200, 1200), Image.LANCZOS)
    m = Image.new("L", im.size, 0)
    ImageDraw.Draw(m).ellipse((8, 8, 1192, 1192), fill=255)
    im.putalpha(m)
    im.resize((300, 300), Image.LANCZOS).save(saida)


def banner(img, saida):
    """2560x1440; no celular só aparece o meio (1546x423): rostos e nome ficam nessa faixa."""
    from playwright.sync_api import sync_playwright
    sys.path.insert(0, str(RAIZ))
    from automacao.motion import render
    im = Image.open(img).convert("RGB")
    w, h = im.size
    cer = im.crop((int(.40 * w), 0, int(.62 * w), int(.27 * h)))  # o cérebro desenhado fica atrás do nome: cobre com a fumaça
    fumo = im.crop((int(.40 * w), int(.30 * h), int(.62 * w), int(.57 * h))).resize(cer.size).filter(ImageFilter.GaussianBlur(6))
    msk = Image.new("L", cer.size, 0)
    ImageDraw.Draw(msk).rectangle((26, -40, cer.width - 26, cer.height - 26), fill=255)
    im.paste(fumo, (int(.40 * w), 0), msk.filter(ImageFilter.GaussianBlur(12)))
    im = im.resize((1660, 949), Image.LANCZOS).filter(ImageFilter.UnsharpMask(2, 60, 2))
    luz = Image.new("L", (256, 144), 0)
    ImageDraw.Draw(luz).ellipse((48, 10, 208, 150), fill=150)
    luz = luz.filter(ImageFilter.GaussianBlur(26)).resize((2560, 1440), Image.BICUBIC)
    base = Image.composite(Image.new("RGB", (2560, 1440), (16, 66, 70)), Image.new("RGB", (2560, 1440), (3, 7, 10)), luz)
    m = Image.new("L", im.size, 0)
    ImageDraw.Draw(m).rectangle((90, 60, im.width - 90, im.height + 200), fill=255)
    cam = Image.new("RGB", base.size)
    cam.paste(im, (450, 424), m.filter(ImageFilter.GaussianBlur(36)))
    fim = Image.new("L", (1, 1440), 255)
    for y in range(1180, 1440):
        fim.putpixel((0, y), max(0, 255 - int((y - 1180) * 255 / 190)))
    cam = Image.composite(cam, Image.new("RGB", cam.size), fim.resize(cam.size))
    base = ImageChops.lighter(base, cam)  # o preto do desenho some no fundo, sem caixa em volta
    c = Image.open(Path(img).with_name("perfil_cerebro.png")).convert("RGB").resize((400, 400), Image.LANCZOS)
    m = Image.new("L", c.size, 0)
    ImageDraw.Draw(m).ellipse((36, 36, 364, 364), fill=255)
    base.paste(c, (1080, 85), m.filter(ImageFilter.GaussianBlur(14)))
    tmp = Path(saida).with_suffix(".tmp.png")
    base.save(tmp)
    html = f"""<style>@font-face{{font-family:B;src:url({(RAIZ / 'fontes' / 'Bangers-Regular.ttf').as_uri()})}}
    @font-face{{font-family:C;src:url({(RAIZ / 'fontes' / 'ComicNeue-Bold.ttf').as_uri()})}}
    body{{margin:0;width:2560px;height:1440px;background:url({tmp.resolve().as_uri()});position:relative;overflow:hidden}}
    #t{{position:absolute;left:780px;width:1000px;top:528px;text-align:center;font:182px/.94 B;color:#ffd21f;transform:rotate(-3deg);-webkit-text-stroke:22px #0a0a0a;paint-order:stroke fill;filter:drop-shadow(10px 11px 0 #b3201b)}}
    #s{{position:absolute;left:0;right:0;top:878px;text-align:center}}#s span{{background:#fff3c9;color:#17130c;border:4px solid #0a0a0a;box-shadow:7px 7px 0 rgba(0,0,0,.8);font:36px C;padding:6px 22px}}</style>
    <div id=t>SO WHY<br>DO WE?</div><div id=s><span>the science behind what you do</span></div>"""
    arq = Path(saida).with_suffix(".tmp.html")
    arq.write_text(html, encoding="utf-8")
    with sync_playwright() as p:
        n = p.chromium.launch(executable_path=render._chromium())
        pg = n.new_page(viewport={"width": 2560, "height": 1440})
        pg.goto(arq.resolve().as_uri())
        pg.evaluate("document.fonts.ready")
        pg.screenshot(path=str(saida))
        n.close()
    arq.unlink()
    tmp.unlink()


if __name__ == "__main__":
    a, s = Path(sys.argv[1]), Path(sys.argv[2])
    s.mkdir(parents=True, exist_ok=True)
    perfil(a / "perfil_cerebro.png", s / "2_foto_de_perfil_A_cerebro.png", (.06, .04, .94, .92))
    perfil(a / "perfil_rosto.png", s / "2_foto_de_perfil_B_rosto.png")
    marca(a / "perfil_cerebro.png", s / "3_marca_dagua_A_cerebro.png")
    marca(a / "perfil_rosto.png", s / "3_marca_dagua_B_rosto.png", (.12, 0, .92, .8))
    banner(a / "banner.png", s / "1_banner_2560x1440.png")
