#!/usr/bin/env bash
# Prepara o Linux da nuvem (Claude Code) para a ferramenta. Rodar uma vez no começo de cada sessão nova:
#   bash instalar_nuvem.sh
# Leva ~1 min. O modelo do Whisper (~1,6 GB) baixa sozinho na primeira transcrição.
set -e
cd "$(dirname "$0")"
command -v ffmpeg >/dev/null || { apt-get update -q && apt-get install -y -q ffmpeg; }
fc-match Arial | grep -qi liberation || apt-get install -y -q fonts-liberation >/dev/null 2>&1 \
  || { apt-get update -q >/dev/null 2>&1 && apt-get install -y -q fonts-liberation >/dev/null; }
pip install -q --root-user-action=ignore faster-whisper==1.2.1 edge-tts==7.3.1 yt-dlp==2026.10.26 "rembg[cpu]" openai python-dotenv requests pillow numpy opencv-python-headless onnxruntime
# gerador local de animações (fila_animacoes --local): torch CPU + diffusers (só rodas prontas)
pip install -q --root-user-action=ignore torch torchvision --index-url https://download.pytorch.org/whl/cpu
pip install -q --root-user-action=ignore --only-binary=:all: spandrel  # ampliar poses do Disciple (thumbs)
pip install -q --root-user-action=ignore --only-binary=:all: diffusers "transformers==4.57.1" peft accelerate
mkdir -p projetos musicas
python3 -c "import automacao.config, faster_whisper, edge_tts; print('ferramenta OK (nuvem)')"
# música de fundo (sem ela o editar faz vídeo sem trilha): incompetech primeiro; se cair, Commons em segundo plano (lento)
ls musicas/tenso/*.mp3 >/dev/null 2>&1 || python3 main.py musica baixar >/dev/null 2>&1 || \
  { nohup python3 modelos/nuvem/musica_commons.py > musicas/baixando.log 2>&1 & echo "baixando músicas do Commons (musicas/baixando.log)"; }
