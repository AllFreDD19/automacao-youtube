# Instalação completa da ferramenta no HD EXTERNO (D:). Windows 10/11.
# ORDEM DO DONO (2026-12-29): nada é gravado no disco interno (C:). Python, FFmpeg, navegador do motor gráfico, pacotes,
# modelos de IA, caches e temporários ficam todos dentro da pasta da ferramenta, no D:.
# Se a pasta estiver em outro disco, o instalador copia tudo para D:\automacao-youtube e continua de lá (não apaga a antiga).
# Python e FFmpeg são versões portáteis (só descompactar): não usam o instalador do Windows nem o winget.
param([string]$Disco = "D:")
$ErrorActionPreference = "Stop"
$ProgressPreference = "SilentlyContinue"  # sem a barra o download fica muito mais rápido
[Net.ServicePointManager]::SecurityProtocol = [Net.SecurityProtocolType]::Tls12
if (-not (Test-Path "$Disco\")) { throw "O HD externo ($Disco) não está conectado. Ligue o HD e rode de novo: nada é instalado no disco interno." }

if ((Split-Path -Qualifier $PSScriptRoot) -ne $Disco) {
    $novo = "$Disco\automacao-youtube"
    "== A pasta está em $PSScriptRoot. Copiando para $novo (pode demorar se houver muitos vídeos)"
    # /XO: não troca arquivo mais novo que já esteja no HD; o .venv não pode ser copiado (é refeito lá)
    robocopy $PSScriptRoot $novo /E /XO /XJ /XD .venv temp __pycache__ /R:1 /W:1 /NFL /NDL /NJH /NP
    if ($LASTEXITCODE -ge 8) { throw "A cópia para o HD falhou (código $LASTEXITCODE)." }
    & powershell -NoProfile -ExecutionPolicy Bypass -File "$novo\instalar.ps1" -Disco $Disco
    if ($LASTEXITCODE) { throw "A instalação no HD não terminou. A pasta antiga continua intacta." }
    ""
    "A partir de agora use SÓ a pasta $novo."
    "A pasta antiga ($PSScriptRoot) não foi apagada: confira a nova e apague a antiga você mesmo para liberar espaço."
    exit 0
}
Set-Location $PSScriptRoot

"== Caches e temporários no HD"
foreach ($pasta in "temp", "temp\pip", "programas", "programas\navegadores", "modelos_ia\hf", "modelos_ia\torch", "modelos_ia\u2net") {
    New-Item -ItemType Directory -Force $pasta | Out-Null
}
$env:TEMP = "$PSScriptRoot\temp"; $env:TMP = $env:TEMP
$caches = @{ PIP_CACHE_DIR = "temp\pip"; HF_HOME = "modelos_ia\hf"; TORCH_HOME = "modelos_ia\torch"
             U2NET_HOME = "modelos_ia\u2net"; PLAYWRIGHT_BROWSERS_PATH = "programas\navegadores"; npm_config_cache = "temp\npm" }
foreach ($c in $caches.GetEnumerator()) {
    $valor = Join-Path $PSScriptRoot $c.Value
    Set-Item "env:$($c.Key)" $valor
    # vale também para outras sessões e programas deste usuário (Claude, Python, npm)
    [Environment]::SetEnvironmentVariable($c.Key, $valor, "User")
}

"== Regra do HD externo para todas as sessões do Claude neste PC"
$regra = Join-Path $env:USERPROFILE ".claude\CLAUDE.md"
$marca = "<!-- hd-externo -->"
New-Item -ItemType Directory -Force (Split-Path $regra) | Out-Null
if (-not (Test-Path $regra) -or -not (Select-String -Path $regra -SimpleMatch $marca -Quiet)) {
    $texto = "`r`n$marca`r`n- ORDEM DO DONO: tudo que for criado, baixado ou instalado neste computador vai para o HD externo ($Disco), nunca para o disco interno (C:). Se o HD não estiver conectado, parar e avisar.`r`n"
    [IO.File]::AppendAllText($regra, $texto, (New-Object Text.UTF8Encoding $false))
}

"== Python 3.12 (portátil, em programas\python)"
$py = "$PSScriptRoot\programas\python\tools\python.exe"
if (-not (Test-Path $py)) {
    Invoke-WebRequest "https://www.nuget.org/api/v2/package/python/3.12.10" -OutFile "temp\python.zip" -UseBasicParsing
    Expand-Archive "temp\python.zip" "programas\python" -Force
    Remove-Item "temp\python.zip"
}

"== Ambiente da ferramenta (.venv)"
# ambiente antigo que ainda usa o Python do C:, ou copiado de outra pasta: refaz com o Python do HD
$cfg = ".venv\pyvenv.cfg"
if ((Test-Path .venv) -and -not ((Test-Path $cfg) -and (Select-String -Path $cfg -SimpleMatch "$PSScriptRoot\programas\python" -Quiet))) {
    "  o .venv atual usa o Python de outro lugar: refazendo no HD"
    if (Test-Path .venv_antigo) { Remove-Item -Recurse -Force .venv_antigo }
    Rename-Item .venv .venv_antigo
}
if (-not (Test-Path .venv)) { & $py -m venv .venv }
$vpy = ".\.venv\Scripts\python.exe"
& $vpy -m pip install -q --upgrade pip
if ($LASTEXITCODE) { throw "O pip falhou: confira a internet e rode de novo." }
& $vpy -m pip install -q torch torchvision --index-url https://download.pytorch.org/whl/cpu
if ($LASTEXITCODE) { throw "A instalação do PyTorch falhou: rode de novo." }
& $vpy -m pip install -q -r requirements.txt
if ($LASTEXITCODE) { throw "A instalação dos pacotes falhou: rode de novo." }
if (Test-Path .venv_antigo) { Remove-Item -Recurse -Force .venv_antigo }

"== Navegador do motor gráfico (em programas\navegadores)"
& $vpy -m pip install -q playwright
& $vpy -m playwright install chromium

"== FFmpeg (portátil, em programas\ffmpeg)"
if (-not (Get-ChildItem "programas\ffmpeg\*\bin\ffmpeg.exe" -ErrorAction SilentlyContinue)) {
    Invoke-WebRequest "https://www.gyan.dev/ffmpeg/builds/ffmpeg-release-essentials.zip" -OutFile "temp\ffmpeg.zip" -UseBasicParsing
    Expand-Archive "temp\ffmpeg.zip" "programas\ffmpeg" -Force
    Remove-Item "temp\ffmpeg.zip"
}

"== Vozes Piper (espanhol, alemão, francês)"
New-Item -ItemType Directory -Force vozes_piper | Out-Null
foreach ($m in "es/es_ES/davefx/medium/es_ES-davefx-medium", "de/de_DE/thorsten_emotional/medium/de_DE-thorsten_emotional-medium",
               "fr/fr_FR/tom/medium/fr_FR-tom-medium") {
    $nome = Split-Path $m -Leaf
    foreach ($ext in ".onnx", ".onnx.json") {
        if (-not (Test-Path "vozes_piper\$nome$ext")) {
            Invoke-WebRequest "https://huggingface.co/rhasspy/piper-voices/resolve/main/$m$ext" -OutFile "vozes_piper\$nome$ext"
        }
    }
}

"== Pastas e arquivo de chaves"
foreach ($pasta in "projetos", "musicas", "biblioteca\paisagens") { New-Item -ItemType Directory -Force $pasta | Out-Null }
if (-not (Test-Path .env)) {
    Copy-Item .env.example .env
    "  .env criado: abra no Bloco de Notas e cole as SUAS chaves (veja o LEIA-ME.md)"
}

"== Teste rápido"
& $vpy -c "import main; from automacao import config; print('ferramenta OK em', config.RAIZ); print('FFmpeg:', config.ffmpeg())"
if ($LASTEXITCODE) { throw "O teste da ferramenta falhou (veja a mensagem acima)." }
""
"Pronto! Próximos passos:"
"  1. Preencha o .env com as suas chaves (LEIA-ME.md, seção 1)"
"  2. Teste as chaves:  .venv\Scripts\python.exe testar_chaves.py"
"  3. (Só para vídeos de história com fundo de paisagens) baixe os clipes:"
"     .venv\Scripts\python.exe -m automacao.paisagens restaurar"
