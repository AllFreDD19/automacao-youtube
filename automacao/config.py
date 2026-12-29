"""Configurações lidas do arquivo .env na raiz do projeto."""
import glob
import os
import shutil
from pathlib import Path

from dotenv import load_dotenv

RAIZ = Path(__file__).resolve().parent.parent
load_dotenv(RAIZ / ".env")

PASTA_PROJETOS = RAIZ / "projetos"
PASTA_MUSICAS = RAIZ / "musicas"
PASTA_FONTES = RAIZ / "fontes"

# A ferramenta roda no Windows do dono e no Linux do Claude Code na nuvem (desde 2026-11-18).
NO_WINDOWS = os.name == "nt"
_IMPACT = Path(os.environ.get("WINDIR", r"C:\Windows")) / "Fonts" / "impact.ttf"
# Fonte grossa das thumbnails e do texto na tela: Impact no Windows; no Linux, Anton (parecida, licença livre OFL,
# guardada em fontes/)
FONTE_TITULO = str(_IMPACT) if NO_WINDOWS and _IMPACT.exists() else str(PASTA_FONTES / "Anton-Regular.ttf")
FONTE_TITULO_NOME = "Impact" if NO_WINDOWS and _IMPACT.exists() else "Anton"
# A Anton é mais estreita que a Impact: no texto das legendas (libass) ela precisa de letra ~30% maior
FONTE_TITULO_ESCALA = 1.0 if FONTE_TITULO_NOME == "Impact" else 1.3
# Na nuvem a internet passa por um proxy; o Edge TTS (aiohttp) não lê HTTPS_PROXY sozinho
PROXY = os.environ.get("HTTPS_PROXY") or os.environ.get("https_proxy") or None

# ORDEM DO DONO (2026-12-29): no PC dele nada é gravado no disco interno; tudo no HD externo (D:). Caches de modelos,
# navegador e temporários ficam na pasta da ferramenta, e ela se recusa a rodar a partir do disco do Windows.
if NO_WINDOWS:
    if RAIZ.drive.upper() == os.environ.get("SystemDrive", "C:").upper():
        raise SystemExit(f"A ferramenta está em {RAIZ}, no disco interno. Ligue o HD externo e rode instalar.bat: "
                         "ele passa tudo para o D:. Nada foi gravado.")
    for _var, _sub in (("HF_HOME", "modelos_ia/hf"), ("TORCH_HOME", "modelos_ia/torch"), ("U2NET_HOME", "modelos_ia/u2net"),
                       ("PLAYWRIGHT_BROWSERS_PATH", "programas/navegadores"), ("PIP_CACHE_DIR", "temp/pip"),
                       ("TEMP", "temp"), ("TMP", "temp")):
        (RAIZ / _sub).mkdir(parents=True, exist_ok=True)
        os.environ[_var] = str(RAIZ / _sub)

# 2026-12-21: no notebook do dono a ferramenta travava o Claude e os outros programas: Whisper e gerador local
# usavam TODOS os núcleos e a edição abria 4 ffmpeg de uma vez, tudo em prioridade normal. No Windows agora:
# deixa núcleos livres e roda em prioridade "abaixo do normal" (os ffmpeg filhos herdam). Na nuvem nada muda.
# Ajustes no .env: NUCLEOS_LIVRES (padrão 2 no Windows) e CENAS_EM_PARALELO (padrão 2 no Windows, 4 no Linux).
NUCLEOS_LIVRES = int(os.environ.get("NUCLEOS_LIVRES", "2" if NO_WINDOWS else "0"))
NUCLEOS = max(1, (os.cpu_count() or 4) - NUCLEOS_LIVRES)
CENAS_EM_PARALELO = max(1, int(os.environ.get("CENAS_EM_PARALELO", "2" if NO_WINDOWS else "4")))
os.environ.setdefault("OMP_NUM_THREADS", str(NUCLEOS))  # PyTorch/onnxruntime/ctranslate2 sem limite próprio


def _prioridade_baixa():
    if os.environ.get("PRIORIDADE_NORMAL") == "1":
        return
    try:
        if NO_WINDOWS:
            import ctypes
            BELOW_NORMAL_PRIORITY_CLASS = 0x4000
            ctypes.windll.kernel32.SetPriorityClass(ctypes.windll.kernel32.GetCurrentProcess(),
                                                    BELOW_NORMAL_PRIORITY_CLASS)
    except Exception:  # noqa: BLE001  sem permissão: segue na prioridade normal
        pass


_prioridade_baixa()


def fonte_texto(tamanho, negrito=False):
    """Fonte comum (Arial no Windows; Liberation Sans ou DejaVu no Linux) para folhas de contato e rótulos."""
    from PIL import ImageFont
    nomes = (["arialbd.ttf", "LiberationSans-Bold.ttf", "DejaVuSans-Bold.ttf"] if negrito
             else ["arial.ttf", "LiberationSans-Regular.ttf", "DejaVuSans.ttf"])
    for nome in nomes:
        try:
            return ImageFont.truetype(nome, tamanho)
        except OSError:
            continue
    return ImageFont.load_default(size=tamanho)


def _registrar_fontes_linux():
    """As legendas (libass) acham fontes pelo fontconfig: copia as de fontes/ para a pasta de fontes do usuário."""
    if NO_WINDOWS or not PASTA_FONTES.exists():
        return
    destino = Path.home() / ".local" / "share" / "fonts"
    novas = [f for f in PASTA_FONTES.glob("*.ttf") if not (destino / f.name).exists()]
    if novas:
        destino.mkdir(parents=True, exist_ok=True)
        for f in novas:
            shutil.copy(f, destino / f.name)
        import subprocess
        subprocess.run(["fc-cache", "-f", str(destino)], capture_output=True)


_registrar_fontes_linux()


def _env(nome, padrao=""):
    return os.getenv(nome, padrao).strip()


# IA de texto (NVIDIA build / NIM, compatível com a API da OpenAI)
NVIDIA_API_KEY = _env("NVIDIA_API_KEY")
NVIDIA_BASE_URL = _env("NVIDIA_BASE_URL", "https://integrate.api.nvidia.com/v1")
NVIDIA_MODEL = _env("NVIDIA_MODEL", "nvidia/nemotron-3-ultra-550b-a55b")

# Pesquisa e visuais
YOUTUBE_API_KEY = _env("YOUTUBE_API_KEY")
PEXELS_API_KEY = _env("PEXELS_API_KEY")
PIXABAY_API_KEY = _env("PIXABAY_API_KEY")
UNSPLASH_ACCESS_KEY = _env("UNSPLASH_ACCESS_KEY")  # fotos de alta qualidade; chave "Demo" = 50 buscas por hora
IMAGEM_PROVEDOR = _env("IMAGEM_PROVEDOR", "pixabay").lower()  # pixabay | ia
# Parte das cenas que deve ser vídeo (o resto é imagem com zoom lento); 0.5 = metade, deixa o vídeo mais dinâmico
PROPORCAO_VIDEO = float(_env("PROPORCAO_VIDEO", "0.5"))

# Narração. Padrão desde 2026-10-12 (escolha do usuário): Kokoro local, voz am_michael, para roteiros em inglês
# (o Edge TTS passou a dar 403 por limite de IP). Outros idiomas continuam no Edge TTS (VOZ / VOZ_VELOCIDADE).
VOZ_PROVEDOR = _env("VOZ_PROVEDOR", "kokoro").lower()  # kokoro | edge
VOZ_KOKORO = _env("VOZ_KOKORO", "am_michael")
VOZ_KOKORO_VELOCIDADE = float(_env("VOZ_KOKORO_VELOCIDADE", "1.05"))
# Alemão: Piper local (o Edge segue com 403). Voz "piper:<modelo>#<locutor>", modelos em vozes_piper/.
# length_scale < 1 acelera (0,95 escolhido pelo usuário em 2026-10-12 nas amostras do marder-auto).
VOZ_PIPER_ALEMAO = _env("VOZ_PIPER_ALEMAO", "piper:de_DE-thorsten_emotional-medium#neutral")
VOZ_PIPER_LENGTH_SCALE = float(_env("VOZ_PIPER_LENGTH_SCALE", "0.95"))
# Espanhol: Piper local, voz davefx (sotaque da Espanha), padrão desde 2026-10-17 (submarino-s80): o Edge segue com
# 403 e o espanhol do Kokoro é fraco. Fixa a voz para não gerar amostras a cada vídeo.
VOZ_PIPER_ESPANHOL = _env("VOZ_PIPER_ESPANHOL", "piper:es_ES-davefx-medium")
# Francês: Piper Tom (voz masculina grave), escolhida pelo usuário em 2026-10-17 (sable-marin-chine). A voz Gilles não
# tem o fonema nasal e lê "en/on/Chine" errado; não usar.
VOZ_PIPER_FRANCES = _env("VOZ_PIPER_FRANCES", "piper:fr_FR-tom-medium")
VOZ = _env("VOZ", "pt-BR-AntonioNeural")
# Voz de cada canal no lugar do Clipchamp (escolha do dono em 2026-11-19, depois de comparar com os áudios dos canais):
# Remy Multilingual nos dois, com a velocidade medida nas narrações originais. Comando: rodar voz <canal> <texto.txt>
VOZES_CANAIS = {
    # Escolhida pelo dono em 2026-11-20 (opção 4 da comparação com o áudio original do canal)
    "le-disciple": {"voz": "en-AU-WilliamMultilingualNeural", "velocidade": "+4%", "tom": "-2Hz", "eq": "leve"},
    "imperios": {"voz": "fr-FR-RemyMultilingualNeural", "velocidade": "-9%"},
    # provisória até o dono escolher a voz grave do canal
    "jogos": {"voz": "pt-BR-AntonioNeural", "velocidade": "+0%"},
    # Canal coreano de filosofia (2026-12-10, o dono gostou da ideia de duas vozes): narrador grave e lento +
    # a ouvinte que pergunta ([청취자]) + a voz do filósofo lendo as citações ([철학자]), como os depoimentos do
    # vídeo de referência (teaser T1 x JDG). Marcadores no início do parágrafo; "[쉼 4]" = 4 s só de música.
    "coreano": {"voz": "ko-KR-InJoonNeural", "velocidade": "-8%", "tom": "-2Hz",
                "papeis": {"청취자": {"voz": "ko-KR-SunHiNeural", "velocidade": "+0%", "tom": "+0Hz"},
                           "철학자": {"voz": "ko-KR-HyunsuMultilingualNeural", "velocidade": "+0%", "tom": "+0Hz"}}},
    # Canal novo de psicologia em inglês, 100% motion graphics. Escolhidas pelo dono em 2026-12-22 (amostras M1 e F1 de
    # canal_psicologia/amostras_voz_2/): narrador Brian tranquilo + "[Ava]" no início do parágrafo = a voz feminina
    # suave que faz as perguntas do espectador. Nunca imitar voz de pessoa real (o dono citou Jake Johnson e Liv
    # Tyler só como clima: relaxado/conversado e suave/calmo).
    "psicologia": {"voz": "en-US-BrianMultilingualNeural", "velocidade": "-6%", "tom": "-3Hz",
                   # 2026-12-25: 0,75 -> 0,4 s (a referência tem 17 silêncios >= 0,5 s em 14 min; o nosso tinha 110,
                   # com a imagem parada: era o "ritmo estranho"). A calma vem do texto ficar na tela, não do silêncio.
                   "pausa": 0.4,
                   # 2026-12-23: dono preferiu UMA voz por vídeo (Brian em uns, Ava em outros); o papel [Ava] fica
                   # para um eventual vídeo em dueto
                   "papeis": {"Ava": {"voz": "en-US-AvaMultilingualNeural", "velocidade": "-3%", "tom": "+0Hz",
                                      "eq": "suave", "ganho": -3}}},
    # So Why Do We?, vídeos apresentados pela Ava (voz única, mais suave)
    # 2026-12-29 (dono: "a fala dela meio acelerada"): -3% -> -10% e pausa 0,4 -> 0,55 s
    "psicologia-ava": {"voz": "en-US-AvaMultilingualNeural", "velocidade": "-10%", "tom": "+0Hz", "eq": "suave",
                       "pausa": 0.55},
}
VOZ_VELOCIDADE = _env("VOZ_VELOCIDADE", "+5%")

# Roteiro (padrões do Prompt Mestre; cada um pode ser trocado por opção no comando)
IDIOMA_ROTEIRO = _env("IDIOMA_ROTEIRO", "português")
CAPITULOS = int(_env("CAPITULOS", "4"))
CARACTERES = int(_env("CARACTERES", "11000"))  # ≈ 15 min; 22000 ≈ 30 min (vídeos do canal: 15 ou 30 min)
META_CANAL = _env("META_CANAL")

# Identificação nos pedidos a serviços públicos (Wikimedia, Openverse, Internet Archive). A regra do Wikimedia
# (2026) trata pedido sem contato como "não identificado": 10 por minuto, dividido com todo mundo do mesmo servidor
# (na nuvem dava 429 o tempo todo). Com contato (aqui o link público do repositório, aprovado pelo dono): 200/min.
USER_AGENT = "AutomacaoYoutube/1.1 (https://github.com/AllFreDD19/automacao-youtube) python-requests"

# Vídeo
# Música de fundo baixa (0,10 ≈ -20 dB) e ainda abaixada sob a voz (ducking): só preenche os silêncios.
MUSICA_VOLUME = float(_env("MUSICA_VOLUME", "0.10"))
# Clima da música padrão de cada canal (pasta musicas/<clima>/); o roteiro.json pode trocar com "tom_musica"
MUSICA_CANAIS = {"imperios": "tenso", "le-disciple": "sereno", "coreano": "piano"}
# Mistura música x voz por canal. Padrão: música de fundo baixa (0,10) e abaixada sob a voz (ducking forte).
# Canal coreano (referência do dono, 2026-12-10): música PRESENTE, só ~4-8 dB abaixo da voz, ducking leve, e um
# arco que cresce até a revelação e cai no fim; a voz "respira" junto com ela (parágrafos [쉼 N]).
MISTURA_CANAIS = {"coreano": {"volume": 0.32, "ratio": 2.2, "threshold": 0.05, "release": 1400, "alvo_lufs": -15}}
# Canais com faixas pretas de cinema (2,39:1) e texto no canto (estilo motion design aprovado em 2026-11-20)
CINEMA_CANAIS = set()  # dono, 2026-11-28: tela cheia 16:9 padrão do YouTube, sem faixas pretas
LEGENDAS = _env("LEGENDAS", "sim").lower() in ("sim", "s", "true", "1")
# Desligado por padrão desde 2026-10 (decisão do usuário); o código fica para quem quiser ligar com APRESENTADOR=sim
APRESENTADOR = _env("APRESENTADOR", "nao").lower() in ("sim", "s", "true", "1")
REGIAO = _env("REGIAO", "BR")
IDIOMA = _env("IDIOMA", "pt")


def _achar_binario(nome):
    if NO_WINDOWS:  # o portátil que o instalar.ps1 põe no HD externo tem preferência
        portatil = sorted((RAIZ / "programas" / "ffmpeg").glob(f"*/bin/{nome}.exe"))
        if portatil:
            return str(portatil[-1])
    caminho = shutil.which(nome)
    if caminho:
        return caminho
    padrao = os.path.expandvars(rf"%LOCALAPPDATA%\Microsoft\WinGet\Packages\Gyan.FFmpeg*\*\bin\{nome}.exe")
    achados = glob.glob(padrao)
    if achados:
        return achados[0]
    raise SystemExit(f"{nome} não encontrado. Rode instalar.bat (instala no HD externo)")


def ffmpeg():
    return _env("FFMPEG_PATH") or _achar_binario("ffmpeg")


def ffprobe():
    return _env("FFPROBE_PATH") or _achar_binario("ffprobe")


def opcoes_onnx(ort):
    """Opções do onnxruntime com o limite de núcleos (sem isso ele ocupa todos)."""
    o = ort.SessionOptions()
    o.intra_op_num_threads = NUCLEOS
    o.inter_op_num_threads = 1
    return o
