# cadeia_whisper.sh <pasta>:<idioma> ... — transcreve e alinha um projeto por vez (Whisper pesa; nunca dois juntos)
cd "$(dirname "$0")/../.."
for item in "$@"; do
  p=${item%%:*}; l=${item##*:}
  python3 -m automacao.transcrever $p/narracao_usuario.mp3 $p/palavras.json $l && python3 modelos/doc_voz.py $p alinhar && python3 modelos/nuvem/conferir_narracao.py $p
  echo "ALINHADO $p"
done
