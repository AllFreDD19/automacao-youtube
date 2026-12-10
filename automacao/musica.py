"""Música de fundo por clima: biblioteca em musicas/<clima>/ (cada faixa com um .txt de crédito ao lado).

Faixas iniciais: Kevin MacLeod (incompetech.com), licença CC BY 4.0, grátis e válida também fora do YouTube
(Instagram, TikTok); exige o crédito na descrição, que a edição põe sozinha. Climas montados pelo nome/estilo das
faixas, sem ouvir: o dono ouve e troca as que não combinarem (basta apagar o .mp3 e o .txt ou pôr outras faixas
com o seu .txt na pasta do clima).

Uso: python main.py musica baixar      (baixa e normaliza a biblioteca inicial)
     python main.py musica listar
"""
import random
import subprocess
import urllib.parse

import requests

from . import config

CREDITO = ('"{titulo}" Kevin MacLeod (incompetech.com)\n'
           "Licensed under Creative Commons: By Attribution 4.0 License\n"
           "http://creativecommons.org/licenses/by/4.0/")
CATALOGO = {
    # documentário de guerra, queda, colapso (Impérios Caídos)
    "tenso": ["Lightless Dawn", "Ossuary 6 - Air", "Long Note Four", "Impact Lento", "Aftermath", "Gathering Darkness"],
    # tragédia, fim de uma era, despedida
    "melancolico": ["Dark Times", "Despair and Triumph", "Heartbreaking", "Sad Trio", "Bittersweet"],
    # filosofia, reflexão, calma (Le Disciple)
    "sereno": ["Clean Soul", "Meditation Impromptu 01", "Meditation Impromptu 02", "At Rest", "Long Note Two",
               "Healing"],
    # enigmas, segredos, mistérios da história
    "misterio": ["Echoes of Time", "Ossuary 5 - Rest", "Night Vigil", "Unseen Horrors"],
    # canal coreano (2026-12-10, referência do dono: música presente, em harmonia com a voz)
    # estilo oriental / contemplativo (koto, flauta, cordas pentatônicas)
    "oriente": ["Ascending the Vale", "Ishikari Lore", "Eastern Thought", "Thatched Villagers"],
    # piano e cordas íntimos: confissão, perda, ternura
    "piano": ["Dreams Become Real", "Lasting Hope", "Peaceful Desolation", "Wounded", "Touching Moments Two - Higher",
              "Touching Moments Four - Melody", "Sincerely", "Inner Light", "Snowdrop", "Eternal Hope"],
    # crescendo para a revelação e o clímax
    "ascensao": ["Floating Cities", "Heroic Age", "Majestic Hills", "Prelude and Action", "Sovereign Quarter"],
    # ambiente noturno, meditação guiada
    "noite": ["Ethereal Relaxation", "Dreamer", "Spacial Harvest", "Nowhere Land", "Mesmerize", "Garden Music"],
}
ALVO_LUFS = -20  # todas as faixas no mesmo volume antes da mistura (as originais variam de -12 a -36 LUFS)
EXTENSOES = (".mp3", ".wav", ".m4a", ".ogg")


def baixar(climas=None):
    for clima, titulos in CATALOGO.items():
        if climas and clima not in climas:
            continue
        pasta = config.PASTA_MUSICAS / clima
        pasta.mkdir(parents=True, exist_ok=True)
        for titulo in titulos:
            destino = pasta / f"{titulo}.mp3"
            if destino.exists():
                continue
            url = ("https://incompetech.com/music/royalty-free/mp3-royaltyfree/"
                   + urllib.parse.quote(titulo) + ".mp3")
            r = requests.get(url, timeout=120, headers={"User-Agent": config.USER_AGENT})
            if not r.ok:
                print(f"  {titulo}: erro {r.status_code}")
                continue
            bruto = pasta / f"_{titulo}.mp3"
            bruto.write_bytes(r.content)
            subprocess.run([config.ffmpeg(), "-y", "-loglevel", "error", "-i", str(bruto),
                            "-af", f"loudnorm=I={ALVO_LUFS}:TP=-2:LRA=11", "-ar", "48000", "-b:a", "192k",
                            str(destino)], check=True)
            bruto.unlink()
            destino.with_suffix(".txt").write_text(CREDITO.format(titulo=titulo), encoding="utf-8")
            print(f"  {clima}/{titulo}")


def listar():
    for pasta in sorted(p for p in config.PASTA_MUSICAS.glob("*") if p.is_dir()):
        faixas = sorted(f.stem for f in pasta.iterdir() if f.suffix.lower() in EXTENSOES)
        print(f"{pasta.name} ({len(faixas)}): {', '.join(faixas)}")


def escolher(roteiro, duracao):
    """Faixas do clima do vídeo, embaralhadas, até cobrir `duracao` (mais 30 s de folga), e os créditos delas.

    Clima: campo "tom_musica" do roteiro.json; sem ele, o do canal (campo "canal" + config.MUSICA_CANAIS);
    sem nenhum dos dois, uma faixa solta da raiz de musicas/ (comportamento antigo). "tom_musica": "nenhuma" desliga.
    """
    clima = roteiro.get("tom_musica") or config.MUSICA_CANAIS.get(roteiro.get("canal", ""))
    if clima == "nenhuma":
        return [], []
    sequencia = roteiro.get("climas_musica")
    if sequencia:
        # uma faixa de cada clima, na ordem (ex.: oriente na abertura, piano no meio, ascensao na revelação),
        # como a trilha do vídeo de referência que muda de cor junto com a história
        escolhidas, total, i = [], 0.0, 0
        while total < duracao + 30 and i < 40:
            pasta = config.PASTA_MUSICAS / sequencia[min(i, len(sequencia) - 1)]
            opcoes = [p for p in pasta.glob("*") if p.suffix.lower() in EXTENSOES and not p.name.startswith("_")
                      and p not in escolhidas] or [p for p in pasta.glob("*") if p.suffix.lower() in EXTENSOES]
            if not opcoes:
                i += 1
                continue
            f = random.choice(opcoes)
            escolhidas.append(f)
            total += _duracao(f) - 4
            i += 1
        creditos = [f.with_suffix(".txt").read_text(encoding="utf-8").strip()
                    for f in dict.fromkeys(escolhidas) if f.with_suffix(".txt").exists()]
        return escolhidas, creditos
    pasta = config.PASTA_MUSICAS / clima if clima else config.PASTA_MUSICAS
    faixas = [p for p in pasta.glob("*") if p.suffix.lower() in EXTENSOES and not p.name.startswith("_")]
    if not faixas:
        if clima:
            print(f"  sem músicas em musicas/{clima} (rode: python main.py musica baixar); vídeo sem música")
        return [], []
    random.shuffle(faixas)
    escolhidas, total = [], 0.0
    while total < duracao + 30:
        f = faixas[len(escolhidas) % len(faixas)]
        escolhidas.append(f)
        total += _duracao(f) - 4  # 4 s de fusão entre faixas
        if len(escolhidas) > 40:
            break
    creditos = []
    for f in dict.fromkeys(escolhidas):
        txt = f.with_suffix(".txt")
        if txt.exists():
            creditos.append(txt.read_text(encoding="utf-8").strip())
        else:
            print(f"  ATENÇÃO: {f.name} sem .txt de crédito ao lado; confira a licença antes de publicar")
    return escolhidas, creditos


def faixa_solta(clima=None):
    """Uma faixa para vídeos curtos ou de jogo: do clima pedido, senão da raiz de musicas/, senão de qualquer clima."""
    pastas = [config.PASTA_MUSICAS / clima] if clima else []
    pastas += [config.PASTA_MUSICAS, *sorted(p for p in config.PASTA_MUSICAS.glob("*") if p.is_dir())]
    for pasta in pastas:
        faixas = [p for p in pasta.glob("*") if p.suffix.lower() in EXTENSOES and not p.name.startswith("_")]
        if faixas:
            return random.choice(faixas)
    return None


def _duracao(arquivo):
    r = subprocess.run([config.ffprobe(), "-v", "error", "-show_entries",
                        "format=duration", "-of", "csv=p=0", str(arquivo)], capture_output=True, text=True)
    try:
        return float(r.stdout.strip())
    except ValueError:
        return 120.0


def _expr_arco(pontos):
    """Expressão do FFmpeg (volume com eval=frame) que liga os pontos (t, ganho) por retas."""
    pontos = sorted(pontos)
    expr = f"{pontos[-1][1]:.3f}"
    for (t0, g0), (t1, g1) in reversed(list(zip(pontos, pontos[1:]))):
        if t1 <= t0:
            continue
        expr = f"if(lt(t,{t1:.2f}),{g0:.3f}+({g1 - g0:.3f})*(t-{t0:.2f})/{t1 - t0:.2f},{expr})"
    return f"if(lt(t,{pontos[0][0]:.2f}),{pontos[0][1]:.3f},{expr})"


def arco_padrao(duracao):
    """Arco do canal coreano (como no teaser de referência: começa baixo, cresce até o clímax perto de 3/4 do vídeo e
    cai no fim). Ganhos multiplicam o volume do canal."""
    d = duracao
    return [(0, 0.55), (20, 0.95), (d * 0.30, 0.8), (d * 0.55, 0.9), (d * 0.74, 1.3), (d * 0.86, 1.0),
            (max(d - 25, d * 0.9), 0.85), (d, 0.5)]


def filtro_mistura(n_faixas, primeira_entrada, duracao, canal=None, arco=None):
    """Filtro do FFmpeg: emenda as faixas com fusão de 4 s, deixa baixo, abaixa mais sob a voz (ducking) e
    some no fim. Entradas: [0:a] = narração; [primeira_entrada..] = faixas. Saída: [a].
    canal com perfil em config.MISTURA_CANAIS (ex.: coreano): música mais alta, ducking leve e `arco` de volume
    [(segundo, ganho), ...] (sem arco, o padrão do canal)."""
    perfil = config.MISTURA_CANAIS.get(canal or "", {})
    partes = []
    atual = f"[{primeira_entrada}:a]"
    for i in range(1, n_faixas):
        prox = f"[{primeira_entrada + i}:a]"
        partes.append(f"{atual}{prox}acrossfade=d=4:c1=tri:c2=tri[mx{i}]")
        atual = f"[mx{i}]"
    fim = max(duracao - 4, 0)
    volume = perfil.get("volume", config.MUSICA_VOLUME)
    arco_txt = ""
    if perfil:
        arco_txt = f",volume='{_expr_arco(arco or arco_padrao(duracao))}':eval=frame"
    partes.append(f"{atual}aformat=sample_rates=48000:channel_layouts=stereo,volume={volume}{arco_txt},"
                  f"afade=t=in:d=3,afade=t=out:st={fim:.2f}:d=4,atrim=0:{duracao:.2f}[mus]")
    partes.append("[0:a]asplit=2[voz][chave]")
    # Ducking: sob a fala a música cai mais ~6-8 dB; nas pausas volta devagar (sem "bombear").
    # Perfil do canal (coreano): cai só ~3-4 dB e volta mais devagar, a música acompanha a voz em vez de sumir.
    partes.append(f"[mus][chave]sidechaincompress=threshold={perfil.get('threshold', 0.02)}:"
                  f"ratio={perfil.get('ratio', 5)}:attack=40:release={perfil.get('release', 900)}[musb]")
    if perfil.get("alvo_lufs"):  # volume final do vídeo como o da referência (-15,7 LUFS), sem estourar
        partes.append("[voz][musb]amix=inputs=2:duration=first:dropout_transition=0:normalize=0,"
                      f"loudnorm=I={perfil['alvo_lufs']}:TP=-1.5:LRA=11[a]")
    else:
        partes.append("[voz][musb]amix=inputs=2:duration=first:dropout_transition=0:normalize=0[a]")
    return ";".join(partes)
