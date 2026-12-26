"""Retenção: onde as pessoas param de ver o vídeo, por quê, e o que corrigir (2026-12-26, pedido do dono).

Três comandos:

  python -m automacao.retencao prever <pasta>
      ANTES de publicar. Lê o storyboard/tempos da fala (e o mp4, se houver) e aponta os trechos com risco de
      abandono: abertura lenta, silêncios, cenas paradas, trechos longos sem troca de imagem, falta de re-gancho a
      cada 60-90 s, CTA tarde demais, apresentação longa. Grava <pasta>/retencao_prevista.md.

  python -m automacao.retencao real <pasta> <retention.csv> [--video ID]
      DEPOIS de publicar, com a curva real do YouTube. Aceita o retention.csv do youtube-retention-csv
      (github.com/CaiqueDourado/youtube-retention-csv, MIT: video_id, video_fraction, approx_second, watch_ratio,
      relative_retention) ou um CSV simples "segundo,percentual" (lido do gráfico do Studio). Acha a queda da abertura,
      os penhascos (quedas bruscas), os vales e os picos (gente voltando para rever), liga cada um à CENA e às
      PALAVRAS faladas naquele segundo e propõe a correção (no vídeo publicado: corte no Editor do Studio; nos próximos:
      regra nova). Grava <pasta>/retencao_real.md e acrescenta as lições em <canal>/LICOES_RETENCAO.md.

  python -m automacao.retencao baixar --canal <nome> [--min-views 50] [--atualizar]
      SÓ NO WINDOWS (precisa do navegador para autorizar uma vez). Baixa a curva de todos os vídeos do canal pela
      API oficial do YouTube Analytics (só leitura), com a credencial do PRÓPRIO dono (client_secrets.json, criado
      por ele no Google Cloud; nunca colar no chat). Saída em dados_youtube/<canal>/ (fora do Git).

Uma queda mostra ONDE olhar, não prova o porquê: o relatório separa o medido (curva) da hipótese (causa).
Curvas com poucas visualizações são ruidosas (abaixo de ~200 views, tratar como indício fraco).
"""
import csv
import json
import re
import statistics
import subprocess
import sys
import time
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent

# Limites usados no "prever" (heurísticas de ofício; não são números do YouTube)
TROCA_MAX = 12.0        # s sem trocar de imagem (cena ou reenquadramento) = risco
REGANCHO_MAX = 90.0     # s sem pergunta/promessa = risco
SILENCIO_MAX = 0.9      # s de silêncio na fala = risco (a nossa pausa normal é 0,4 s)
ABERTURA_MAX = 2.0      # s até a primeira palavra
CTA_IDEAL = (40, 120)   # 1o CTA entre 40 s e 2 min (o do canal fica depois do gancho)
APRESENTACAO_MAX = 22.0  # s de vinheta/apresentação

GANCHO = re.compile(r"\?|\b(but|here's|here is|wait|so why|what if|the twist|turns out|until|surprising|"
                    r"secret|mistake|nobody|no one|in a moment|coming up|later|first|next)\b", re.I)
CTA = re.compile(r"\b(subscribe|subscribed|leave a like|hit like|comment below|abonne|suscr[ií]bete|inscreva)", re.I)


def mmss(s):
    s = max(0, int(round(s)))
    return f"{s // 60}:{s % 60:02d}"


def _palavras(pasta):
    for nome in ("palavras.json", "narracao_usuario_palavras.json"):
        f = pasta / nome
        if f.exists():
            w = json.loads(f.read_text(encoding="utf-8"))
            return w.get("palavras", w) if isinstance(w, dict) else w
    return []


def _cenas(pasta):
    """Cenas com t0/t1/modelo/resumo: do motion_dados.json (motion) ou do roteiro.json (documentário)."""
    f = pasta / "motion_dados.json"
    if f.exists():
        d = json.loads(f.read_text(encoding="utf-8"))
        out = []
        for c in d["cenas"]:
            p = c.get("params") or {}
            resumo = (p.get("titulo") or p.get("texto") or p.get("balao") or p.get("pergunta") or p.get("autores")
                      or p.get("cabecalho") or p.get("rotulo") or p.get("acao") or "")
            out.append({"t0": c["t0"], "t1": c["t1"], "modelo": c["modelo"], "resumo": str(resumo)[:60],
                        "reenq": c.get("reenquadrar", True) and c.get("camera", True)})
        return out
    f = pasta / "roteiro.json"
    if f.exists():
        r = json.loads(f.read_text(encoding="utf-8"))
        out, t = [], 0.0
        for c in r.get("cenas", []):
            tempos = [{"s": x[0], "e": x[1]} if isinstance(x, (list, tuple)) else x for x in (c.get("tempos") or [])]
            t0 = tempos[0]["s"] if tempos and isinstance(tempos[0], dict) and "s" in tempos[0] else t
            t1 = c.get("fim") or (tempos[-1]["e"] if tempos and isinstance(tempos[-1], dict) and "e" in tempos[-1]
                                  else t0 + float(c.get("duracao", 8)))
            out.append({"t0": t0, "t1": t1, "modelo": c.get("visual", "foto"),
                        "resumo": (c.get("narracao") or c.get("texto") or "")[:60], "reenq": False})
            t = t1
        return out
    return []


def _duracao(pasta, cenas, palavras):
    for nome in ("motion.mp4",):
        f = pasta / nome
        if f.exists():
            try:
                out = subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0",
                                      str(f)], capture_output=True, text=True).stdout.strip()
                return float(out)
            except Exception:
                pass
    if cenas:
        return cenas[-1]["t1"]
    return palavras[-1]["e"] if palavras else 0.0


def _falado(palavras, a, b):
    return " ".join(w["w"] for w in palavras if a <= w["s"] < b)


def _cena_em(cenas, t):
    for i, c in enumerate(cenas):
        if c["t0"] <= t < c["t1"]:
            return i, c
    return (len(cenas) - 1, cenas[-1]) if cenas else (None, None)


def _frases(palavras):
    """Frases com início, fim e texto (corta em . ! ?)."""
    fr, cur = [], []
    for w in palavras:
        cur.append(w)
        if re.search(r"[.!?]$", w["w"]):
            fr.append((cur[0]["s"], cur[-1]["e"], " ".join(x["w"] for x in cur)))
            cur = []
    if cur:
        fr.append((cur[0]["s"], cur[-1]["e"], " ".join(x["w"] for x in cur)))
    return fr


# ------------------------------------------------------------------ prever
def prever(pasta, medir_mp4=True):
    pasta = Path(pasta)
    palavras, cenas = _palavras(pasta), _cenas(pasta)
    dur = _duracao(pasta, cenas, palavras)
    achados = []  # (t, risco 1-3, o quê, evidência, correção)

    def add(t, risco, oque, evid, corr):
        achados.append((t, risco, oque, evid, corr))

    if palavras and palavras[0]["s"] > ABERTURA_MAX:
        add(0, 3, "Abertura muda", f"1a palavra em {palavras[0]['s']:.1f} s",
            "Começar a fala no 1o segundo; a 1a frase confirma o título e a thumb.")
    # 1a frase x título
    tit = pasta / "titulo_e_descricao.txt"
    if tit.exists() and palavras:
        linhas = [l.strip() for l in tit.read_text(encoding="utf-8").splitlines() if l.strip()]
        titulo = linhas[1] if len(linhas) > 1 and linhas[0].upper() in ("TITLE", "TÍTULO", "TITULO") else linhas[0]
        chave = {w.lower() for w in re.findall(r"[A-Za-zÀ-ÿ']{4,}", titulo)} - {"that", "this", "what", "with", "your",
                                                                              "it's", "isn't", "about", "here's"}
        abertura = _falado(palavras, 0, 15).lower()
        if chave and not any(c.rstrip("s") in abertura for c in chave):
            add(0, 3, "Abertura não confirma o título", f"título: {titulo!r}; 15 s iniciais: {abertura[:90]!r}",
                "Pôr a palavra-chave do título na 1a frase.")
    # silêncios: os longos um a um; os médios e repetidos (pausa entre parágrafos) numa linha só
    medios = []
    for a, b in zip(palavras, palavras[1:]):
        gap = b["s"] - a["e"]
        if gap > 1.8:
            add(a["e"], 3, "Silêncio longo na fala", f"{gap:.1f} s depois de {a['w']!r}",
                "Tirar o [pausa] ou a linha em branco extra do texto_voz; ou cobrir com som e movimento.")
        elif gap > SILENCIO_MAX:
            medios.append((a["e"], gap))
    if len(medios) > 6:
        add(medios[0][0], 2, f"{len(medios)} silêncios de ~{statistics.median(g for _, g in medios):.1f} s",
            "pausa entre parágrafos longa demais (a voz nova usa 0,4 s)", "Regravar com a pausa de 0,4 s.")
    else:
        for t, gap in medios:
            add(t, 2, "Silêncio na fala", f"{gap:.1f} s", "Encurtar a pausa.")
    # imagem sem troca (cena nova; cenas reenquadráveis contam um plano a cada ~4 s)
    for i, c in enumerate(cenas):
        d = c["t1"] - c["t0"]
        efetivo = d / (int(d // 4) + 1) if c["reenq"] and d >= 8 else d
        if efetivo > TROCA_MAX:
            add(c["t0"], 2 if efetivo < 18 else 3, "Imagem sem troca", f"cena {i + 1} ({c['modelo']}) segura {d:.0f} s",
                "Dividir em 2-3 cenas ou trocar o modelo; nada deve ficar mais de ~12 s sem mudar o plano.")
    # re-gancho
    fr = _frases(palavras)
    ganchos = [s for s, e, t in fr if GANCHO.search(t)] + [c["t0"] for c in cenas if c["modelo"] in ("pergunta", "titulo")]
    ganchos = sorted(set([0.0] + ganchos + [dur]))
    for a, b in zip(ganchos, ganchos[1:]):
        if b - a > REGANCHO_MAX and a < dur - 30:
            add(a, 2 if b - a < 130 else 3, "Sem re-gancho", f"{b - a:.0f} s sem pergunta/promessa ({mmss(a)}–{mmss(b)})",
                "Inserir uma pergunta ou promessa do próximo trecho (\"but here's the strange part...\").")
    # CTA
    ctas = [w["s"] for w in palavras if re.match(r"(subscribe|abonne|suscr|inscreva)", w["w"], re.I)]
    if not ctas:
        add(0, 1, "Sem CTA falado", "nenhum subscribe/like", "Pôr o 1o CTA logo depois do gancho (apresentação).")
    elif ctas[0] > CTA_IDEAL[1]:
        add(ctas[0], 1, "1o CTA tarde", f"1o pedido em {mmss(ctas[0])}", "Trazer o 1o CTA para antes de 2 min.")
    elif ctas[0] < CTA_IDEAL[0]:
        add(ctas[0], 2, "CTA antes do gancho", f"pedido em {mmss(ctas[0])}",
            "Primeiro entregar o gancho; pedir inscrição depois de ~40 s.")
    # apresentação longa
    for i, c in enumerate(cenas):
        if c["modelo"] == "apresentacao" and c["t1"] - c["t0"] > APRESENTACAO_MAX:
            add(c["t0"], 2, "Apresentação longa", f"{c['t1'] - c['t0']:.0f} s", "Cortar a vinheta para ~15 s.")
    # imagem parada medida no mp4 (camera_video), se houver
    mp4 = pasta / "motion.mp4"
    if medir_mp4 and mp4.exists():
        try:
            sys.path.insert(0, str(RAIZ / "modelos" / "nuvem"))
            out = subprocess.run([sys.executable, str(RAIZ / "modelos/nuvem/camera_video.py"), str(mp4),
                                  str(pasta / "_camera_quadros.json")], capture_output=True, text=True, timeout=3600)
            q = json.loads((pasta / "_camera_quadros.json").read_text())
            quadros = q.get("quadros", q) if isinstance(q, dict) else q
            run = None
            for f in quadros:
                parado = f.get("dif", 99) < 0.15 if isinstance(f, dict) else None
                t = f.get("t") if isinstance(f, dict) else None
                if parado and t is not None:
                    run = run if run is not None else t
                elif run is not None and t is not None:
                    if t - run > 3:
                        add(run, 3 if t - run > 5 else 2, "Imagem toda parada", f"{t - run:.1f} s parada no mp4",
                            "Câmera viva/elemento que continua se mexendo nesse trecho.")
                    run = None
        except Exception as e:  # o resto do relatório continua valendo
            print(f"  aviso: medição do mp4 falhou ({e})")

    achados.sort()
    nota = max(0, 100 - sum({1: 2, 2: 5, 3: 10}[r] for _, r, *_ in achados))
    linhas = [f"# Retenção prevista: {pasta.name}", "",
              f"Duração: {mmss(dur)} · {len(cenas)} cenas · nota de risco {nota}/100 (100 = nenhum risco achado).",
              "Heurísticas de ofício (não é a curva real). Corrigir os de risco 3 antes de renderizar.", "",
              "| Tempo | Risco | O quê | Evidência | Correção |", "|---|---|---|---|---|"]
    for t, r, o, ev, c in achados:
        linhas.append(f"| {mmss(t)} | {'●' * r} | {o} | {ev} | {c} |")
    if not achados:
        linhas.append("| — | — | nada achado | — | — |")
    (pasta / "retencao_prevista.md").write_text("\n".join(linhas) + "\n", encoding="utf-8")
    print("\n".join(linhas[:4]))
    print(f"  {len(achados)} pontos em {pasta / 'retencao_prevista.md'}")
    return achados


# ------------------------------------------------------------------ real
def ler_curva(arq, video=None):
    """[(segundo_ou_fracao, retencao 0..1+, relativa ou None)], 'fracao'|'segundo'."""
    with open(arq, newline="", encoding="utf-8-sig") as f:
        rows = list(csv.reader(f))
    cab = [c.strip().lower() for c in rows[0]]
    if "video_fraction" in cab or "watch_ratio" in cab:  # formato do youtube-retention-csv
        ix = {c: i for i, c in enumerate(cab)}
        dados = [r for r in rows[1:] if r and (video is None or r[ix["video_id"]] == video)]
        if video is None and dados:
            ids = {r[ix["video_id"]] for r in dados}
            if len(ids) > 1:
                raise SystemExit(f"O CSV tem {len(ids)} vídeos: use --video <ID> (ex.: {sorted(ids)[0]})")
        pts = [(float(r[ix["video_fraction"]]), float(r[ix["watch_ratio"]]),
                float(r[ix["relative_retention"]]) if r[ix.get("relative_retention", -1)] not in ("", None) else None)
               for r in dados]
        return sorted(pts), "fracao"
    pts = []
    for r in rows[1:] if not re.match(r"^[\d.]+$", rows[0][0].strip()) else rows:
        if len(r) < 2 or not r[0].strip():
            continue
        x, y = float(r[0].replace(",", ".")), float(r[1].replace(",", ".").rstrip("%"))
        pts.append((x, y / 100 if y > 1.5 else y, None))
    return sorted(pts), "segundo"


def real(pasta, arq, video=None, canal_dir=None):
    pasta = Path(pasta)
    palavras, cenas = _palavras(pasta), _cenas(pasta)
    dur = _duracao(pasta, cenas, palavras)
    pts, eixo = ler_curva(arq, video)
    if eixo == "fracao":
        pts = [(x * dur, y, rel) for x, y, rel in pts]
    if len(pts) < 10:
        raise SystemExit("Curva com poucos pontos.")
    xs, ys = [p[0] for p in pts], [p[1] for p in pts]
    passo = statistics.median([b - a for a, b in zip(xs, xs[1:])]) or 1
    quedas = [(xs[i], ys[i - 1] - ys[i]) for i in range(1, len(ys))]
    tipica = statistics.median([max(q, 0) for _, q in quedas[len(quedas) // 10:]]) or 0.001
    achados = []

    def ret_em(t):
        return min(pts, key=lambda p: abs(p[0] - t))[1]

    r30, rfim = ret_em(30), ys[-1]
    media = sum((b - a) * (ya + yb) / 2 for (a, ya), (b, yb) in zip(zip(xs, ys), zip(xs[1:], ys[1:]))) / (xs[-1] - xs[0])
    # 1) abertura
    if r30 < 0.70:
        achados.append((0, "Abertura", f"{r30:.0%} ainda vendo aos 30 s (meta de ofício: 70%+)",
                        "a promessa do título/thumb demora ou não é confirmada; abertura sem imagem forte",
                        "Reescrever 0:00-0:30: 1a frase = título, mostrar o que vem, cortar a introdução."))
    # 2) penhascos: queda > 3x a típica (fora dos 30 s iniciais e dos 5% finais)
    for t, q in quedas:
        if 30 < t < dur * 0.95 and q > 3 * tipica and q > 0.008:
            achados.append((t, "Penhasco", f"-{q:.1%} em ~{passo:.0f} s (típico: -{tipica:.1%})", None, None))
    # 3) picos: subida (gente voltando para rever ou pulando para cá)
    for i in range(1, len(ys)):
        if ys[i] - ys[i - 1] > 0.01 and xs[i] > 15:
            achados.append((xs[i], "Pico", f"+{ys[i] - ys[i - 1]:.1%} (voltaram para rever ou pularam para cá)", None, None))
    # 4) vale relativo (pior que vídeos parecidos do YouTube)
    rel = [(x, r) for x, _, r in pts if r is not None]
    if rel:
        ruins = [x for x, r in rel if r < 0.35 and 30 < x < dur * 0.95]
        if ruins:
            achados.append((ruins[0], "Abaixo de vídeos parecidos", f"retenção relativa < 0,35 em {len(ruins)} pontos "
                            f"(de {mmss(ruins[0])} a {mmss(ruins[-1])})", None, None))
    # agrupar pontos vizinhos do mesmo tipo
    achados.sort()
    juntos = []
    for a in achados:
        if juntos and a[1] == juntos[-1][1] and a[0] - juntos[-1][0] < passo * 2.5:
            continue
        juntos.append(a)
    # ligar à cena e à fala, e propor
    linhas = [f"# Retenção real: {pasta.name}" + (f" ({video})" if video else ""), "",
              f"Duração {mmss(dur)} · aos 30 s: {r30:.0%} · no fim: {rfim:.0%} · média vista: {media:.0%} · "
              f"{len(pts)} pontos (~{passo:.0f} s cada).",
              "Medido = a curva. Hipótese = a leitura da cena e da fala naquele trecho (conferir vendo o vídeo).", "",
              "| Tempo | Medido | Cena | Fala nesse trecho | Hipótese | Correção |", "|---|---|---|---|---|---|"]
    licoes = []
    for t, tipo, med, hip, corr in juntos:
        i, c = _cena_em(cenas, t)
        fala = _falado(palavras, max(0, t - passo * 1.5), t + passo * .5)
        cena = f"{i + 1}: {c['modelo']} {c['resumo']!r}" if c else "—"
        if hip is None:
            longa = c and (c["t1"] - c["t0"]) > 14
            if tipo == "Pico":
                hip = "trecho que vale rever (dado/gráfico rápido demais?) ou destino de quem pulou"
                corr = "Se for confusão: segurar a imagem mais tempo. Se for o melhor trecho: levar para o gancho/Short."
            elif c and c["modelo"] in ("apresentacao", "encerramento") or CTA.search(fala):
                hip = "pedido/vinheta: quem não quer se inscrever sai"
                corr = "Encurtar o pedido, colar a uma promessa (\"...and stay, because next...\")."
            elif c and c["modelo"] == "titulo":
                hip = "virada de parte soa como fim de assunto"
                corr = "Título de parte com pergunta e promessa; <= 4 s."
            elif longa:
                hip = f"cena longa ({c['t1'] - c['t0']:.0f} s) com pouca novidade visual"
                corr = "Dividir a cena; reenquadrar; mostrar o que é dito."
            else:
                hip = "assunto/explicação que não cumpre a promessa ou repete o que já foi dito"
                corr = "Cortar ou resumir esse trecho; abrir uma pergunta antes dele."
        linhas.append(f"| {mmss(t)} | {tipo}: {med} | {cena} | {fala[:80]!r} | {hip} | {corr} |")
        licoes.append(f"- {tipo} em {mmss(t)} ({cena}): {hip} → {corr}")
    if not juntos:
        linhas.append("| — | curva sem quedas fora do normal | — | — | — | — |")
    linhas += ["", "## No vídeo já publicado",
               "YouTube Studio > Conteúdo > o vídeo > Editor > Cortar: dá para tirar trechos mortos sem perder o link e as "
               "visualizações (vídeos com até ~100 mil views). Só cortar o que for de fato enchimento.",
               "", "## Nos próximos", "As correções acima viram regra no storyboard/roteiro; o agente de retenção as "
               "registra em LICOES_RETENCAO.md e confere com `retencao prever` antes de cada render."]
    (pasta / "retencao_real.md").write_text("\n".join(linhas) + "\n", encoding="utf-8")
    if canal_dir and licoes:
        f = Path(canal_dir) / "LICOES_RETENCAO.md"
        cab = "" if f.exists() else "# Lições de retenção (curvas reais do YouTube)\n\n"
        with open(f, "a", encoding="utf-8") as h:
            h.write(cab + f"\n## {pasta.name}" + (f" ({video})" if video else "") +
                    f": 30 s {r30:.0%}, média {media:.0%}\n" + "\n".join(licoes) + "\n")
    print("\n".join(linhas[:4]))
    print(f"  {len(juntos)} pontos em {pasta / 'retencao_real.md'}")
    return juntos


# ------------------------------------------------------------------ baixar (Windows)
# Adaptado de github.com/CaiqueDourado/youtube-retention-csv (MIT, (c) Caique Dourado): mesma API oficial,
# mesmos escopos SÓ DE LEITURA e o mesmo formato de retention.csv; aqui sem precisar do Git e com um token por canal.
ESCOPOS = ["https://www.googleapis.com/auth/yt-analytics.readonly",
           "https://www.googleapis.com/auth/youtube.readonly"]
PASSO_A_PASSO = """Falta a credencial do Google (uma vez só, ~5 min, grátis). Faça VOCÊ, com a sua conta:
 1. console.cloud.google.com > criar projeto (ex.: "retencao-canais")
 2. APIs e serviços > Biblioteca: ativar "YouTube Data API v3" e "YouTube Analytics API"
 3. APIs e serviços > Tela de consentimento OAuth (ou "Google Auth Platform"): tipo Externo; nome do app e seu e-mail;
    em Público/Usuários de teste, adicionar o SEU e-mail (o da conta dona dos canais)
 4. APIs e serviços > Credenciais > Criar credenciais > ID do cliente OAuth > tipo "App para computador"
 5. Baixar o JSON e salvar como: {sec}
Depois rode de novo. Esse arquivo e o token.json são privados: ficam só no seu PC (o Git ignora), nunca no chat."""


def _pacotes():
    try:
        import google_auth_oauthlib  # noqa: F401
        import googleapiclient  # noqa: F401
    except ImportError:
        subprocess.run([sys.executable, "-m", "pip", "install", "-q", "google-api-python-client",
                        "google-auth-oauthlib"], check=True)


def _autorizar(pasta_canal, sec):
    from google.auth.transport.requests import Request
    from google.oauth2.credentials import Credentials
    from google_auth_oauthlib.flow import InstalledAppFlow
    tok = pasta_canal / "token.json"
    cred = Credentials.from_authorized_user_file(str(tok), ESCOPOS) if tok.exists() else None
    if cred and cred.expired and cred.refresh_token:
        try:
            cred.refresh(Request())
        except Exception:
            cred = None  # token vencido (app em "teste" vence em 7 dias): autoriza de novo
    if not cred or not cred.valid:
        print("Abrindo o navegador: entre na conta dona do canal e, se perguntar, ESCOLHA O CANAL CERTO (conta de marca).")
        print('Aviso "O Google não verificou este app": é o seu próprio app; clique em Avançado > Acessar.')
        cred = InstalledAppFlow.from_client_secrets_file(str(sec), ESCOPOS).run_local_server(port=0)
        tok.write_text(cred.to_json(), encoding="utf-8")
    return cred


def _duracao_iso(iso):
    m = re.fullmatch(r"P(?:\d+D)?T?(?:(\d+)H)?(?:(\d+)M)?(?:(\d+)S)?", iso or "")
    return sum(int(x or 0) * k for x, k in zip(m.groups(), (3600, 60, 1))) if m else 0


def baixar(canal="geral", min_views=50, atualizar=False):
    import datetime
    destino = RAIZ / "dados_youtube" / canal
    destino.mkdir(parents=True, exist_ok=True)
    sec = RAIZ / "client_secrets.json"  # uma credencial serve para todos os canais
    if not sec.exists():  # aceita o nome original do Google (client_secret_<id>.json), na pasta ou em Downloads
        achados = sorted(RAIZ.glob("client_secret*.json")) + sorted((Path.home() / "Downloads").glob("client_secret*.json"))
        if achados:
            sec.write_bytes(achados[-1].read_bytes())
            print(f"Credencial copiada de {achados[-1]} para {sec}")
    if not sec.exists():
        raise SystemExit(PASSO_A_PASSO.format(sec=sec))
    _pacotes()
    from googleapiclient.discovery import build
    from googleapiclient.errors import HttpError
    cred = _autorizar(destino, sec)
    yt, an = build("youtube", "v3", credentials=cred), build("youtubeAnalytics", "v2", credentials=cred)
    ch = yt.channels().list(part="contentDetails,snippet", mine=True).execute().get("items", [])
    if not ch:
        raise SystemExit("Essa conta não tem canal. Apague dados_youtube/%s/token.json e autorize escolhendo o canal." % canal)
    print("Canal autorizado:", ch[0]["snippet"]["title"], f"({ch[0]['id']})")
    ids, pg = [], None
    while True:
        r = yt.playlistItems().list(part="contentDetails", maxResults=50, pageToken=pg,
                                    playlistId=ch[0]["contentDetails"]["relatedPlaylists"]["uploads"]).execute()
        ids += [i["contentDetails"]["videoId"] for i in r.get("items", [])]
        pg = r.get("nextPageToken")
        if not pg:
            break
    videos = []
    for k in range(0, len(ids), 50):
        for v in yt.videos().list(part="snippet,contentDetails,statistics", id=",".join(ids[k:k + 50])).execute()["items"]:
            videos.append({"video_id": v["id"], "title": v["snippet"]["title"], "published_at": v["snippet"]["publishedAt"][:10],
                           "duration_sec": _duracao_iso(v["contentDetails"]["duration"]),
                           "views": int(v["statistics"].get("viewCount", 0)), "url": "https://youtu.be/" + v["id"]})
    videos = sorted({v["video_id"]: v for v in videos}.values(), key=lambda v: -v["views"])
    with open(destino / "videos.csv", "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=list(videos[0]) if videos else ["video_id"])
        w.writeheader()
        w.writerows(videos)
    arq = destino / "retention.csv"
    feitos = set()
    if arq.exists() and not atualizar:
        with open(arq, newline="", encoding="utf-8") as f:
            feitos = {r["video_id"] for r in csv.DictReader(f)}
    alvo = [v for v in videos if v["views"] >= min_views and v["duration_sec"] > 0 and v["video_id"] not in feitos]
    print(f"{len(videos)} vídeos; {len(alvo)} curvas para baixar (>= {min_views} views).")
    novo = atualizar or not arq.exists()
    with open(arq, "w" if novo else "a", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        if novo:
            w.writerow(["video_id", "video_fraction", "approx_second", "watch_ratio", "relative_retention"])
        for n, v in enumerate(alvo, 1):
            try:
                r = an.reports().query(ids="channel==MINE", startDate="2010-01-01",
                                       endDate=datetime.date.today().isoformat(),
                                       metrics="audienceWatchRatio,relativeRetentionPerformance",
                                       dimensions="elapsedVideoTimeRatio", filters="video==" + v["video_id"]).execute()
            except HttpError as e:
                if e.resp.status == 403 and b"quota" in e.content.lower():
                    print("Cota diária da API acabou (200 vídeos/dia): rode amanhã que continua daqui.")
                    break
                print(f"[{n}] erro em {v['title'][:50]}: {e}")
                continue
            cols = [c["name"] for c in r.get("columnHeaders", [])]
            for row in r.get("rows", []):
                d = dict(zip(cols, row))
                fr = float(d["elapsedVideoTimeRatio"])
                rel = d.get("relativeRetentionPerformance")
                w.writerow([v["video_id"], fr, round(fr * v["duration_sec"], 1), d.get("audienceWatchRatio"),
                            "" if rel is None else rel])
            f.flush()
            print(f"[{n}/{len(alvo)}] {v['views']:>7} views  {v['title'][:70]}")
            time.sleep(0.2)
    print(f"Pronto: {arq} e {destino / 'videos.csv'}.")
    print("Mande esses dois arquivos no chat (não têm dado pessoal, só os números das curvas) ou faça commit em outro lugar.")


def main():
    a = sys.argv[1:]
    if not a or a[0] not in ("prever", "real", "baixar"):
        print(__doc__)
        return
    op = {k[2:]: v for k, v in zip(a, a[1:]) if k.startswith("--")}
    pos = [x for i, x in enumerate(a) if not x.startswith("--") and not (i and a[i - 1].startswith("--"))]
    if pos[0] == "prever":
        prever(pos[1])
    elif pos[0] == "real":
        real(pos[1], pos[2], op.get("video"), op.get("canal"))
    else:
        baixar(op.get("canal", "geral"), int(op.get("min-views", 50)), "--atualizar" in a)


if __name__ == "__main__":
    main()
