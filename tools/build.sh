#!/usr/bin/env bash
# Uso: tools/build.sh 2            -> compila "Capitulo 2/fuente" a "Capitulo 2/build/index.html"
#      tools/build.sh 2 --watch    -> recompila al guardar
set -euo pipefail
cd "$(dirname "$0")/.."
n="${1:?Uso: tools/build.sh N [--watch]}"; shift || true
dir="Capitulo $n"
export TWEEGO_PATH="${TWEEGO_PATH:-$PWD/tools/storyformats}"   # carpeta que contiene harlowe-3.3.9/
mkdir -p "$dir/build"
python3 tools/lint_twee.py "$dir/fuente" shared/logic > "$dir/build/lint.txt" || true
# Capítulos ya migrados (llevan _historia.twee) usan el CSS común; los demás conservan el suyo
if [ -f "$dir/fuente/_historia.twee" ]; then inc=(shared/style shared/logic); else inc=(); fi
tweego "$@" -o "$dir/build/index.html" "${inc[@]}" "$dir/fuente"
# Copia de compatibilidad para el lector web (lee un único .twee por capítulo en src/)
case "$n" in
  1) compat="$dir/src/Capitulo 1 - El Despertar.twee";;
  2) compat="$dir/src/Capitulo 2 - _Qu_ es este lugar_.twee";;
  *) compat="";;
esac
if [ -n "$compat" ] && [ -f "$dir/fuente/_historia.twee" ]; then
  mkdir -p "$dir/src"; tweego -d "$dir/build/index.html" -o "$compat"
fi
echo "OK -> $dir/build/index.html   (lint: $dir/build/lint.txt)"
