$ErrorActionPreference = 'Stop'
$repoRoot = Split-Path -Parent $PSScriptRoot
$buildDir = Join-Path $repoRoot 'build'
$mainFile = Join-Path $repoRoot '理论力学习题解答.tex'

New-Item -ItemType Directory -Path $buildDir -Force | Out-Null

if (Get-Command latexmk -ErrorAction SilentlyContinue) {
    & latexmk -xelatex -interaction=nonstopmode -halt-on-error -file-line-error -outdir=$buildDir $mainFile
} elseif (Get-Command xelatex -ErrorAction SilentlyContinue) {
    & xelatex -interaction=nonstopmode -halt-on-error -file-line-error -output-directory=$buildDir $mainFile
    & xelatex -interaction=nonstopmode -halt-on-error -file-line-error -output-directory=$buildDir $mainFile
} else {
    throw 'latexmk or xelatex was not found. Install TeX Live or compile with XeLaTeX on TeXPage.'
}

if ($LASTEXITCODE -ne 0) { throw "LaTeX build failed with exit code $LASTEXITCODE." }
