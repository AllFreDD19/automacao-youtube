"""Conta caracteres, gera para_gravar.txt e o roteiro.json com as cenas. Uso: prep.py <pasta> <titulo> <secoes|...>"""
import json, re, sys
sys.path.insert(0, '/home/user/automacao-youtube')
from automacao import roteiro
P, titulo, secoes = sys.argv[1], sys.argv[2], sys.argv[3].split("|"); PALETA = sys.argv[4] if len(sys.argv) > 4 else "reflexao"
t = open(f'{P}/roteiro_completo.txt').read()
caps = [c.strip() for c in re.split(r'^## \d+\s*$', t, flags=re.M)[1:]]
tot = sum(len(' '.join(c.split())) for c in caps)
print('caps', [len(' '.join(c.split())) for c in caps], 'total', tot, 'min', round(tot / 1120, 1), 'digitos', re.findall(r'\d', ''.join(caps))[:5])
linhas = [l for l in t.splitlines() if not l.startswith('#')]
open(f'{P}/para_gravar.txt', 'w').write(re.sub(r'\n{3,}', '\n\n', '\n'.join(linhas)).strip() + '\n')
cenas = []
for n, (sec, txt) in enumerate(zip(secoes, caps), 1):
    for trecho in roteiro._dividir_em_cenas(txt):
        cenas.append({"secao": sec, "capitulo": n, "narracao": trecho})
for i, c in enumerate(cenas, 1): c["id"] = i
r = {"titulo": titulo, "canal": "le-disciple", "idioma_codigo": "fr", "voz": "usuario", "nicho": "D",
     "paleta_animacao": PALETA, "tom_musica": "sereno", "capitulos_texto": caps, "cenas": cenas, "tags": []}
json.dump(r, open(f'{P}/roteiro.json', 'w'), ensure_ascii=False, indent=1)
print(len(cenas), 'cenas')
for c in cenas: print(c['id'], c['narracao'][:80])
