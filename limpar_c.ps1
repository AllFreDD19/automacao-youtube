# Tira do disco interno (C:) o que é desta ferramenta, DEPOIS que tudo estiver no HD externo (ordem do dono, 2026-12-29).
# Rodar com a ferramenta já instalada no HD: D:\automacao-youtube\limpar_c.bat
# Segurança: compara arquivo por arquivo com o HD; o que faltar ou for diferente é copiado para <ferramenta>\_veio_do_C
# antes de apagar. Mostra a lista e pede confirmação. Não toca em outros arquivos seus nem no aplicativo Claude.
param([string[]]$Pastas, [string]$Destino = $PSScriptRoot, [string]$Interno = $env:SystemDrive)
$ErrorActionPreference = "Stop"

if (-not $Pastas -and (Split-Path -Qualifier $Destino) -eq $Interno) {
    throw "Esta pasta está no disco interno. Rode antes o instalar.bat e depois o limpar_c.bat da pasta que está no HD (D:\automacao-youtube)."
}
$pronta = (Test-Path (Join-Path $Destino ".venv")) -and (Test-Path (Join-Path $Destino "programas"))
if (-not $pronta) { throw "A ferramenta ainda não está instalada em $Destino. Rode o instalar.bat primeiro. Nada foi apagado." }

function Atalho($p) { [bool]((Get-Item -LiteralPath $p -Force).Attributes -band [IO.FileAttributes]::ReparsePoint) }
function Apagar($p) {
    # rd não entra em atalhos de pasta (junções); o Remove-Item do PowerShell 5 pode apagar o que está do outro lado
    cmd /c rd /s /q "$p"
    if (Test-Path -LiteralPath $p) { Write-Host "  não saiu tudo (arquivo aberto?): $p" -ForegroundColor Yellow; return $false }
    return $true
}
function Arquivos($raiz) {
    # sem entrar em atalhos; .venv, temp e __pycache__ são refeitos e não precisam de cópia
    $fila = New-Object Collections.Queue; $fila.Enqueue($raiz)
    while ($fila.Count) {
        foreach ($i in Get-ChildItem -LiteralPath $fila.Dequeue() -Force) {
            if ($i.Attributes -band [IO.FileAttributes]::ReparsePoint) { continue }
            if (-not $i.PSIsContainer) { $i }
            elseif ($i.Name -notin ".venv", ".venv_antigo", "temp", "__pycache__") { $fila.Enqueue($i.FullName) }
        }
    }
}
function Resgatar($raiz) {
    # garante que cada arquivo de $raiz existe no HD, igual; devolve quantos precisou copiar
    $n = 0
    foreach ($a in Arquivos $raiz) {
        $rel = $a.FullName.Substring($raiz.Length).TrimStart("\", "/")
        $la = Join-Path $Destino $rel
        $igual = (Test-Path -LiteralPath $la) -and (Get-Item -LiteralPath $la -Force).Length -eq $a.Length -and
                 (Get-FileHash -LiteralPath $la).Hash -eq (Get-FileHash -LiteralPath $a.FullName).Hash
        if ($igual) { continue }
        $guarda = Join-Path (Join-Path (Join-Path $Destino "_veio_do_C") (Split-Path $raiz -Leaf)) $rel
        New-Item -ItemType Directory -Force (Split-Path $guarda) | Out-Null
        Copy-Item -LiteralPath $a.FullName -Destination $guarda -Force
        if ((Get-FileHash -LiteralPath $guarda).Hash -ne (Get-FileHash -LiteralPath $a.FullName).Hash) { throw "A cópia de $($a.FullName) falhou. Nada desta pasta foi apagado." }
        $n++
    }
    return $n
}

# ---------- o que existe no disco interno ----------
$perfil = $env:USERPROFILE
$mover = @(); $refazer = @()
if (-not $Pastas) {
    $locais = @("$Interno\") + ("Videos", "Documents", "Desktop", "Downloads" | ForEach-Object { Join-Path $perfil $_ }) + @($perfil)
    $Pastas = $locais | Where-Object { Test-Path $_ } | ForEach-Object { Get-ChildItem -LiteralPath $_ -Directory -Force -ErrorAction SilentlyContinue } |
        Where-Object { (Test-Path (Join-Path $_.FullName "automacao\config.py")) -and (Test-Path (Join-Path $_.FullName "rodar.bat")) } |
        ForEach-Object { $_.FullName } | Sort-Object -Unique
    # modelos já baixados: vão para o HD (não precisa baixar de novo)
    $mover = @(@{ De = "$perfil\.cache\huggingface"; Para = "modelos_ia\hf" }, @{ De = "$perfil\.cache\torch"; Para = "modelos_ia\torch" },
               @{ De = "$perfil\.u2net"; Para = "modelos_ia\u2net" }) | Where-Object { (Test-Path $_.De) -and -not (Atalho $_.De) }
    # só caches: o programa que precisar baixa de novo, já no HD
    $refazer = @("$env:LOCALAPPDATA\ms-playwright", "$env:LOCALAPPDATA\pip\Cache", "$Interno\venv_chatterbox") | Where-Object { (Test-Path $_) -and -not (Atalho $_) }
}
$Pastas = @($Pastas | Where-Object { $_ -and (Test-Path -LiteralPath $_) -and -not (Atalho $_) })
if (-not $Pastas -and -not $mover -and -not $refazer) { Write-Host "Nada da ferramenta no disco interno." }
else {
    Write-Host "`nEncontrado no disco interno:"
    $Pastas | ForEach-Object { Write-Host "  [conferir com o HD e apagar] $_" }
    $mover | ForEach-Object { Write-Host "  [mover para o HD]            $($_.De)" }
    $refazer | ForEach-Object { Write-Host "  [apagar, é só cache]         $_" }
    if ((Read-Host "`nContinuar? (s/n)").Trim().ToLower() -ne "s") { Write-Host "Cancelado. Nada foi apagado."; exit 0 }

    foreach ($p in $Pastas) {
        Write-Host "Conferindo $p (pode demorar)..."
        $n = Resgatar $p
        Write-Host "  $n arquivo(s) que não estavam iguais no HD foram guardados em _veio_do_C"
        if (Apagar $p) { Write-Host "  apagada do disco interno" -ForegroundColor Green }
    }
    foreach ($m in $mover) {
        Write-Host "Movendo $($m.De)..."
        robocopy $m.De (Join-Path $Destino $m.Para) /E /XO /XJ /R:1 /W:1 /NFL /NDL /NJH /NJS /NP | Out-Null
        if ($LASTEXITCODE -ge 8) { Write-Host "  a cópia falhou: ficou no C:, nada apagado" -ForegroundColor Yellow; continue }
        [void](Apagar $m.De)
    }
    foreach ($r in $refazer) { Write-Host "Apagando $r..."; [void](Apagar $r) }
}

# ---------- programas antigos: outros programas seus podem usar, por isso pergunta um a um ----------
if ($Interno -eq $env:SystemDrive -and (Get-Command winget -ErrorAction SilentlyContinue)) {
    foreach ($prog in @{ Id = "Gyan.FFmpeg"; Nome = "FFmpeg"; Em = "$env:LOCALAPPDATA\Microsoft\WinGet\Packages\Gyan.FFmpeg*" },
                      @{ Id = "Python.Python.3.12"; Nome = "Python 3.12"; Em = "$env:LOCALAPPDATA\Programs\Python\Python312" }) {
        if (-not (Test-Path $prog.Em)) { continue }
        Write-Host "`n$($prog.Nome) ainda está no disco interno. A ferramenta já usa o do HD."
        if ((Read-Host "Desinstalar? Responda n se você usa em outra coisa (s/n)").Trim().ToLower() -eq "s") { winget uninstall -e --id $prog.Id }
    }
}
Write-Host "`nPronto."
