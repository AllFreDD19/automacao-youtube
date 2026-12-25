"""Amostra da voz Chatterbox (Resemble AI, licença MIT) para comparar com o Brian e a Ava do Edge TTS.

Uso: python chatterbox_amostra.py <saida_pasta> [referencia.wav]
- Sem referência: voz padrão do modelo. Com referência: imita o TIMBRE do arquivo (usar só voz nossa/sintética,
  ex.: um trecho de 10 s da narração da Ava; NUNCA voz de pessoa real).
- exaggeration (0,25-1,0) = quanta emoção; cfg_weight (0-1) = ritmo (mais baixo = mais lento e calmo).
- O áudio sai com marca d'água inaudível da Resemble (Perth), padrão do modelo.
No Windows (RTX 3050): device="cuda" (detecta sozinho). Na nuvem (CPU): ~35 s por frase de 9 s.
"""
import sys
from pathlib import Path

import torch
import torchaudio as ta
from chatterbox.tts import ChatterboxTTS

TEXTO = ("Hi, I'm Ava, and this is So Why Do We? The channel where we take the strange things your own mind does, "
         "and ask what the science really says.")

saida = Path(sys.argv[1])
saida.mkdir(parents=True, exist_ok=True)
ref = sys.argv[2] if len(sys.argv) > 2 else None
dev = "cuda" if torch.cuda.is_available() else "cpu"
torch.set_num_threads(max(1, (torch.get_num_threads() or 4) - 2))
modelo = ChatterboxTTS.from_pretrained(device=dev)
for nome, exa, cfg in [("calma", 0.4, 0.5), ("expressiva", 0.7, 0.35)]:
    wav = modelo.generate(TEXTO, audio_prompt_path=ref, exaggeration=exa, cfg_weight=cfg)
    arq = saida / f"chatterbox_{nome}{'_timbre_ref' if ref else ''}.wav"
    ta.save(str(arq), wav, modelo.sr)
    print("ok", arq)
