# Testar a voz Chatterbox no Windows (RTX 3050) — opcional

Chatterbox (Resemble AI, licença MIT, grátis, uso comercial): voz em inglês mais expressiva, com controle de emoção.
Na nuvem roda no processador (~4 s por 1 s de fala: 15 min de vídeo ≈ 1 h, dá para usar); no seu PC usa a placa. Instalar num AMBIENTE SEPARADO: ele exige torch 2.6 e
quebraria o Whisper/CLIP da ferramenta se fosse instalado junto (aconteceu na nuvem em 2026-12-25 e foi desfeito).

## Passo a passo (PowerShell, na pasta do projeto)
1. `programas\python\tools\python.exe -m venv D:\venv_chatterbox`
2. `D:\venv_chatterbox\Scripts\pip install chatterbox-tts "setuptools<81"`
3. Versão do torch com a placa: `D:\venv_chatterbox\Scripts\pip install torch==2.6.0 torchaudio==2.6.0 --index-url https://download.pytorch.org/whl/cu124`
4. Amostra: `D:\venv_chatterbox\Scripts\python modelos\voz\chatterbox_amostra.py amostras_chatterbox`
   (com o timbre da Ava: acrescente o caminho de um .wav de ~10 s da narração dela no fim)
5. A 1a vez baixa o modelo (~3 GB). Depois, ~10-20 s por frase na RTX 3050.

## Regras
- Referência de timbre só com voz nossa/sintética (Brian, Ava). Nunca voz de pessoa real nem de ator.
- O modelo põe marca d'água inaudível (Perth) no áudio: é o padrão dele e não atrapalha.
- Só trocar a voz do canal depois de o dono comparar as amostras com o Edge TTS.
