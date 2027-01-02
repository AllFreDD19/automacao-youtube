"""Motion graphics por código: cenas HTML/SVG animadas, gravadas quadro a quadro pelo Chromium e juntadas pelo FFmpeg.

Pedido do dono (2026-12-22): chegar no nível do vídeo de referência "O Universo é Mental" (personagens vetoriais,
diagramas que acendem no tempo da fala, ícones com brilho). Estilo completo no Le Disciple; no Impérios e no coreano,
os mesmos modelos nos trechos de explicação.

Entrada, na pasta do projeto:
  narracao_usuario.mp3   (rodar voz <canal> roteiro.txt)
  palavras.json          (python -m automacao.transcrever narracao_usuario.mp3 palavras.json <idioma>)
  storyboard.json        {"paleta": "disciple", "musica": "sereno", "destaques": [...], "cenas": [
                            {"modelo": "titulo", "ate": "filtres de Socrate", "params": {...},
                             "ev": {"luz0": "vérité"}} ...]}
  "ate" = trecho da fala em que a cena termina; "ev" = momentos internos, também por trecho da fala (o tempo exato vem
  do palavras.json). Modelos e parâmetros: ver palco.html (MODELOS.*).

Uso:
  python -m automacao.motion.render <pasta>                 vídeo inteiro -> <pasta>/motion.mp4
  python -m automacao.motion.render <pasta> --amostras      um quadro no meio de cada cena -> <pasta>/amostras/
  python -m automacao.motion.render <pasta> --de 10 --ate 20
"""
import argparse
import glob
import json
import re
import subprocess
import sys
import time
import unicodedata
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
from automacao import config  # noqa: E402

PALCO = Path(__file__).with_name("palco.html")


def _norm(s):
    s = unicodedata.normalize("NFD", s.lower())
    s = "".join(c for c in s if unicodedata.category(c) != "Mn")
    return re.sub(r"[^a-z0-9\u3131-\ud7a3']+", "", s.replace("’", "'"))


def _achar(palavras, trecho, desde):
    """Índice da 1a e da última palavra do trecho, procurando a partir de 'desde'."""
    alvo = [_norm(w) for w in trecho.split() if _norm(w)]
    nomes = [_norm(p["w"]) for p in palavras]
    for i in range(desde, len(nomes) - len(alvo) + 1):
        if all(nomes[i + j] == alvo[j] or nomes[i + j].endswith(alvo[j]) for j in range(len(alvo))):
            return i, i + len(alvo) - 1
    raise SystemExit(f"Trecho não encontrado na fala (a partir da palavra {desde}): {trecho!r}")


def _chave(s):
    return re.sub(r"[^a-z0-9\u3131-\ud7a3]", "", _norm(s))


def com_texto_do_roteiro(palavras, texto):
    """Troca as palavras do Whisper pelas do roteiro (ele ouve 'Utah' no lugar de 'Utile'), mantendo os tempos.
    O Whisper separa "l'appelle" e "Es-tu" em duas: o roteiro é quebrado do mesmo jeito só para alinhar."""
    from difflib import SequenceMatcher
    orig = texto.replace("«", " ").replace("»", " ").split()
    subs, dono = [], []
    for i, tok in enumerate(orig):
        for parte in re.split(r"(?<=['’])|(?=-)", tok):
            if _chave(parte):
                subs.append(_chave(parte))
                dono.append(i)
    wk = [_chave(p["w"]) for p in palavras]
    tempos = [None] * len(subs)
    for op, a1, a2, b1, b2 in SequenceMatcher(None, wk, subs, autojunk=False).get_opcodes():
        if op == "equal":
            for j in range(b2 - b1):
                tempos[b1 + j] = (palavras[a1 + j]["s"], palavras[a1 + j]["e"])
        elif b2 > b1:  # trecho diferente: reparte o tempo do Whisper entre as palavras do roteiro
            s = palavras[a1]["s"] if a1 < len(palavras) else palavras[-1]["e"]
            e = palavras[a2 - 1]["e"] if a2 > a1 else s
            passo = (e - s) / (b2 - b1)
            for j in range(b2 - b1):
                tempos[b1 + j] = (s + j * passo, s + (j + 1) * passo)
    out = []
    for i, tok in enumerate(orig):
        ts = [tempos[j] for j in range(len(subs)) if dono[j] == i and tempos[j]]
        if ts:
            out.append({"w": tok, "s": round(min(t[0] for t in ts), 3), "e": round(max(t[1] for t in ts), 3)})
    return out


def _legendas(palavras, destaques, max_palavras=6):
    dest = {_norm(d) for d in destaques}
    blocos, atual = [], []
    for i, p in enumerate(palavras):
        atual.append(p)
        prox = palavras[i + 1] if i + 1 < len(palavras) else None
        fim_frase = re.search(r"[.,;:!?»]$", p["w"])
        if fim_frase or len(atual) >= max_palavras or prox is None or prox["s"] - p["e"] > 0.35:
            blocos.append(atual)
            atual = []
    out = []
    for i, b in enumerate(blocos):
        fim = blocos[i + 1][0]["s"] if i + 1 < len(blocos) else b[-1]["e"] + 0.6
        html = " ".join(f"<b>{p['w']}</b>" if _norm(p["w"]) in dest else p["w"] for p in b)
        out.append({"t0": b[0]["s"], "t1": min(fim, b[-1]["e"] + 0.8), "html": html.replace("«", "").replace("»", "").strip()})
    return out


def _duracao(arq):
    r = subprocess.run([config.ffprobe(), "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", str(arq)],
                       capture_output=True, text=True, check=True)
    return float(r.stdout.strip())


from .vida import vida  # noqa: E402  (piscar, respirar)


def _quadro_arte(pasta, q):
    """Põe o endereço das imagens do quadro e cria (uma vez) o mapa de profundidade usado na paralaxe."""
    q = dict(q)
    for img, prof in (("img", "d"), ("img2", "d2")):
        if not q.get(img):
            continue
        arq = (pasta / q[img]).resolve()
        mapa = arq.with_name(arq.stem + "_prof.png")
        if not mapa.exists() or mapa.stat().st_mtime < arq.stat().st_mtime:
            from PIL import Image
            from automacao import paralaxe
            im = Image.open(arq).convert("RGB")
            Image.fromarray((paralaxe.profundidade(im) * 255).astype("uint8")).convert("RGB").save(mapa)
        q[img], q[prof] = arq.as_uri(), mapa.as_uri()
        q["vida" if img == "img" else "vida2"] = vida(arq)
    return q


def _recorte(pasta, q):
    q = dict(q)
    for k, v in (("img", "vida"), ("img2", "vida2")):
        if q.get(k):
            arq = (pasta / q[k]).resolve()
            if k == "img":
                from PIL import Image
                w, h = Image.open(arq).size
                q["asp"] = w / h
            if not q.get("obj"):
                q[v] = vida(arq)
            q[k] = arq.as_uri()
    return q


def montar_dados(pasta):
    sb = json.loads((pasta / "storyboard.json").read_text(encoding="utf-8"))
    arq = pasta / "palavras.json"
    if not arq.exists():  # tempo exato vindo do Edge TTS (rodar voz grava narracao_usuario_palavras.json)
        arq = pasta / "narracao_usuario_palavras.json"
    palavras = json.loads(arq.read_text(encoding="utf-8"))
    roteiro = pasta / sb.get("roteiro", "roteiro.txt")
    if roteiro.exists():
        palavras = com_texto_do_roteiro(palavras, roteiro.read_text(encoding="utf-8"))
    total = _duracao(pasta / "narracao_usuario.mp3")
    cenas, idx, t0 = [], 0, 0.0
    for n, c in enumerate(sb["cenas"]):
        ultima = n == len(sb["cenas"]) - 1
        if ultima and not c.get("ate"):
            t1, fim_idx = total + 1.2, len(palavras)
        else:
            _, fim_idx = _achar(palavras, c["ate"], idx)
            t1 = palavras[fim_idx]["e"] + 0.15
            # pergunta e título SEGURAM a tela durante o silêncio seguinte ([pausa] depois da pergunta/título):
            # o espectador tem um respiro para ler/pensar (dono, 2026-12-23: "ritmo muito rápido")
            if (c["modelo"] in ("pergunta", "titulo") or c.get("segurar")) and fim_idx + 1 < len(palavras):
                prox = palavras[fim_idx + 1]
                # o Whisper às vezes estica a palavra seguinte por cima do silêncio: começo real ~ fim - 0,35 s
                inicio = prox["e"] - 0.35 if prox["e"] - prox["s"] > 1.0 else prox["s"]
                # ...ou põe a palavra seguinte ANTES do silêncio, solta ("The" ... 2 s ... "plan")
                if c.get("segurar") != "exato" and fim_idx + 2 < len(palavras) and palavras[fim_idx + 2]["s"] - prox["e"] > 0.8:
                    inicio = palavras[fim_idx + 2]["s"] - 0.3
                t1 = max(t1, inicio - 0.12)
            if ultima:
                t1 = max(t1, total + 1.2)
        ev = {}
        for nome, trecho in (c.get("ev") or {}).items():
            if isinstance(trecho, (int, float)):
                ev[nome] = float(trecho)
            else:
                i, _ = _achar(palavras, trecho, idx)
                ev[nome] = round(palavras[i]["s"] - t0, 3)
        params = dict(c.get("params") or {})
        for chave_img in ("imagem", "mapa", "topo", "textura_dia", "textura_noite"):
            if params.get(chave_img) and not str(params[chave_img]).startswith(("http", "file:")):
                arq = (pasta / params[chave_img]).resolve()
                if chave_img in ("mapa", "topo") and "geo" not in params and arq.with_suffix(".json").exists():
                    params["geo"] = json.loads(arq.with_suffix(".json").read_text(encoding="utf-8"))
                params[chave_img] = arq.as_uri()
        if c["modelo"] in ("hq", "desenho"):  # desenhos da arte_ia: caminho e mapa de profundidade de cada um
            params["quadros"] = [_quadro_arte(pasta, q) for q in params["quadros"]]
        elif c["modelo"].startswith("hq_"):
            params = _quadro_arte(pasta, params)
            for chave_img in ("navio", "onda") + (("fundo",) if "/" in str(params.get("fundo", "")) else ()):  # recortes com fundo transparente (modelos/nuvem/recortar_hq.py)
                if params.get(chave_img):
                    params[chave_img] = (pasta / params[chave_img]).resolve().as_uri()
            if params.get("camadas"):  # hq_mesa: quadro tem profundidade; recorte é PNG transparente
                params["camadas"] = [_quadro_arte(pasta, q) if q["t"] == "quadro" else
                                     _recorte(pasta, q)
                                     for q in params["camadas"]]
            params["itens"] = [dict(o, **({"img": (pasta / o["img"]).resolve().as_uri()} if o.get("img") else {}))
                               for o in params.get("itens", [])]
        fala = [{"w": w["w"], "s": round(w["s"] - t0, 3), "e": round(w["e"] - t0, 3)}
                for w in palavras[idx:fim_idx + 1]] if not (ultima and not c.get("ate")) else \
               [{"w": w["w"], "s": round(w["s"] - t0, 3), "e": round(w["e"] - t0, 3)} for w in palavras[idx:]]
        if c["modelo"].startswith("hq"):
            _tempo_de_leitura(ev, t1 - t0)
        cena = {"modelo": c["modelo"], "t0": round(t0, 3), "t1": round(t1, 3), "params": params, "ev": ev, "fala": fala}
        for chave in ("trans", "iris", "foco", "climax", "sfx", "camera", "reenquadrar", "cita"):
            if chave in c:
                cena[chave] = c[chave]
        cenas.append(cena)
        t0, idx = t1, fim_idx + 1
    escolher_transicoes(cenas, sb.get("paleta"))
    return {"paleta": sb.get("paleta", "disciple"), "fonte": sb.get("fonte"), "cenas": cenas,
            "legendas": _legendas(palavras, sb.get("destaques", [])) if sb.get("legenda", True) else []}, sb, total


def _tempo_de_leitura(ev, dur, leitura=1.7, antes=0.75, entre=0.5):
    """A letra que chega no fim da cena sumia ~0,5 s depois de pousar (vídeo 6, 2027-01-02). Os últimos momentos entram até
    `antes` s antes da fala para sobrar `leitura` s, sem encostar no momento anterior."""
    nomes = sorted(ev, key=ev.get)
    if not nomes:
        return
    ult = nomes[-1]
    piso = ev[nomes[-2]] + entre if len(nomes) > 1 else 0.25
    alvo = max(dur - leitura, ev[ult] - antes, piso)
    ev[ult] = round(min(ev[ult], alvo), 3)


def escolher_transicoes(cenas, paleta):
    """Transição de cada cena quando o storyboard não diz (2026-12-24, guia de ofício do HyperFrames): 3 a 5 tipos,
    cada um com motivo; mudança de mundo (paleta) nunca é fusão; título atravessa (zoom); pergunta abre em íris a partir
    do "?"; depois da pergunta, passada rápida; no resto, corte seco na maioria, com fusão, whip e dip alternados."""
    # 2026-12-25: a referência ("O Universo é Mental") troca de cena quase sempre por CORTE SECO (~5 por minuto,
    # mais os reenquadramentos); fusão em toda troca deixava o ritmo mole. Agora o corte é o padrão.
    ciclo, n = ["corte", "fusao", "corte", "whip", "corte", "circulo", "corte", "dip"], 0  # circulo: Kurzgesagt
    for i, c in enumerate(cenas):
        if i == 0 or c.get("trans"):
            continue
        ant = cenas[i - 1]
        pal = (c["params"].get("paleta") or paleta), (ant["params"].get("paleta") or paleta)
        if ant["modelo"] == "globo" and c["modelo"] in ("mapa", "paisagem"):
            c["trans"] = "mergulho"  # do espaço para o chão (2026-12-27)
        elif c["modelo"] in ("titulo", "apresentacao"):
            c["trans"] = "zoom"
        elif c["modelo"] == "pergunta":
            c["trans"], c["iris"] = "iris", c.get("iris") or [960, 400]
        elif ant["modelo"] == "pergunta":
            c["trans"] = "whip"
        elif pal[0] != pal[1]:
            c["trans"] = "whip" if i % 2 else "dip"
        elif c["modelo"] == "encerramento" or (c["modelo"] == ant["modelo"] == "cena_personagem"):
            c["trans"] = "fusao"
        else:
            c["trans"] = ciclo[n % len(ciclo)]
            n += 1


def _chromium():
    exe = glob.glob("/opt/pw-browsers/chromium-*/chrome-linux64/chrome")
    return exe[0] if exe else None  # no Windows: o do `playwright install chromium`


def _abrir(p, dados):
    navegador = p.chromium.launch(executable_path=_chromium(), args=["--allow-file-access-from-files", "--max-active-webgl-contexts=64"])
    pagina = navegador.new_page(viewport={"width": 1920, "height": 1080})
    pagina.add_init_script("""window.GLS=[];const _gc=HTMLCanvasElement.prototype.getContext;
      HTMLCanvasElement.prototype.getContext=function(t,...a){const g=_gc.call(this,t,...a);if(t==='webgl')GLS.push(g);return g}""")
    pagina.goto(PALCO.resolve().as_uri())
    pagina.evaluate("d => iniciar(d)", dados)
    return navegador, pagina


def _gl_perdido(pagina):
    """O Chromium às vezes perde o contexto WebGL no meio do render e a cena sai sem desenho (visto em 2026-12-31: 2 de 100)."""
    return pagina.evaluate("GLS.some(g=>!g||g.isContextLost())")


def amostras(pasta, dados):
    from playwright.sync_api import sync_playwright
    saida = pasta / "amostras"
    saida.mkdir(exist_ok=True)
    with sync_playwright() as p:
        nav, pg = _abrir(p, dados)
        for i, c in enumerate(dados["cenas"]):
            for nome, f in (("a", 0.45), ("b", 0.9)):
                t = c["t0"] + (c["t1"] - c["t0"]) * f
                pg.evaluate(f"quadro({t})")
                pg.screenshot(path=str(saida / f"cena_{i + 1:02d}{nome}.jpg"), type="jpeg", quality=85)
        nav.close()
    print(f"amostras em {saida}")


def _musica(nome):
    faixas = sorted(glob.glob(str(config.PASTA_MUSICAS / nome / "*.mp3")))
    return faixas[0] if faixas else None


def golpes(cenas):
    """HQ: onde a fala passa de 6 s sem nada novo na tela, marca golpes de câmera (palco.html) para a imagem não cansar."""
    for c in cenas:
        if not c["modelo"].startswith("hq") or "golpes" in c:
            continue
        dur = c["t1"] - c["t0"]
        ts = [0.0, *sorted(min(max(v, 0), dur) for v in c["ev"].values()), dur]
        c["golpes"] = []
        for a, b in zip(ts, ts[1:]):
            if b - a > 6 or (b - a > 5 and len(ts) == 2):
                n = int((b - a) // 5) or 1
                c["golpes"] += [round(a + (b - a) * (j + 1) / (n + 1), 2) for j in range(n)]


def _trilha(pasta, sb, dados):
    from . import trilha
    fim, t0, partes = dados["cenas"][-1]["t1"], 0.0, []
    limites = {c.get("ate"): d["t1"] for c, d in reversed(list(zip(sb["cenas"], dados["cenas"])))}  # (repetida: vale a primeira) troca sempre em virada de cena
    for x in sb["trilha"]:
        t1 = limites[x["ate"]] if x.get("ate") else fim
        partes.append((config.PASTA_MUSICAS / f"{x['faixa']}.mp3", t0, t1, x.get("ganho", 0)))
        t0 = t1
    return trilha.montar(partes, pasta / "trilha.wav", fim), [p[0] for p in partes]


def renderizar(pasta, dados, sb, total, de=0.0, ate=None, fps=30):
    from playwright.sync_api import sync_playwright
    ate = ate or (dados["cenas"][-1]["t1"])
    destino = pasta / ("motion.mp4" if de == 0 and ate >= dados["cenas"][-1]["t1"] else f"motion_{int(de)}_{int(ate)}.mp4")
    mudo = pasta / "motion_mudo.mp4"
    n = int((ate - de) * fps)
    ff = subprocess.Popen([config.ffmpeg(), "-y", "-v", "error", "-f", "image2pipe", "-framerate", str(fps), "-c:v", "mjpeg",
                           "-i", "-", "-c:v", "libx264", "-preset", "medium", "-crf", "19", "-pix_fmt", "yuv420p",
                           str(mudo)], stdin=subprocess.PIPE)
    t_ini = time.time()
    with sync_playwright() as p:
        nav, pg = _abrir(p, dados)
        gasto = {}  # segundos de render por cena (2026-12-26: base de tempo por modelo)
        for i in range(n):
            t0q = time.time()
            pg.evaluate(f"quadro({de + i / fps})")
            ff.stdin.write(pg.screenshot(type="jpeg", quality=93))
            tq = de + i / fps
            ci = next((j for j, c in enumerate(dados["cenas"]) if c["t0"] <= tq < c["t1"]), len(dados["cenas"]) - 1)
            gasto[ci] = gasto.get(ci, 0.0) + time.time() - t0q
            if i % (fps * 10) == 0:
                print(f"  {i / fps:.0f}/{(ate - de):.0f} s ({i / max(time.time() - t_ini, .01):.1f} quadros/s)", flush=True)
        dados["sons_tela"] = pg.evaluate("Object.values(SONS)")  # passos, saltos, entradas e saídas
        por_cena = [{"cena": j + 1, "modelo": dados["cenas"][j]["modelo"],
                     "duracao_s": round(dados["cenas"][j]["t1"] - dados["cenas"][j]["t0"], 2),
                     "render_s": round(g, 1)} for j, g in sorted(gasto.items())]
        (pasta / "tempo_render.json").write_text(json.dumps({"total_s": round(time.time() - t_ini, 1), "cenas": por_cena},
                                                            ensure_ascii=False, indent=1), encoding="utf-8")
        nav.close()
    ff.stdin.close()
    ff.wait()
    juntar_audio(pasta, dados, sb, mudo, destino, de, ate)
    print(f"pronto: {destino} ({time.time() - t_ini:.0f} s)")


def _digital(dados, i):
    """Impressão digital da cena (ela, a anterior por causa da transição, e as legendas dela)."""
    import hashlib
    c = dados["cenas"][i]
    leg = [x for x in dados["legendas"] if c["t0"] - 1 < (x.get("s", x.get("t0", 0)) if isinstance(x, dict) else x[0]) < c["t1"] + 1]
    ant = {k: v for k, v in dados["cenas"][i - 1].items() if k != "trans"} if i else None
    return hashlib.md5(json.dumps([c, ant, leg, dados.get("paleta"), dados.get("fonte")], sort_keys=True).encode()).hexdigest()[:10]


def _operario(pasta, dados, fila, fps):
    """Um navegador que pega cenas da fila e grava cada uma num mp4 próprio (partes/)."""
    from playwright.sync_api import sync_playwright
    with sync_playwright() as p:
        nav, pg, feitas, tentou = None, None, 0, {}
        while True:
            try:
                i = fila.get(timeout=2)
            except Exception:
                break
            if nav is None or feitas >= 6:  # navegador novo de tempos em tempos: solta memória e superfícies WebGL
                if nav:
                    nav.close()
                nav, pg = _abrir(p, dados)
                feitas = 0
            feitas += 1
            c, t = dados["cenas"][i], time.time()
            q0, q1 = round(c["t0"] * fps), round(c["t1"] * fps)
            base = pasta / "partes" / f"c{i:03d}_{_digital(dados, i)}"
            tmp = base.with_suffix(".tmp.mp4")
            ff = subprocess.Popen([config.ffmpeg(), "-y", "-v", "error", "-f", "image2pipe", "-framerate", str(fps), "-c:v", "mjpeg", "-i", "-",
                                   "-c:v", "libx264", "-preset", "medium", "-crf", "19", "-pix_fmt", "yuv420p", "-threads", "2", str(tmp)],
                                  stdin=subprocess.PIPE)
            pg.evaluate("for(const k in SONS)delete SONS[k]")
            for q in range(q0, q1):
                pg.evaluate(f"quadro({q / fps})")
                ff.stdin.write(pg.screenshot(type="jpeg", quality=93))
            base.with_suffix(".json").write_text(json.dumps(pg.evaluate("Object.values(SONS)")))
            ff.stdin.close()
            ff.wait()
            if _gl_perdido(pg):
                tentou[i] = tentou.get(i, 0) + 1
                print(f"  cena {i:3d}: WebGL perdido, refazendo ({tentou[i]})", flush=True)
                nav.close()
                nav = None
                tmp.unlink()
                if tentou[i] < 4:
                    fila.put(i)
                continue
            tmp.rename(base.with_suffix(".mp4"))
            print(f"  cena {i:3d} {c['modelo']:<12} {(q1 - q0) / fps:5.1f} s em {time.time() - t:4.0f} s", flush=True)
        if nav:
            nav.close()


def render_partes(pasta, dados, sb, operarios=3, refazer="", so=None, fps=30):
    """Render por cena com cache (2026-12-30): várias cenas ao mesmo tempo, continua de onde parou, refaz só o que mudou."""
    import multiprocessing as mp
    t_ini = time.time()
    (pasta / "partes").mkdir(exist_ok=True)
    N = len(dados["cenas"])
    marc = set(range(N)) if refazer == "tudo" else {int(x) for x in refazer.split(",") if x}
    arqs = [pasta / "partes" / f"c{i:03d}_{_digital(dados, i)}.mp4" for i in range(N)]
    falta = [i for i in range(N) if (so is None or i in so) and (i in marc or not arqs[i].exists())]
    print(f"  {len(falta)} de {N} cenas para renderizar")
    fila = mp.Queue()
    for i in sorted(falta, key=lambda i: dados["cenas"][i]["t0"] - dados["cenas"][i]["t1"]):
        fila.put(i)
    ps = [mp.Process(target=_operario, args=(pasta, dados, fila, fps)) for _ in range(min(operarios, len(falta)))]
    [x.start() for x in ps]
    [x.join() for x in ps]
    if so is not None:
        return
    faltou = [i for i in range(N) if not arqs[i].exists()]
    if faltou:
        sys.exit(f"cenas sem vídeo: {faltou} (rodar de novo)")
    for velho in (pasta / "partes").glob("c*"):
        if velho.with_suffix(".mp4") not in arqs:
            velho.unlink()
    lista = pasta / "partes" / "lista.txt"
    lista.write_text("".join(f"file '{a.name}'\n" for a in arqs))
    mudo = pasta / "motion_mudo.mp4"
    subprocess.run([config.ffmpeg(), "-y", "-v", "error", "-f", "concat", "-safe", "0", "-i", str(lista), "-c", "copy", str(mudo)], check=True)
    dados["sons_tela"] = [list(x) for x in sorted({tuple(z) for a in arqs for z in json.loads(a.with_suffix(".json").read_text())})]
    juntar_audio(pasta, dados, sb, mudo, pasta / "motion.mp4", 0.0, dados["cenas"][-1]["t1"])
    print(f"pronto: {pasta / 'motion.mp4'} ({time.time() - t_ini:.0f} s)")


def volume_final(video, alvo=-15.0):
    """Sobe (ou desce) o som pronto até perto de -15 LUFS, com limitador: o YouTube não aumenta vídeo baixo (2026-12-31)."""
    r = subprocess.run([config.ffmpeg(), "-nostats", "-i", str(video), "-vn", "-af", "ebur128=framelog=quiet", "-f", "null", "-"],
                       capture_output=True, text=True).stderr
    ganho = alvo - float(re.findall(r"I:\s+(-?[\d.]+) LUFS", r)[-1])
    tmp = Path(video).with_suffix(".vol.mp4")
    subprocess.run([config.ffmpeg(), "-y", "-v", "error", "-i", str(video), "-c:v", "copy", "-af",
                    f"volume={ganho:.2f}dB,alimiter=limit=0.84:attack=4:release=90:level=false", "-ar", "48000", "-c:a", "aac", "-b:a", "192k", str(tmp)], check=True)
    tmp.replace(video)
    print(f"  volume final: {ganho:+.1f} dB (alvo {alvo} LUFS)")


def juntar_audio(pasta, dados, sb, mudo, destino, de, ate):
    # áudio: narração + música baixa (sem música no Impérios só se o storyboard disser "nenhuma")
    cmd = [config.ffmpeg(), "-y", "-v", "error", "-i", str(mudo), "-ss", str(de), "-t", str(ate - de),
           "-i", str(pasta / "narracao_usuario.mp3")]
    faixa = _musica(sb.get("musica", "sereno")) if sb.get("musica") != "nenhuma" else None
    creditos = [Path(faixa)] if faixa else []
    if sb.get("trilha"):  # várias faixas, uma por parte (trilha.py)
        faixa, creditos = _trilha(pasta, sb, dados)
    # efeitos sonoros nas ações da tela (2026-12-24): uma faixa só, montada por automacao/motion/sons.py
    sfx = None
    if sb.get("sfx", True):
        from . import sons
        sfx = sons.montar(dados, pasta / "sfx.wav", de, ate)
    # a narração ganha uma cauda de silêncio: sem ela o -shortest cortava a música seca 0,4 s depois da última palavra
    entradas, rotulos, filtros = 2, ["[n]"], ["[1:a]apad=pad_dur=2[n]"]
    if faixa:
        cmd += (["-ss", str(de)] if sb.get("trilha") else ["-stream_loop", "-1"]) + ["-i", str(faixa)]
        filtros.append(f"[{entradas}:a]volume={sb.get('volume_musica', 1.0 if sb.get('trilha') else 0.10)},afade=t=out:st={max(ate - de - 2, 0)}:d=2[m0]")
        if sb.get("musica_presente"):  # 2026-12-30 (dono: "saiu sem música", estava a 7%): alta, recua só de leve sob a voz
            filtros.append("[n]asplit[voz][chave];[m0][chave]sidechaincompress=threshold=0.03:ratio=2.2:attack=60:release=500[m]")
            rotulos[0] = "[voz]"
        else:
            filtros[-1] = filtros[-1].replace("[m0]", "[m]")
        rotulos.append("[m]")
        entradas += 1
    if sfx:
        cmd += ["-i", str(sfx)]
        filtros.append(f"[{entradas}:a]volume={sb.get('ganho_sfx', 0)}dB[fx]")
        rotulos.append("[fx]")
        entradas += 1
    if len(rotulos) > 1:
        filtros.append("".join(rotulos) + f"amix=inputs={len(rotulos)}:duration=first:normalize=0,"
                       "alimiter=limit=0.89:level=false[a]")
        cmd += ["-filter_complex", ";".join(filtros), "-map", "0:v", "-map", "[a]"]
    else:
        cmd += ["-filter_complex", filtros[0], "-map", "0:v", "-map", "[n]"]
    cmd += ["-c:v", "copy", "-c:a", "aac", "-b:a", "192k", "-shortest", str(destino)]
    subprocess.run(cmd, check=True)
    mudo.unlink(missing_ok=True)
    volume_final(destino)
    if faixa:
        txt = [f.with_suffix(".txt").read_text(encoding="utf-8") if f.with_suffix(".txt").exists() else f.stem for f in creditos]
        (pasta / "creditos_musica.txt").write_text("\n\n".join(dict.fromkeys(txt)), encoding="utf-8")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("pasta")
    ap.add_argument("--amostras", action="store_true")
    ap.add_argument("--de", type=float, default=0.0)
    ap.add_argument("--ate", type=float)
    ap.add_argument("--fps", type=int, default=30)
    ap.add_argument("--partes", type=int, help="render por cena, com cache, N navegadores ao mesmo tempo")
    ap.add_argument("--refazer", default="", help="com --partes: 'tudo' ou números das cenas (0..)")
    ap.add_argument("--so", help="com --partes: só estas cenas, sem juntar o vídeo")
    a = ap.parse_args()
    pasta = Path(a.pasta)
    dados, sb, total = montar_dados(pasta)
    golpes(dados["cenas"])
    (pasta / "motion_dados.json").write_text(json.dumps(dados, ensure_ascii=False, indent=1), encoding="utf-8")
    for c in dados["cenas"]:
        print(f"  {c['t0']:6.2f}-{c['t1']:6.2f}  {c['modelo']:<16} {c['ev']}")
    # retenção prevista (2026-12-26): riscos de abandono ANTES de gastar o render (o mp4 velho não conta)
    try:
        from .. import retencao
        graves = [x for x in retencao.prever(pasta, medir_mp4=False) if x[1] == 3]
        if graves:
            print(f"  ATENÇÃO: {len(graves)} riscos graves de retenção (●●●) em retencao_prevista.md — corrigir antes do render final.")
    except Exception as e:
        print(f"  aviso: retenção prevista falhou ({e})")
    if a.amostras:
        amostras(pasta, dados)
    elif a.partes:
        render_partes(pasta, dados, sb, a.partes, a.refazer, {int(x) for x in a.so.split(',')} if a.so else None, a.fps)
    else:
        renderizar(pasta, dados, sb, total, a.de, a.ate, a.fps)


if __name__ == "__main__":
    main()
