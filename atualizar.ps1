# Atualiza a ferramenta com a versão do GitHub, sem precisar do Git (2026-12-26).
# Baixa o .zip do repositório público e copia por cima. O .zip só tem o código: .env, client_secret*.json,
# projetos, músicas, modelos, .venv e entregas NUNCA vêm nele, então ficam como estão.
param([string]$Ramo = "claude/cool-ritchie-vmtvgh")
$ErrorActionPreference = "Stop"
$aqui = Split-Path -Parent $MyInvocation.MyCommand.Path
if ((Split-Path -Qualifier $aqui) -eq $env:SystemDrive) {
    Write-Host "Esta pasta esta no disco interno. Depois de atualizar, rode instalar.bat: ele passa tudo para o HD externo (D:)." -ForegroundColor Yellow
}
# temporário dentro da pasta da ferramenta (HD externo), não no TEMP do disco C:
$tmp = Join-Path (Join-Path $aqui "temp") ("automacao-atualizar-" + [guid]::NewGuid().ToString("N"))
New-Item -ItemType Directory -Path $tmp | Out-Null
$zip = Join-Path $tmp "codigo.zip"
$url = "https://codeload.github.com/AllFreDD19/automacao-youtube/zip/refs/heads/$Ramo"
Write-Host "Baixando $url ..."
[Net.ServicePointManager]::SecurityProtocol = [Net.SecurityProtocolType]::Tls12
Invoke-WebRequest -Uri $url -OutFile $zip -UseBasicParsing
Expand-Archive -Path $zip -DestinationPath $tmp -Force
$origem = Get-ChildItem -Path $tmp -Directory | Select-Object -First 1
Write-Host "Copiando os arquivos novos para $aqui ..."
robocopy $origem.FullName $aqui /E /NFL /NDL /NJH /NJS /NP /XF .env client_secrets.json token.json | Out-Null
if ($LASTEXITCODE -ge 8) { throw "robocopy falhou (codigo $LASTEXITCODE)" }
Remove-Item -Recurse -Force $tmp
# pacotes novos que a versão nova possa pedir (rápido se já estiverem instalados)
$env:TEMP = Join-Path $aqui "temp"; $env:TMP = $env:TEMP; $env:PIP_CACHE_DIR = Join-Path $aqui "temp\pip"
$py = Join-Path $aqui ".venv\Scripts\python.exe"
if ((Test-Path $py) -and (Test-Path (Join-Path $aqui "requirements.txt"))) {
    & $py -m pip install -q -r (Join-Path $aqui "requirements.txt")
}
Write-Host "Pronto: ferramenta atualizada." -ForegroundColor Green
