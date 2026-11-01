#!/usr/bin/env bash
# Uso: tools/build.sh 2            -> compila "Capitulo 2/src" a "Capitulo 2/build/index.html"
#      tools/build.sh 2 --watch    -> recompila al guardar
set -euo pipefail
cd "$(dirname "$0")/.."
n="${1:?Uso: tools/build.sh N [--watch]}"; shift || true
dir="Capitulo $n"
export TWEEGO_PATH="${TWEEGO_PATH:-$PWD/tools/storyformats}"   # carpeta que contiene harlowe-3.3.9/
mkdir -p "$dir/build"
python3 tools/lint_twee.py "$dir/src" shared/logic > "$dir/build/lint.txt" || true
# Capítulos ya migrados (llevan _historia.twee) usan el CSS común; los demás conservan el suyo
if [ -f "$dir/src/_historia.twee" ]; then inc=(shared/style shared/logic); else inc=(); fi
tweego "$@" -o "$dir/build/index.html" "${inc[@]}" "$dir/src"
echo "OK -> $dir/build/index.html   (lint: $dir/build/lint.txt)"
