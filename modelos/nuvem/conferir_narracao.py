"""conferir_narracao.py <pasta>: confere se cada parágrafo do para_gravar.txt aparece na transcrição (palavras.json).
Pega áudio que perdeu ou repetiu trechos (ex.: blocos velhos reaproveitados). Mostra os parágrafos não achados."""
import json, re, sys, unicodedata
from difflib import SequenceMatcher
def norm(s):
    s = unicodedata.normalize("NFD", s.lower()); s = "".join(c for c in s if unicodedata.category(c) != "Mn")
    return re.findall(r"[a-z]+", s)
p = sys.argv[1]
pars = [b.strip() for b in re.split(r"\n\s*\n", open(f"{p}/para_gravar.txt", encoding="utf-8").read()) if b.strip()]
ouv = norm(" ".join(x["w"] for x in json.load(open(f"{p}/palavras.json"))))
txt = " ".join(ouv); faltam = 0
for i, b in enumerate(pars, 1):
    w = [x for x in norm(b) if len(x) > 3][:40]   # palavras longas (números viram dígitos no Whisper)
    achou = sum(1 for x in set(w) if x in set(ouv)) / max(1, len(set(w)))
    if achou < 0.6:
        faltam += 1; print(f"  parágrafo {i} ({achou:.0%}): {b[:80]}")
print(p, len(pars), "parágrafos,", faltam, "suspeitos")
