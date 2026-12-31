"""trilha.py (2026-12-30; dono: "coloque alguma música também"): a faixa antiga (Echoes of Time) só tinha grave e sumia em
celular/caixa pequena. Agora a trilha troca de faixa por PARTE do vídeo e o volume é acertado pelo que se OUVE (acima de 300 Hz).
storyboard: "trilha": [{"faixa": "psico/Cipher", "ate": "<trecho da fala>"}, ..., {"faixa": "psico/Inspired"}]  (a última vai até o fim)"""
import re
import subprocess

from automacao import config

ALVO = -27.0  # LUFS acima de 300 Hz, antes do recuo sob a voz (voz ~ -19)


def nivel(arq, filtro="highpass=f=300,highpass=f=300"):
    r = subprocess.run([config.ffmpeg(), "-hide_banner", "-nostats", "-i", str(arq), "-t", "150", "-af",
                        filtro + ",ebur128=framelog=quiet", "-f", "null", "-"], capture_output=True, text=True).stderr
    return float(re.findall(r"I:\s+(-?[\d.]+) LUFS", r)[-1])


def _emenda(arq, dur, tmp):
    """Faixa mais curta que a parte: tira o silêncio e o fim que vai sumindo e recomeça com fusão de 3 s, sem buraco (2026-12-31)."""
    import numpy as np
    from scipy.io import wavfile
    b = subprocess.run([config.ffmpeg(), "-v", "error", "-i", str(arq), "-ac", "2", "-ar", "48000", "-f", "s16le", "-"], capture_output=True, check=True).stdout
    a = np.frombuffer(b, "<i2").reshape(-1, 2).astype("float32")
    J = 48000
    n = len(a) // J
    d = 20 * np.log10(np.sqrt((a[:n * J].reshape(n, -1) ** 2).mean(1)) + 1e-3)
    bons = np.flatnonzero(d > np.median(d) - 8)
    a = a[max(0, np.flatnonzero(np.abs(a).max(1) > 180)[0]):(bons[-1] + 1) * J]
    F, out = 3 * J, a
    r = np.linspace(0, 1, F, dtype="float32")[:, None]
    while len(out) < dur * J:
        out = np.concatenate([out[:-F], out[-F:] * np.sqrt(1 - r) + a[:F] * np.sqrt(r), a[F:]])
    wavfile.write(tmp, J, np.clip(out[:int(dur * J) + 1], -32767, 32767).astype("<i2"))
    return tmp


def montar(partes, destino, total, alvo=ALVO):
    """partes = [(caminho, t0, t1, ganho_extra)]; uma entra enquanto a outra sai (2,5 s)."""
    F, cmd, fl = 2.5, [config.ffmpeg(), "-y", "-v", "error"], []
    for i, (arq, t0, t1, extra) in enumerate(partes):
        ini, dur = max(0, t0 - F / 2), min(total, t1 + F / 2) - max(0, t0 - F / 2)
        tmp = _emenda(arq, dur, str(destino) + f".{i}.wav")
        cmd += ["-i", tmp]
        g = max(-24, min(6, alvo - nivel(arq))) + extra
        fl.append(f"[{i}:a]aresample=48000,aformat=channel_layouts=stereo,atrim=0:{dur:.3f},"
                  f"volume={g:.2f}dB,afade=t=in:d={F if i else .4},afade=t=out:st={max(0, dur - F):.3f}:d={F},adelay={int(ini * 1000)}:all=1[m{i}]")
        print(f"  trilha: {ini:6.1f}-{ini + dur:6.1f} s  {arq.stem} ({g:+.1f} dB)")
    fl.append("".join(f"[m{i}]" for i in range(len(partes))) + f"amix=inputs={len(partes)}:normalize=0:duration=longest[a]")
    subprocess.run(cmd + ["-filter_complex", ";".join(fl), "-map", "[a]", "-t", f"{total:.3f}", str(destino)], check=True)
    from pathlib import Path
    for i in range(len(partes)):
        Path(str(destino) + f".{i}.wav").unlink()
    return destino
