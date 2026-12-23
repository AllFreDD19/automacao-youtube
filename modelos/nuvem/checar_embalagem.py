"""Confere as melhorias de embalagem e retenção (CLAUDE.md, 2026-12-19) num projeto já alinhado.
Uso: python3 modelos/nuvem/checar_embalagem.py projetos/<pasta> [...]
Mede: 1a frase x título; maior intervalo sem re-gancho (alvo <= 90 s); CTA final apontando outro vídeo do canal;
1a linha da descrição com a palavra-chave do título; 3 títulos alternativos; capítulos com palavras de busca.
Só lê arquivos; não inventa métricas do YouTube (CTR/AVD vêm do Studio)."""
import json, re, sys, unicodedata

GANCHOS = {
    'es': r"\?|secreto|revelaci|descubrir|sigamos|pero |aquí llega|y entonces|nadie|recuerda|la respuesta|y aun así|lo curioso|hasta que|antes de (seguir|contar)|sin embargo|imagina|¿sabías",
    'fr': r"\?|secret|révél|découvr|voici|mais |revenons|alors|souvenez|la réponse|et pourtant|ce qui est curieux|jusqu'au jour|imagine|rejoins|tu as bien entendu",
    'ko': r"\?|비밀|첫 번째|두 번째|세 번째|그런데|하지만",
}
PROXIMO = {'es': r"nuestro (viaje|documental|v[ií]deo)|mira nuestro|te espera|lo tienes en el canal", 'fr': r"notre (voyage|vidéo)|vous attend|sur la chaîne", 'ko': r"영상"}
VAZIAS = set("el la los las de del un una y en que a por con su sus se es le les des du et à au aux pour qui ce cette "
             "d l comment où quand".split())

def norm(s):
    s = unicodedata.normalize('NFD', s.lower())
    return ''.join(c for c in s if unicodedata.category(c) != 'Mn')

def palavras(s):
    return {w for w in re.findall(r"\w{3,}", norm(s)) if w not in VAZIAS}

def checar(p):
    r = json.load(open(f'{p}/roteiro.json'))
    meta = json.load(open(f'{p}/meta.json')) if __import__('os').path.exists(f'{p}/meta.json') else {}
    lang = r.get('idioma_codigo', 'es')[:2]
    titulo = meta.get('titulo') or r.get('titulo', '')
    cenas = r['cenas']; ok = True; out = []
    # 1) abertura confirma o título
    abertura = ' '.join(c['narracao'] for c in cenas[:6])
    comum = palavras(titulo) & palavras(abertura)
    f1 = len(comum) >= 1
    out.append(f"{'OK ' if f1 else 'ATENÇÃO'} abertura x título: em comum {sorted(comum)[:5]}")
    # 2) re-ganchos: maior intervalo (s) entre cenas com pergunta/promessa
    t = 0.0; ultimo = 0.0; maior = (0, 0, 0); padrao = re.compile(GANCHOS.get(lang, GANCHOS['es']), re.I)
    for c in cenas:
        d = float(c.get('duracao') or 0)
        if padrao.search(c['narracao']):
            if t - ultimo > maior[0]: maior = (t - ultimo, ultimo, t)
            ultimo = t + d
        t += d
    if t - ultimo > maior[0]: maior = (t - ultimo, ultimo, t)
    f2 = maior[0] <= 90 or t == 0
    mm = lambda s: f"{int(s // 60)}:{int(s % 60):02d}"
    out.append(f"{'OK ' if f2 else 'ATENÇÃO'} maior trecho sem re-gancho: {maior[0]:.0f} s ({mm(maior[1])}–{mm(maior[2])}), alvo ≤ 90 s"
               + ("" if t else " (sem tempos: rode o alinhamento)"))
    # 3) CTA final aponta outro vídeo
    fim = ' '.join(c['narracao'] for c in cenas[-4:])
    f3 = bool(re.search(PROXIMO.get(lang, PROXIMO['es']), fim, re.I))
    out.append(f"{'OK ' if f3 else 'ATENÇÃO'} CTA final indica outro vídeo do canal")
    # 4) descrição: 1a linha com palavra do título; cita o próximo vídeo
    desc = meta.get('descricao_youtube', '')
    l1 = desc.strip().split('\n')[0] if desc else ''
    f4 = bool(palavras(titulo) & palavras(l1))
    f4b = '▶' in desc
    out.append(f"{'OK ' if f4 else 'ATENÇÃO'} 1a linha da descrição com palavra do título: «{l1[:70]}…»")
    out.append(f"{'OK ' if f4b else 'ATENÇÃO'} descrição cita o próximo vídeo (▶)")
    # 5) títulos alternativos
    f5 = len(meta.get('titulos_alternativos', [])) >= 3
    out.append(f"{'OK ' if f5 else 'ATENÇÃO'} 3 títulos alternativos")
    # 6) capítulos: nomes curtos viram capítulos; checar se têm palavra de busca (do título/tags)
    secoes = []
    for c in cenas:
        if c.get('secao') and c['secao'] not in secoes: secoes.append(c['secao'])
    busca = palavras(titulo) | palavras(' '.join(meta.get('tags', [])))
    sem = [s for s in secoes if not (palavras(s) & busca)]
    f6 = len(sem) <= len(secoes) // 2
    out.append(f"{'OK ' if f6 else 'ATENÇÃO'} capítulos com palavra de busca: sem palavra-chave → {sem}")
    ok = all([f1, f2, f3, f4, f4b, f5, f6])
    print(f"== {p} ({lang}, {mm(t)}) {'TUDO OK' if ok else 'há pontos a melhorar'}")
    for l in out: print('  ' + l)
    return ok

if __name__ == '__main__':
    for p in sys.argv[1:]:
        checar(p.rstrip('/'))
