# cadeia_editar.sh <projeto>[:<projeto-do-short-avulso>] ... — um por vez: meta, editar, shorts, pacote --soltos;
# o short avulso (mini projeto) é gerado e copiado para entregas/<projeto>/short_1.mp4/.txt
cd "$(dirname "$0")/../.."
for item in "$@"; do
  p=${item%%:*}; s=${item#*:}; [ "$s" = "$item" ] && s=""
  if [ ! -f projetos/$p/meta.json ] || ! grep -q descricao_youtube projetos/$p/meta.json; then
    echo "ERRO $p: falta meta.json com descricao_youtube (o vídeo sairia sem descrição); pulando"; continue; fi
  python3 modelos/nuvem/aplicar_meta.py projetos/$p
  ls projetos/$p/thumb_*.jpg >/dev/null 2>&1 || echo "AVISO $p: sem thumb_*.jpg (a entrega sairia sem thumbs; o Sudão saiu assim em 2026-12-20)"
  python3 modelos/nuvem/checar_embalagem.py projetos/$p || true
  python3 modelos/doc_voz.py projetos/$p editar
  python3 modelos/nuvem/fazer_shorts.py projetos/$p
  python3 modelos/nuvem/pacote.py --soltos projetos/$p
  if [ -n "$s" ]; then
    python3 modelos/nuvem/registrar.py projetos/$s
    [ -f projetos/$s/shorts/short_1.mp4 ] || python3 modelos/nuvem/fazer_shorts.py projetos/$s
    cp projetos/$s/shorts/short_1.mp4 entregas/$p/short_1.mp4; cp projetos/$s/shorts/short_1.txt entregas/$p/short_1.txt
  fi
  echo "PRONTO $p"
done
