#!/bin/bash
# Traz para ESTA sessão as melhorias feitas em outra sessão (outro branch), sem perder o que esta já fez.
# Uso (na pasta da ferramenta):  bash modelos/nuvem/puxar_melhorias.sh [branch]
# Padrão: o branch do motor de motion/estilo documentário/retenção (claude/cool-ritchie-vmtvgh).
# Sessões NOVAS da nuvem começam do "main": se o dono já juntou tudo no main, não precisa rodar nada.
set -e
B="${1:-claude/cool-ritchie-vmtvgh}"
cd "$(dirname "$0")/../.."
git config merge.union.driver true 2>/dev/null || true
if ! git diff --quiet || ! git diff --cached --quiet; then
  echo "Há mudanças não salvas: faça commit antes (git add -A && git commit -m '...')."; exit 1; fi
for i in 1 2 3 4; do git fetch -q origin "$B" && break; sleep $((i*2)); done
ANTES=$(git rev-parse HEAD)
if git merge --no-edit FETCH_HEAD; then
  echo "OK: melhorias de $B juntadas ($(git rev-list --count $ANTES..HEAD) commits novos)."
else
  # temas_usados.md e metricas.jsonl só crescem: junta as duas listas
  for f in temas_usados.md referencias_canais/metricas.jsonl; do
    if git diff --name-only --diff-filter=U | grep -qx "$f"; then
      git show :2:"$f" > /tmp/_a; git show :3:"$f" > /tmp/_b
      git merge-file -p --union /tmp/_a <(git show :1:"$f" 2>/dev/null || true) /tmp/_b > "$f"; git add "$f"; fi
  done
  if git diff --name-only --diff-filter=U | grep -q .; then
    echo "Conflito em: $(git diff --name-only --diff-filter=U | tr '\n' ' ') — peça ao Claude desta sessão para resolver."; exit 1; fi
  git commit -q --no-edit && echo "OK: juntado (listas unidas)."
fi
pip install -q -r requirements.txt 2>/dev/null || true
echo "Pronto. Modelos novos: python -m automacao.estilo_doc avaliar | python -m automacao.mapas globo"
