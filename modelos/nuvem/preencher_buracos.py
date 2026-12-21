"""preencher_buracos.py <audio> <palavras.json> <idioma>: transcreve de novo só os trechos > 2,5 s sem palavras de um
palavras.json já pronto (o modo em lote do Whisper às vezes descarta trechos inteiros; vídeo nuclear, 2026-12-05).
Depois rodar de novo `doc_voz.py <pasta> alinhar` e `conferir_narracao.py <pasta>`."""
import json, os, subprocess, sys
import numpy as np
from faster_whisper import WhisperModel

audio, arq, idioma = sys.argv[1:4]
palavras = json.load(open(arq))
# palavra "esticada" por cima de um trecho que o Whisper não ouviu (vídeo nuclear: "los" de 411 a 420 s): descartar
esticadas = [w for w in palavras if w["e"] - w["s"] > 2.5]
palavras = [w for w in palavras if w["e"] - w["s"] <= 2.5]
print(len(esticadas), "palavras esticadas descartadas")
bruto = subprocess.run(["ffmpeg", "-v", "error", "-i", audio, "-f", "f32le", "-ac", "1", "-ar", "16000", "-"],
                       capture_output=True, check=True).stdout
som = np.frombuffer(bruto, dtype=np.float32)
buracos, ant = [], 0.0
for w in palavras + [{"s": len(som) / 16000, "e": len(som) / 16000}]:
    if w["s"] - ant > 2.5:
        buracos.append((max(0.0, ant - 0.3), w["s"] + 0.3))
    ant = max(ant, w["e"])
print(len(buracos), "buracos")
modelo = WhisperModel("large-v3-turbo", device="cpu", compute_type="int8", cpu_threads=max(1, (os.cpu_count() or 4) - int(os.environ.get("NUCLEOS_LIVRES", "2" if os.name == "nt" else "0"))))
for ini, fim in buracos:
    segs, _ = modelo.transcribe(som[int(ini * 16000):int(fim * 16000)], language=idioma, word_timestamps=True,
                                vad_filter=False, condition_on_previous_text=False)
    novas = [{"w": w.word.strip(), "s": round(w.start + ini, 3), "e": round(w.end + ini, 3)}
             for seg in segs for w in seg.words or []]
    novas = [w for w in novas if not any(abs(w["s"] - x["s"]) < 0.05 for x in palavras)]
    palavras += novas
    print(f"  {ini:.0f}-{fim:.0f} s: +{len(novas)} palavras", flush=True)
palavras.sort(key=lambda w: w["s"])
json.dump(palavras, open(arq, "w"), ensure_ascii=False)
