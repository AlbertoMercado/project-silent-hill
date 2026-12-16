#!/usr/bin/env bash
# Imprime los capítulos cuyo test hay que ejecutar, uno por línea.
# Uso: tools/capitulos_afectados.sh [commit_base]      (por defecto: origin/master)
# Un capítulo se prueba si cambió su 'fuente/', sus dorados/semillas, o algo compartido
# (shared/, tools/, workflows, docs no cuentan). Si no se puede comparar, se prueban todos.
set -uo pipefail
cd "$(dirname "$0")/.."
base="${1:-origin/master}"
todos=$(ls -d Capitulo\ */ 2>/dev/null | sed 's/[^0-9]//g' | sort -n)
# solo capítulos migrados (con fuente/_historia.twee) tienen test; uno a medio migrar (aún con deployment/, T-005), no
todos=$(for n in $todos; do [ -f "Capitulo $n/fuente/_historia.twee" ] && [ ! -d "Capitulo $n/deployment" ] && echo "$n"; done)
if [ -z "$base" ] || [[ "$base" =~ ^0+$ ]] || ! git cat-file -e "$base^{commit}" 2>/dev/null; then
  echo "$todos"; exit 0
fi
# core.quotepath=off: sin él, una ruta con tildes llega entre comillas y no casa con los patrones (T-150)
cambios=$(git -c core.quotepath=off diff --name-only "$base"...HEAD 2>/dev/null || git -c core.quotepath=off diff --name-only "$base" HEAD)
if echo "$cambios" | grep -qE '^(shared/|tools/(build\.sh|test_recorridos\.py|storyformats/)|\.github/workflows/build\.yml)'; then
  echo "$todos"; exit 0
fi
for n in $todos; do
  if echo "$cambios" | grep -qE "^(Capitulo $n/fuente/|tests/(dorado|semillas)/capitulo-$n\.json)"; then echo "$n"; fi
done
