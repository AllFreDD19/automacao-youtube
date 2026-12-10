"""Canal coreano: conta caracteres, gera para_gravar.txt (com os marcadores de voz [청취자]/[철학자] e os respiros
[쉼 N]) e o roteiro.json com as cenas (sem marcadores). Uso:
  prep_ko.py <pasta> <titulo> <secoes|...> [grade] [paleta] [climas,separados,por,virgula]
Sílabas por minuto da voz InJoon -8% medidas no piloto; o print mostra a estimativa."""
import json, re, sys
sys.path.insert(0, '/home/user/automacao-youtube')
from automacao import roteiro
P, titulo, secoes = sys.argv[1], sys.argv[2], sys.argv[3].split("|")
grade = sys.argv[4] if len(sys.argv) > 4 else "noite_azul"
paleta = sys.argv[5] if len(sys.argv) > 5 else "reflexao"
climas = sys.argv[6].split(",") if len(sys.argv) > 6 else ["oriente", "piano", "piano", "ascensao", "piano"]
t = open(f'{P}/roteiro_completo.txt', encoding='utf-8').read()
caps = [c.strip() for c in re.split(r'^## \d+\s*$', t, flags=re.M)[1:]]
SPM = 230  # sílabas por minuto da voz InJoon -8% (medido em 2026-12-10, com as pausas curtas)
limpo = lambda x: re.sub(r'^\[[^\]]+\]\s*', '', x)
pausas = sum(float(n) for n in re.findall(r'^\[(?:쉼|pausa)\s*([\d.]+)\]\s*$', t, flags=re.M))
sil = sum(len(re.sub(r'\s', '', limpo(p))) for c in caps for p in c.split('\n\n') if not re.match(r'^\[(쉼|pausa)', p))
print('caps', [len(c) for c in caps], 'sílabas', sil, 'pausas %.0f s' % pausas,
      'min estimados %.1f' % (sil / SPM + pausas / 60 + 0.0075 * len(re.findall(r'\n\s*\n', t))))
linhas = [l for l in t.splitlines() if not l.startswith('#')]
open(f'{P}/para_gravar.txt', 'w', encoding='utf-8').write(re.sub(r'\n{3,}', '\n\n', '\n'.join(linhas)).strip() + '\n')
cenas = []
def dividir(texto, maximo=48):
    """Coreano é denso: ~48 caracteres ≈ 7-8 s de fala. Uma frase por cena, juntando só as muito curtas
    (corte mais rápido que nos outros canais, como no vídeo de referência)."""
    frases = [f.strip() for f in re.split(r"(?<=[.!?…])\s+", texto.replace("\n", " ")) if f.strip()]
    out, atual = [], ""
    for f in frases:
        if atual and (len(atual) + len(f) > maximo or len(atual) > 22):
            out.append(atual)
            atual = f
        else:
            atual = f"{atual} {f}".strip()
    if atual:
        out.append(atual)
    return out


bloco = 0
for n, (sec, txt) in enumerate(zip(secoes, caps), 1):
    for par in [p.strip() for p in re.split(r'\n\s*\n', txt) if p.strip()]:
        bloco += 1
        m = re.match(r'^\[([^\]]+)\]\s*', par)
        papel = m.group(1) if m else None
        if papel and re.match(r'^(쉼|pausa)', papel):
            continue
        for trecho in dividir(limpo(par)):
            cenas.append({"secao": sec, "capitulo": n, "narracao": trecho, "bloco": bloco,
                          **({"voz_papel": papel} if papel else {})})
for i, c in enumerate(cenas, 1):
    c["id"] = i
r = {"titulo": titulo, "canal": "coreano", "idioma_codigo": "ko", "voz": "usuario", "nicho": "D",
     "paleta_animacao": paleta, "grade": grade, "legenda": "intro_fim", "climas_musica": climas,
     "capitulos_texto": caps, "cenas": cenas, "tags": []}
json.dump(r, open(f'{P}/roteiro.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print(len(cenas), 'cenas')
