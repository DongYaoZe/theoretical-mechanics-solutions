$ErrorActionPreference = 'Stop'
$repoRoot = Split-Path -Parent $PSScriptRoot

git -C $repoRoot status --short
git -C $repoRoot diff --check
git -C $repoRoot diff --cached --check

$largeFiles = Get-ChildItem -LiteralPath $repoRoot -Recurse -File -Force |
    Where-Object { $_.FullName -notmatch '[\\/]\.git[\\/]' -and $_.Length -gt 10MB }
if ($largeFiles) {
    $largeFiles | Select-Object FullName, Length | Format-Table -AutoSize
    throw 'A file larger than 10 MiB was found.'
}

$tracked = git -c core.quotepath=false -C $repoRoot ls-files
$secretPattern = '(?i)(api[_-]?key|client[_-]?secret|access[_-]?token|private[_-]?key)\s*[:=]\s*[^\s]+'
$hits = foreach ($file in $tracked) {
    $path = Join-Path $repoRoot $file
    if (Test-Path -LiteralPath $path -PathType Leaf) {
        Select-String -LiteralPath $path -Pattern $secretPattern -Encoding UTF8 -ErrorAction SilentlyContinue
    }
}
if ($hits) {
    $hits | Format-Table Path, LineNumber, Line -AutoSize
    throw 'A possible secret or token was found.'
}

Write-Host 'Preflight checks passed.'
