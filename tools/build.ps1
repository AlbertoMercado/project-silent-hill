# Uso (PowerShell): .\tools\build.ps1 2
param([Parameter(Mandatory=$true)][string]$N)
$root = Split-Path -Parent $PSScriptRoot
Set-Location $root
if (-not $env:TWEEGO_PATH) { $env:TWEEGO_PATH = Join-Path $root "tools/storyformats" }
$dir = "Capitulo $N"
New-Item -ItemType Directory -Force -Path "$dir/build" | Out-Null
python tools/lint_twee.py "$dir/src" shared/logic | Out-File "$dir/build/lint.txt" -Encoding utf8
$inc = @()
if (Test-Path "$dir/src/_historia.twee") { $inc = @("shared/style","shared/logic") }
tweego -o "$dir/build/index.html" @inc "$dir/src"
Write-Host "OK -> $dir/build/index.html"
