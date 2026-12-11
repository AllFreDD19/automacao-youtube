"""reais_plano.py <pasta> <plano.py>: aplica as partes REAIS de um plano do canal coreano, depois do aplicar_plano:
  M  = {cena: nº da obra} ou {cena: (nº, 'projetos/pasta'|'proprio')} -> museus usar --de=... (padrão: M_DE ou
        projetos/coreano-acervo-arte)
  R  = {cena: (projeto, cena)}       -> copia uma imagem/vídeo REAL já usado em outro vídeo (com o crédito)
  V  = {cena: [nº do vídeo, seg]}    -> videos_arquivo usar --de=projetos/coreano-acervo-videos (ou V_DE)
  CP = {cena: (projeto, cena)}       -> copia a animação já pronta de outro vídeo (cena_XXX.jpg); se o projeto de
        origem tiver outra paleta, passe (projeto, cena, (sombra, meio, luz)) para recolorir (colorize + blend 0,75)."""
import json, shutil, subprocess, sys, importlib.util
from pathlib import Path
pasta, plano = Path(sys.argv[1]), sys.argv[2]
spec = importlib.util.spec_from_file_location("p", plano); m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
raiz = Path(__file__).resolve().parents[2]
M, V, CP = getattr(m, 'M', {}), getattr(m, 'V', {}), getattr(m, 'CP', {})
# M aceita também {cena: (nº, 'projetos/outra-pasta')} para obras de outro acervo; 'proprio' = acervo da própria pasta
grupos = {}
for cena, v in M.items():
    n, de = (v if isinstance(v, (list, tuple)) else (v, getattr(m, 'M_DE', 'projetos/coreano-acervo-arte')))
    grupos.setdefault(de, {})[cena] = n
for de, g in grupos.items():
    extra = [] if de == 'proprio' else ['--de=' + de]
    subprocess.run([sys.executable, '-m', 'automacao.museus', 'usar', str(pasta), json.dumps(g)] + extra,
                   cwd=raiz, check=False)
if V:
    subprocess.run([sys.executable, '-m', 'automacao.videos_arquivo', 'usar', str(pasta), json.dumps(V),
                    '--de=' + getattr(m, 'V_DE', 'projetos/coreano-acervo-videos')], cwd=raiz, check=False)
for cena, origem in CP.items():
    proj, sc = origem[0], origem[1]
    r = json.load(open(raiz / 'projetos' / proj / 'roteiro.json'))
    c = next(x for x in r['cenas'] if x['id'] == sc)
    src = raiz / 'projetos' / proj / c['visual_arquivo']
    dst = pasta / 'visuais' / f'cena_{cena:03d}.jpg'
    dst.parent.mkdir(exist_ok=True)
    if len(origem) > 2:
        from PIL import Image, ImageOps
        im = Image.open(src).convert('RGB')
        cor = ImageOps.colorize(ImageOps.autocontrast(im.convert('L')), *origem[2])
        Image.blend(im, cor, 0.75).save(dst, quality=93)
    else:
        shutil.copy(src, dst)
    print('copiada', cena, '<-', proj, sc)

R = getattr(m, 'R', {})
if R:
    rot = json.load(open(pasta / 'roteiro.json'))
    for cena, (proj, sc) in R.items():
        orig = next(x for x in json.load(open(raiz / 'projetos' / proj / 'roteiro.json'))['cenas'] if x['id'] == sc)
        src = raiz / 'projetos' / proj / orig['visual_arquivo']
        dest = f"visuais/cena_{cena:03d}_r{src.suffix}" if src.suffix == '.jpg' else f"visuais/cena_{cena:03d}_v{src.suffix}"
        (pasta / 'visuais').mkdir(exist_ok=True); shutil.copy(src, pasta / dest)
        c = next(x for x in rot['cenas'] if x['id'] == cena)
        for k in ('prompt_animacao', 'efeito', 'busca_wiki', 'busca_stock', 'busca_segura'): c.pop(k, None)
        c.update(visual='stock', visual_arquivo=dest, visual_tipo=orig.get('visual_tipo', 'imagem'), credito=orig.get('credito'))
        print('real copiada', cena, '<-', proj, sc)
    json.dump(rot, open(pasta / 'roteiro.json', 'w'), ensure_ascii=False, indent=1)
