#!/usr/bin/env bash
# Uso: tools/build.sh 2            -> compila "Capitulo 2/fuente" a "Capitulo 2/build/index.html"
#      tools/build.sh 2 --watch    -> recompila al guardar
set -euo pipefail
cd "$(dirname "$0")/.."
n="${1:?Uso: tools/build.sh N [--watch]}"; shift || true
dir="Capitulo $n"
export TWEEGO_PATH="${TWEEGO_PATH:-$PWD/tools/storyformats}"   # carpeta que contiene harlowe-3.3.9/
mkdir -p "$dir/build"
# Capítulos ya migrados (llevan _historia.twee) usan el CSS común; los demás conservan el suyo.
# Los fragmentos de la Verdad (shared/verdad/, docs/VERDAD.md) solo entran desde el cap. 3: así su texto
# no aparece en el HTML de los capítulos anteriores.
if [ -f "$dir/fuente/_historia.twee" ]; then inc=(shared/style shared/logic); else inc=(); fi
if [ "${#inc[@]}" -gt 0 ] && [ "$n" -ge 3 ] && [ -d shared/verdad ]; then inc+=(shared/verdad); fi
lint_inc=(shared/logic); [[ " ${inc[*]} " == *" shared/verdad "* ]] && lint_inc+=(shared/verdad)
python3 tools/lint_twee.py "$dir/fuente" "${lint_inc[@]}" > "$dir/build/lint.txt" || true
tweego "$@" -o "$dir/build/index.html" "${inc[@]}" "$dir/fuente"
echo "OK -> $dir/build/index.html   (lint: $dir/build/lint.txt)"
