"""Estilo "documentário de ciência" (globo, mapa de satélite, corte de rocha, grãos, gráfico, livro, régua) nos canais
(2026-12-26, pedido do dono: "crie um script para adicionarmos esse estilo de vídeo para os outros canais, analisando
se faz sentido ou não"). Análise da referência: referencias_canais/ESTILO_DOC3D.md.

  python -m automacao.estilo_doc avaliar
      Para cada canal: faz sentido ou não, quais modelos servem, quanto do vídeo e por quê.

  python -m automacao.estilo_doc planejar <pasta> [--canal imperios] [--aplicar]
      Lê o roteiro (roteiro.json do documentário, ou roteiro.txt/texto_voz.txt do motion) e, frase por frase, aponta
      onde um modelo do estilo encaixa (lugar -> mapa; mundo/planeta -> globo; anos + números que sobem ou caem ->
      gráfico; subsolo/camadas -> corte; poros/microscópio -> grãos; mito/"muita gente acha" -> livro; altura ou
      profundidade com número -> régua). Grava <pasta>/plano_doc.md (para revisar) e plano_doc.json com os blocos
      prontos. --aplicar (só roteiro.json): marca as cenas sugeridas com "visual": "motion" e o bloco "motion"
      (guarda cópia em roteiro_antes_doc.json). Respeita o canal: nos que o estilo não serve, não aplica.
      Os números do gráfico e da régua ficam como [PREENCHER] até alguém pôr o dado verificado com a fonte.
"""
import json
import re
import shutil
import sys
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent

# Avaliação por canal (a mesma lógica vale para canais novos: tema físico/geográfico/histórico com dados = sim;
# tema conceitual/abstrato = só livro e, às vezes, mapa/globo de biografia; gameplay/infantil = não)
CANAIS = {
    "imperios": {
        "nome": "Impérios Caídos (ES)", "nota": "SIM", "parte": "30-50% do vídeo",
        "modelos": ["mapa", "globo", "paisagem", "grafico_linha", "regua", "livro", "foto", "corte (só arqueologia/geologia)"],
        "porque": "A referência é do canal 'O Mundo e Tudo ao Redor', o mesmo estilo que o dono aprovou para o Impérios "
                  "em 2026-11-20. Batalhas, rotas, fronteiras e guerras atuais pedem mapa de satélite com contorno e "
                  "setas; o globo situa o império; gráficos de linha mostram população, território, preço do petróleo "
                  "(com fonte na tela); o livro 'IDEIA EQUIVOCADA' derruba mitos históricos; o corte serve para camadas "
                  "de Troia, Pompeia, cidades soterradas. Substitui boa parte das animações antigas de silhueta."},
    "psicologia": {
        "nome": "So Why Do We? (EN)", "nota": "EM PARTE", "parte": "10-20% do vídeo",
        "modelos": ["grafico_linha", "livro", "globo", "mapa", "paisagem (às vezes)"],
        "porque": "O canal é 100% motion com personagem; o mundo 'realista' do satélite destoa se usado demais. Mas "
                  "três peças combinam com a marca 'o que a ciência realmente diz': o gráfico de linha escuro com fonte "
                  "(curva do esquecimento, replicações, dados de estudos), o livro com 'MYTH'/'IDEIA EQUIVOCADA' "
                  "(estudo famoso que não se confirmou) e o globo/mapa quando o estudo compara países. Corte e grãos não "
                  "têm assunto aqui."},
    "le-disciple": {
        "nome": "Le Disciple du Savoir (FR)", "nota": "VARIA", "parte": "0-40% (A ou B conforme o vídeo)",
        "modelos": ["livro", "mapa", "globo", "paisagem", "grafico_linha", "foto", "corte (só se o tema pedir)"],
        "porque": "Filosofia é conceitual: não há chão, camada nem curva para mostrar. Serve o livro (releitura de obra: "
                  "'a interpretação equivocada') e um mapa/globo rápido para situar onde o filósofo viveu (Atenas, Roma). "
                  "O motion clássico (noite dourada) continua sendo o estilo do canal."},
    "coreano": {
        "nome": "밤의 철학자 (KO)", "nota": "VARIA", "parte": "0-40% (A ou B conforme o vídeo)",
        "modelos": ["livro", "mapa", "globo", "paisagem", "foto"],
        "porque": "Mesma razão do Le Disciple; a identidade do canal é pintura a tinta coreana. Mapa só quando a metáfora "
                  "fala de um lugar real (montanha, rio, palácio)."},
    "jogos": {
        "nome": "Fora da Missão (PT)", "nota": "NÃO", "parte": "0%",
        "modelos": [],
        "porque": "O vídeo é a gameplay do dono; mapa de satélite real e corte de rocha não têm lugar. (O mapa do próprio "
                  "jogo sai da gameplay.)"},
    "ciencia": {
        "nome": "Canal novo de ciência do planeta (PT, proposta)", "nota": "SIM", "parte": "80-100% do vídeo",
        "modelos": ["globo", "mapa", "paisagem", "corte", "graos", "grafico_linha", "regua", "livro", "foto"],
        "porque": "É o nicho da referência: o vídeo inteiro pode ser feito com estes modelos + fotos reais de arquivo."},
    "urso-popo": {
        "nome": "Urso Popô (PT, infantil)", "nota": "NÃO", "parte": "0%",
        "modelos": [],
        "porque": "Canal infantil com personagem fixo; estilo escuro e técnico não combina com pré-escola."},
}
NOVO = ("Canal NOVO possível: ciência do planeta e engenharia em PT-BR (o que existe embaixo da terra, cidades que "
        "afundam, megaobras). É o nicho exato da referência, então daria para fazer 100% nesse estilo — mas é concorrência "
        "direta do canal de referência: escolher temas próprios, nunca repetir os dele, e o roteiro com fatos verificados "
        "(nicho D do Prompt Mestre).")

# regras por frase (pt/es/fr/en): (modelo, regex, motivo)
REGRAS = [
    ("livro", r"\b(muita gente (acha|imagina|pensa)|mucha gente (cree|piensa)|on (croit|imagine) souvent|most people (think|believe)|"
              r"mito|mythe?|myth|equivocad|errad[oa]|wrong|faux|ideia comum|idea común|livro de escola|libro de texto|textbook)\b",
     "derruba uma ideia comum (livro + 'IDEIA EQUIVOCADA')"),
    ("graos", r"\b(poros?|pores?|microsc[oó]pi|grãos?|granos?|grains?|esponja|éponge|sponge|mol[eé]cula|cristal)\b",
     "vista de perto (grãos/poros)"),
    ("corte", r"\b(subsolo|subsuelo|sous-sol|underground|camadas?|capas?|couches?|layers?|rocha|roca|roche|rock|"
              r"profundidade|profundidad|profondeur|deep below|lençol|aquífer|acuífer|aquifer|soterrad|enterrad|buried|"
              r"jazida|yacimiento|reservat[oó]rio|caverna|cueva|cave|mina\b|mine\b)\b",
     "o que há embaixo do chão (corte em camadas)"),
    ("regua", r"\b\d[\d.,]*\s*(metros|metres|meters|m|km|quil[oô]metros|kil[oó]metros|pés|feet|ft)\b.{0,40}"
              r"\b(fundo|profund|abaixo|desceu|afund|alto|altura|high|tall|deep|bajo|hauteur)\b",
     "altura/profundidade com número (régua)"),
    ("grafico_linha", r"\b(1[5-9]\d\d|20\d\d)\b.*\b(1[5-9]\d\d|20\d\d)\b|\b(por ano|al año|par an|per year|a cada ano|"
                      r"cresceu|caiu|subiu|dobrou|aumentó|cayó|doubled|rose|fell|grew)\b",
     "mudança no tempo com números (gráfico de linha, com fonte)"),
    ("globo", r"\b(planeta|planet|plan[eè]te|mundo inteiro|todo el mundo|monde entier|whole world|continente?s?|"
              r"hemisf|outro lado do (planeta|mundo)|otro lado del mundo|around the world|global)\b",
     "escala do mundo (globo girando com pontos)"),
    ("paisagem", r"\b(montanhas?|montañas?|montagnes?|mountains?|cordilheira|cordillera|vulc[aã]o|volc[aá]n|volcan|volcano|"
                 r"oceano|océano|océan|ocean|mar aberto|alto mar|haute mer|open sea|navega|navio|barco|bateau|ship|naufr|"
                 r"fundo do mar|fondo del mar|fond de la mer|seabed|underwater|debaixo d.água|bajo el agua|sous l.eau|"
                 r"dunas?|dunes?|caravana|caravane|caravan|acr[oó]pole|acropolis|cidade antiga|ciudad antigua|cité antique|ancient city)\b",
     "paisagem animada em camadas (montanhas, mar, fundo do mar, deserto, cidade antiga): dá lugar e clima sem foto"),
    ("mapa", r"\b(cidade|ciudad|ville|city|baía|bahía|baie|bay|porto|puerto|port|ilha|isla|île|island|lago|lac|lake|"
             r"rio|río|river|fronteira|frontera|frontière|border|estreito|estrecho|détroit|strait|península|deserto|"
             r"desierto|désert|desert|região|región|région|region|território|territorio|campo de)\b",
     "lugar real (mapa de satélite com contorno/anéis)"),
]
LUGAR = re.compile(r"\b(?:em|no|na|en|à|au|in|de|do|da|del)\s+((?:[A-ZÁÉÍÓÚÂÊÔÃÕÇ][\wáéíóúâêôãõç'-]+\s?){1,3})")


def avaliar():
    print("| Canal | Faz sentido? | Quanto | Modelos | Por quê |\n|---|---|---|---|---|")
    for c in CANAIS.values():
        print(f"| {c['nome']} | **{c['nota']}** | {c['parte']} | {', '.join(c['modelos']) or '—'} | {c['porque']} |")
    print(f"\n{NOVO}")


def _frases(pasta):
    r = pasta / "roteiro.json"
    if r.exists():
        js = json.loads(r.read_text(encoding="utf-8"))
        return js, [(c.get("id", i + 1), c.get("narracao") or "") for i, c in enumerate(js.get("cenas", []))]
    for nome in ("roteiro.txt", "texto_voz.txt"):
        f = pasta / nome
        if f.exists():
            txt = re.sub(r"\[[^\]]*\]", " ", f.read_text(encoding="utf-8"))
            fr = [x.strip() for x in re.split(r"(?<=[.!?])\s+", txt) if x.strip()]
            return None, list(enumerate(fr, 1))
    raise SystemExit("Sem roteiro.json, roteiro.txt nem texto_voz.txt na pasta.")


def _bloco(modelo, frase):
    lugar = LUGAR.search(frase)
    nome = lugar.group(1).strip() if lugar else None
    curta = " ".join(re.sub(r"[^\w\s%-]", "", frase).split()[:5]).upper()
    if modelo == "mapa":
        return {"modelo": "mapa", "params": {"mapa": f"mapas/{(nome or 'lugar').lower().replace(' ', '_')}.jpg",
                                             "texto": nome or curta, "aneis": None},
                "_fazer": f'python -m automacao.mapas mapa <pasta> {(nome or "lugar").lower().replace(" ", "_")} "{nome or "LUGAR"}" --km 30'}
    if modelo == "paisagem":
        f = frase.lower()
        tipo = ("submarino" if re.search(r"fundo do mar|fondo del mar|fond de la mer|seabed|underwater|debaixo|bajo el agua|sous l", f)
                else "mar" if re.search(r"oceano|océano|océan|ocean|mar |navio|barco|bateau|ship|naufr", f)
                else "deserto" if re.search(r"duna|dune|caravan", f)
                else "cidade_antiga" if re.search(r"acr[oó]pole|acropolis|cidade antiga|ciudad antigua|cité antique|ancient city", f)
                else "montanhas")
        par = {"tipo": tipo, "hora": "tarde", "textos": [{"txt": nome or curta, "t": 0.4}]}
        if re.search(r"vulc|volc", f):
            par["vulcao"] = {"x": 0.55, "camada": 2}
        return {"modelo": "paisagem", "params": par}
    if modelo == "globo":
        return {"modelo": "globo", "params": {"lat": 15, "lon": 0, "modo": "dia", "pontos": [], "texto": curta}}
    if modelo == "grafico_linha":
        return {"modelo": "grafico_linha", "params": {"titulo": curta, "serie": "[PREENCHER com dados verificados]",
                                                      "x": "[ano inicial, final, passo]", "y": "[min, max, passo]",
                                                      "fonte": "[PREENCHER: quem publicou]"}}
    if modelo == "regua":
        num = re.search(r"\d[\d.,]*\s*\w+", frase)
        return {"modelo": "regua", "params": {"valor": num.group(0).upper() if num else "[PREENCHER]", "inicio": "ANTES"}}
    if modelo == "corte":
        return {"modelo": "corte", "params": {"vista": "bloco", "reservatorio": 2, "fluido": "agua", "texto": curta}}
    if modelo == "graos":
        return {"modelo": "graos", "params": {"fluido": "agua", "texto": curta}}
    return {"modelo": "livro", "params": {"carimbo": "IDEIA EQUIVOCADA", "titulo_pagina": "[tema]", "rotulos": ["", "", ""]}}


def planejar(pasta, canal=None, aplicar=False):
    pasta = Path(pasta)
    js, frases = _frases(pasta)
    canal = canal or (js or {}).get("canal") or "imperios"
    info = CANAIS.get(canal, CANAIS["imperios"])
    permitidos = {m.split()[0] for m in info["modelos"]}
    so_arqueo = canal == "imperios"
    sug, ultimo = [], None
    for cid, fr in frases:
        for modelo, rx, motivo in REGRAS:
            if modelo not in permitidos or not re.search(rx, fr, re.I):
                continue
            if modelo == "corte" and so_arqueo and not re.search(r"soterrad|enterrad|buried|camadas?|capas?|escava|excav", fr, re.I):
                continue
            if modelo == ultimo:  # não repetir o mesmo modelo em cenas seguidas
                continue
            sug.append({"cena": cid, "frase": fr, "modelo": modelo, "motivo": motivo, "bloco": _bloco(modelo, fr)})
            ultimo = modelo
            break
        else:
            ultimo = None
    total = max(1, len(frases))
    linhas = [f"# Plano do estilo documentário: {pasta.name} ({info['nome']}: {info['nota']}, alvo {info['parte']})", "",
              info["porque"], "", f"{len(sug)} de {total} cenas/frases com encaixe ({100 * len(sug) // total}%).", "",
              "| Cena | Modelo | Por quê | Frase |", "|---|---|---|---|"]
    for s in sug:
        linhas.append(f"| {s['cena']} | {s['modelo']} | {s['motivo']} | {s['frase'][:110]} |")
    linhas += ["", "Revisar: só manter onde a imagem MOSTRA o que a frase diz; números do gráfico/régua com fonte verificada;",
               "mapas com `python -m automacao.mapas mapa ...` (NASA, domínio público). Lugar sem foto real boa = candidato forte."]
    (pasta / "plano_doc.md").write_text("\n".join(linhas) + "\n", encoding="utf-8")
    (pasta / "plano_doc.json").write_text(json.dumps(sug, ensure_ascii=False, indent=1), encoding="utf-8")
    print("\n".join(linhas[:6]))
    print(f"  {pasta / 'plano_doc.md'}")
    if aplicar:
        if info["nota"] == "NÃO":
            print("  Não aplicado: o estilo não serve para este canal.")
        elif js is None:
            print("  --aplicar só vale para roteiro.json (no motion, copie os blocos de plano_doc.json para o storyboard).")
        else:
            shutil.copy(pasta / "roteiro.json", pasta / "roteiro_antes_doc.json")
            por_id = {s["cena"]: s for s in sug if "[PREENCHER" not in json.dumps(s["bloco"])}
            n = 0
            for c in js["cenas"]:
                s = por_id.get(c.get("id"))
                if s and c.get("visual") not in ("motion",):
                    b = {k: v for k, v in s["bloco"].items() if not k.startswith("_")}
                    b["params"] = {k: v for k, v in b["params"].items() if v is not None}
                    c["visual"], c["motion"] = "motion", b
                    n += 1
            (pasta / "roteiro.json").write_text(json.dumps(js, ensure_ascii=False, indent=1), encoding="utf-8")
            print(f"  {n} cenas marcadas como motion (gráficos/régua com dado a preencher ficaram de fora). "
                  f"Cópia: roteiro_antes_doc.json. Depois: baixar os mapas e `python -m automacao.motion.cenas {pasta}`.")
    return sug


def main():
    a = sys.argv[1:]
    if not a or a[0] not in ("avaliar", "planejar"):
        print(__doc__)
        return
    op = {k[2:]: v for k, v in zip(a, a[1:]) if k.startswith("--")}
    if a[0] == "avaliar":
        avaliar()
    else:
        planejar(a[1], op.get("canal"), "--aplicar" in a)


if __name__ == "__main__":
    main()
