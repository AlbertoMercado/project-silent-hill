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
# Desde el cap. 3 entran además (si existen) el HUD, la cordura y el Game Over (shared/juego/, docs/JUEGO.md),
# el texto común (shared/comun/) y los fragmentos de la Verdad (shared/verdad/, docs/VERDAD.md); así nada de eso
# aparece en el HTML de los capítulos anteriores. Misma lista en tools/contar_combinaciones.py.
# El aviso de contenido (shared/aviso/, T-039) entra en todos los capítulos migrados.
if [ -f "$dir/fuente/_historia.twee" ]; then inc=(shared/style shared/logic); else inc=(); fi
lint_inc=(shared/logic)
if [ "${#inc[@]}" -gt 0 ] && [ -d shared/aviso ]; then inc+=(shared/aviso); lint_inc+=(shared/aviso); fi
if [ "${#inc[@]}" -gt 0 ] && [ "$n" -ge 3 ]; then
  for d in shared/juego shared/comun shared/verdad; do
    [ -d "$d" ] && inc+=("$d") && lint_inc+=("$d")
  done
fi
python3 tools/lint_twee.py "$dir/fuente" "${lint_inc[@]}" > "$dir/build/lint.txt" || true
tweego "$@" -o "$dir/build/index.html" "${inc[@]}" "$dir/fuente"
echo "OK -> $dir/build/index.html   (lint: $dir/build/lint.txt)"
