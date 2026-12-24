"""Etapa 5: narração de cada cena. Inglês: Kokoro local; alemão: Piper local; outros idiomas: Edge TTS (gratuitos)."""
import asyncio
import json
from pathlib import Path
import re
import subprocess

import edge_tts
from edge_tts import communicate as _edge_communicate
from edge_tts import constants as _edge_constants

from . import config

# Desde 10/10/2026 a Microsoft recusa (erro 403) o endereço antigo do serviço de voz usado pelo edge-tts 7.2.8.
# Este endereço funciona (issue #490 do edge-tts; correção trazida da Fábrica de Vídeos do usuário em 24/10/2026).
# Quando sair uma versão corrigida do edge-tts, esta troca pode ser removida.
_edge_communicate.WSS_URL = ("wss://api.msedgeservices.com/tts/cognitiveservices/websocket/v1"
                             f"?Ocp-Apim-Subscription-Key={_edge_constants.TRUSTED_CLIENT_TOKEN}")


def duracao_audio(caminho):
    saida = subprocess.run(
        [config.ffprobe(), "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", str(caminho)],
        capture_output=True, text=True, check=True,
    )
    return float(saida.stdout.strip())


async def _narrar(texto, destino, voz, velocidade, limite, tom="+0Hz"):
    async with limite:
        for tentativa in range(3):
            try:
                # 2026-12-24: guarda também o tempo de cada palavra (WordBoundary do próprio Edge TTS): o
                # palavras.json sai exato, sem Whisper (destino.json ao lado do mp3)
                com = edge_tts.Communicate(texto, voz, rate=velocidade, pitch=tom, proxy=config.PROXY,
                                           boundary="WordBoundary")
                audio, palavras = bytearray(), []
                async for parte in com.stream():
                    if parte["type"] == "audio":
                        audio += parte["data"]
                    elif parte["type"] == "WordBoundary":
                        s0 = parte["offset"] / 1e7
                        palavras.append({"w": parte["text"], "s": round(s0, 3),
                                         "e": round(s0 + parte["duration"] / 1e7, 3)})
                if not audio:
                    raise RuntimeError("sem áudio")
                Path(destino).write_bytes(bytes(audio))
                Path(destino).with_suffix(".json").write_text(json.dumps(palavras, ensure_ascii=False), encoding="utf-8")
                return
            except Exception:
                if tentativa == 2:
                    raise
                await asyncio.sleep(3)


async def _narrar_todas(tarefas, voz, velocidade, em_paralelo, tom="+0Hz"):
    limite = asyncio.Semaphore(em_paralelo)
    await asyncio.gather(*(_narrar(texto, destino, voz, velocidade, limite, tom) for texto, destino in tarefas))


# Equalização da voz (aproxima o timbre da gravação original do canal). "leve" = um pouco mais grave e menos
# brilho: na comparação de 2026-11-20 deixou o centroide espectral igual ao do canal francês (~1.120 Hz).
EQ_VOZ = {
    "leve": "bass=g=1.5:f=140,equalizer=f=3200:t=q:w=1.2:g=-2,equalizer=f=7000:t=q:w=1:g=-1.5",
    # voz feminina mais suave: tira o "brilho metálico" (3-6 kHz), corta o chiado acima de 9 kHz e dá um pouco de corpo
    "suave": "equalizer=f=250:t=q:w=1:g=1.5,equalizer=f=4200:t=q:w=1.4:g=-3.5,equalizer=f=6500:t=q:w=1:g=-2,lowpass=f=9500",
}


def _usa_kokoro(roteiro, voz):
    """Kokoro só para inglês (não tem alemão; português e espanhol dele são fracos) e quando nenhuma voz do Edge
    foi pedida no comando (--voz en-US-...)."""
    if config.VOZ_PROVEDOR != "kokoro" or (voz and "Neural" in voz):
        return False
    return roteiro.get("idioma_codigo", "").startswith("en") or (roteiro.get("voz") or "").startswith("en-")


# Pronúncias corrigidas só na voz (a legenda continua com o texto original), no formato do Kokoro: [palavra](/fonemas/).
# Conferir nomes novos com: misaki.en.G2P(...)("palavra") antes de narrar.
PRONUNCIA_KOKORO = {
    "NCAP": "[NCAP](/ˈɛnkˌæp/)",
    "ISOFIX": "[ISOFIX](/ˈIsOfˌɪks/)",
}


def _pronuncia(texto, extra=None):
    """Troca só palavras inteiras ("Ju" não pega "July" nem "Junkers"). `extra` = {"Udet": "/ˈudɛt/"} do roteiro.json
    (campo "pronuncia"), para nomes próprios de cada vídeo."""
    import re
    trocas = dict(PRONUNCIA_KOKORO)
    trocas.update({p: f"[{p}]({f})" for p, f in (extra or {}).items()})
    for palavra in sorted(trocas, key=len, reverse=True):
        texto = re.sub(rf"(?<![\w\[]){re.escape(palavra)}(?![\w\]])", lambda _: trocas[palavra], texto)
    return texto


def _narrar_kokoro(tarefas, voz, extra=None):
    import numpy as np
    import soundfile as sf
    from kokoro import KPipeline

    # a primeira letra da voz diz o sotaque: a = americano, b = britânico
    pipe = KPipeline(lang_code=voz[0], repo_id="hexgrad/Kokoro-82M")
    for n, (texto, destino) in enumerate(tarefas, 1):
        audio = np.concatenate([a.cpu().numpy() for _, _, a in pipe(_pronuncia(texto, extra), voice=voz, speed=config.VOZ_KOKORO_VELOCIDADE)])
        wav = destino.with_suffix(".wav")
        sf.write(wav, audio, 24000)
        # mp3 como o Edge, para o resto da ferramenta não mudar nada
        subprocess.run([config.ffmpeg(), "-y", "-loglevel", "error", "-i", str(wav), "-b:a", "192k", str(destino)],
                       check=True)
        wav.unlink()
        if n % 20 == 0:
            print(f"    {n}/{len(tarefas)}")


def _voz_piper(roteiro, voz):
    """Piper local para alemão e espanhol (o Edge dá 403), a menos que uma voz do Edge seja pedida no comando."""
    if voz:
        return voz if voz.startswith("piper:") else None
    if (roteiro.get("voz") or "").startswith("piper:"):
        return roteiro["voz"]
    if roteiro.get("idioma_codigo", "").startswith("de"):
        return config.VOZ_PIPER_ALEMAO
    if roteiro.get("idioma_codigo", "").startswith("es"):
        return config.VOZ_PIPER_ESPANHOL
    if roteiro.get("idioma_codigo", "").startswith("fr"):
        return config.VOZ_PIPER_FRANCES
    return None


def _respeitar_grafia(texto, extra=None):
    """Troca só no que a voz fala (a legenda usa o texto original) nomes que o Piper lê errado, ex.:
    {"Xinyi": "Chinyi"} no campo "pronuncia_piper" do roteiro.json. Casa palavra inteira."""
    for original, falado in (extra or {}).items():
        texto = re.sub(rf"(?<!\w){re.escape(original)}(?!\w)", falado, texto)
    return texto


def _narrar_piper(tarefas, voz, extra=None):
    import wave
    from piper import PiperVoice, SynthesisConfig

    modelo, _, locutor = voz.removeprefix("piper:").partition("#")
    v = PiperVoice.load(str(config.RAIZ / "vozes_piper" / f"{modelo}.onnx"))
    mapa = v.config.speaker_id_map or {}
    cfg = SynthesisConfig(speaker_id=mapa.get(locutor, int(locutor) if locutor.isdigit() else None),
                          length_scale=config.VOZ_PIPER_LENGTH_SCALE)
    for n, (texto, destino) in enumerate(tarefas, 1):
        wav = destino.with_suffix(".wav")
        with wave.open(str(wav), "wb") as w:
            v.synthesize_wav(_respeitar_grafia(texto, extra), w, syn_config=cfg)
        subprocess.run([config.ffmpeg(), "-y", "-loglevel", "error", "-i", str(wav), "-b:a", "192k", str(destino)],
                       check=True)
        wav.unlink()
        if n % 20 == 0:
            print(f"    {n}/{len(tarefas)}")


def narrar_cenas(roteiro, pasta_projeto, voz=None, velocidade=None, em_paralelo=6):
    piper = _voz_piper(roteiro, voz)
    kokoro = not piper and _usa_kokoro(roteiro, voz)
    voz = piper or ((voz or config.VOZ_KOKORO) if kokoro else (voz or roteiro.get("voz") or config.VOZ))
    velocidade = velocidade or config.VOZ_VELOCIDADE
    pasta = pasta_projeto / "audio"
    pasta.mkdir(exist_ok=True)
    destinos = {cena["id"]: pasta / f"cena_{cena['id']:03d}.mp3" for cena in roteiro["cenas"]}
    tarefas = [(c["narracao"], destinos[c["id"]]) for c in roteiro["cenas"] if not destinos[c["id"]].exists()]
    if tarefas:
        if piper:
            print(f"  narrando {len(tarefas)} cena(s) com Piper ({voz})...")
            _narrar_piper(tarefas, voz, roteiro.get("pronuncia_piper"))
        elif kokoro:
            print(f"  narrando {len(tarefas)} cena(s) com Kokoro ({voz})...")
            _narrar_kokoro(tarefas, voz, roteiro.get("pronuncia"))
        else:
            print(f"  narrando {len(tarefas)} cena(s), {em_paralelo} por vez...")
            asyncio.run(_narrar_todas(tarefas, voz, velocidade, em_paralelo))
    for cena in roteiro["cenas"]:
        cena["audio"] = str(destinos[cena["id"]].relative_to(pasta_projeto))
        cena["duracao"] = round(duracao_audio(destinos[cena["id"]]), 3)
    total = sum(c["duracao"] for c in roteiro["cenas"])
    print(f"  narração total: {total / 60:.1f} min")
    return roteiro


def listar_vozes():
    vozes = asyncio.run(edge_tts.list_voices(proxy=config.PROXY))
    return [v for v in vozes if v["Locale"].startswith("pt-")]


def narrar_texto(texto, destino, voz, velocidade="+0%", tom="+0Hz", eq=None, papeis=None, pausa=0.45):
    """Narra um texto inteiro num arquivo só (substitui o Clipchamp). Parágrafos separados por linha em branco viram
    blocos narrados um a um (se um falhar, só ele é refeito) e são juntados com uma pausa curta, como no Clipchamp.

    Várias vozes (canal coreano, 2026-12-10): um parágrafo que começa com "[papel]" é narrado pela voz desse papel
    em `papeis` ({"청취자": {"voz": ..., "velocidade": ..., "tom": ...}}); sem marcador, a voz principal.
    Respiro só de música: um parágrafo "[쉼 4]" (ou "[pausa 4]") vira 4 s de silêncio na narração."""
    from pathlib import Path
    destino = Path(destino)
    papeis = papeis or {}
    blocos = [b.strip() for b in re.split(r"\n\s*\n", texto) if b.strip()]
    pasta = destino.parent / f"_{destino.stem}_blocos"
    pasta.mkdir(parents=True, exist_ok=True)
    import hashlib
    itens = []  # (tipo, texto ou segundos, destino, voz, velocidade, tom)
    ajustes = {}  # bloco -> perfil com "ganho" (dB) e/ou "eq" próprios do papel (ex.: voz secundária mais baixa)
    for i, b in enumerate(blocos, 1):
        m = re.match(r"^\[([^\]]+)\]\s*", b)
        marcador = m.group(1).strip() if m else None
        if marcador and re.match(r"^(쉼|pausa)\s*[\d.]+$", marcador):
            seg = float(re.findall(r"[\d.]+", marcador)[0])
            itens.append(("pausa", seg, pasta / f"silencio_{seg:.2f}.mp3", None, None, None))
            continue
        perfil = papeis.get(marcador, {}) if marcador else {}
        corpo = b[m.end():].strip() if m else b
        v, vel, t = perfil.get("voz", voz), perfil.get("velocidade", velocidade), perfil.get("tom", tom)
        chave = hashlib.sha1(f"{v}|{vel}|{t}|{corpo}".encode()).hexdigest()[:10]
        itens.append(("fala", corpo, pasta / f"bloco_{i:03d}_{chave}.mp3", v, vel, t))
        if perfil.get("ganho") or perfil.get("eq"):
            ajustes[itens[-1][2]] = perfil
    validos = {d for tipo, _, d, *_ in itens}
    for velho in pasta.glob("bloco_*.mp3"):
        if velho not in validos:
            velho.unlink()
    falas = [x for x in itens if x[0] == "fala"]
    nvozes = sorted({x[3] for x in falas})
    print(f"  {len(blocos)} bloco(s), {len(texto):,} caracteres, voz {', '.join(nvozes)} ({velocidade}, tom {tom}, eq {eq or '-'})")

    def narrar(lista, paralelo):
        grupos = {}
        for _, corpo, d, v, vel, t in lista:
            grupos.setdefault((v, vel, t), []).append((corpo, d))
        for (v, vel, t), tarefas in grupos.items():
            asyncio.run(_narrar_todas(tarefas, v, vel, paralelo, t))

    faltam = [x for x in falas if not x[2].exists() or x[2].stat().st_size == 0]
    if faltam:
        narrar(faltam, 4)
    # 2026-12-05: a voz online às vezes devolve um bloco CORTADO (status ok, áudio curto): o vídeo nuclear perdeu dois
    # parágrafos e metade de um CTA. Fala normal tem 15-18 caracteres por segundo; acima de 26 o bloco está incompleto.
    # (coreano: ~6-8 sílabas por segundo; o limite de 26 também pega bloco vazio)
    for tentativa in range(3):
        ruins = []
        for x in falas:
            d = x[2]
            dur = duracao_audio(d) if d.exists() and d.stat().st_size else 0
            if not dur or len(x[1]) / dur > 26:
                ruins.append(x)
                d.unlink(missing_ok=True)
        if not ruins:
            break
        print(f"  {len(ruins)} bloco(s) cortado(s) ou vazio(s): narrando de novo (tentativa {tentativa + 1})")
        narrar(ruins, 2)
    for tipo, seg, d, *_ in itens:
        if tipo == "pausa" and not d.exists():
            subprocess.run([config.ffmpeg(), "-y", "-loglevel", "error", "-f", "lavfi", "-i",
                            "anullsrc=r=24000:cl=mono", "-t", f"{seg:.2f}", "-b:a", "48k", str(d)], check=True)
    # papel com ganho/eq próprio (So Why Do We?, 2026-12-23: a Ava estava mais alta e áspera que o narrador)
    for d, perfil in ajustes.items():
        aj = d.with_name(d.stem + "_aj.mp3")
        filtros = [f"volume={perfil.get('ganho', 0)}dB"] + ([EQ_VOZ.get(perfil["eq"], perfil["eq"])] if perfil.get("eq") else [])
        subprocess.run([config.ffmpeg(), "-y", "-loglevel", "error", "-i", str(d), "-af", ",".join(filtros),
                        "-ar", "24000", "-ac", "1", "-b:a", "96k", str(aj)], check=True)
    tarefas = [(None, d.with_name(d.stem + "_aj.mp3") if d in ajustes else d) for _, _, d, *_ in itens]
    sequencia = list(itens)
    pausa_seg = pausa
    pausa = pasta / f"pausa_{pausa_seg:.2f}.mp3"
    if not pausa.exists():
        subprocess.run([config.ffmpeg(), "-y", "-loglevel", "error", "-f", "lavfi", "-i",
                        "anullsrc=r=24000:cl=mono", "-t", f"{pausa_seg:.2f}", "-b:a", "48k", str(pausa)], check=True)
    lista = pasta / "lista.txt"
    itens = []
    for _, d in tarefas:
        itens += [d, pausa]
    lista.write_text("".join(f"file '{x.resolve().as_posix()}'\n" for x in itens[:-1]), encoding="utf-8")
    filtro = ["-af", EQ_VOZ[eq]] if eq in EQ_VOZ else []
    subprocess.run([config.ffmpeg(), "-y", "-loglevel", "error", "-f", "concat", "-safe", "0", "-i", str(lista),
                    *filtro, "-ar", "48000", "-ac", "2", "-b:a", "192k", str(destino)], check=True)
    # mapa de tempos dos blocos (canal coreano: as cenas saem daqui, sem Whisper; ver modelos/nuvem/alinhar_blocos.py)
    t, mapa, todas = 0.0, [], []
    for k, (tipo, corpo, d, *_) in enumerate(sequencia, 1):
        dur = duracao_audio(d)
        mapa.append({"bloco": k, "tipo": tipo, "texto": corpo if tipo == "fala" else None,
                     "ini": round(t, 3), "fim": round(t + dur, 3)})
        tempos = d.with_suffix(".json")
        if tipo == "fala" and tempos.exists():
            todas += [{"w": w["w"], "s": round(t + w["s"], 3), "e": round(t + w["e"], 3)}
                      for w in json.loads(tempos.read_text(encoding="utf-8"))]
        t += dur + (pausa_seg if k < len(sequencia) else 0)
    destino.with_name(destino.stem + "_blocos.json").write_text(json.dumps(mapa, ensure_ascii=False, indent=1),
                                                                encoding="utf-8")
    if todas and t > 0:  # cada bloco mp3 soma uns ms de enchimento que o arquivo final não tem: corrige a deriva
        fator = duracao_audio(destino) / (t + 0.0)
        todas = [{"w": w["w"], "s": round(w["s"] * fator, 3), "e": round(w["e"] * fator, 3)} for w in todas]
    if todas and len(todas) > 0.7 * len(re.sub(r"\[[^\]]*\]", "", texto).split()):
        # tempo exato de cada palavra (o motion usa como palavras.json; dispensa o Whisper)
        destino.with_name(destino.stem + "_palavras.json").write_text(json.dumps(todas, ensure_ascii=False),
                                                                      encoding="utf-8")
        print(f"  tempo das palavras: {destino.stem}_palavras.json ({len(todas)} palavras)")
    for x in pasta.iterdir():
        x.unlink()
    pasta.rmdir()
    total = duracao_audio(destino)
    print(f"  {destino} ({int(total // 60)} min {int(total % 60)} s)")
    return destino
