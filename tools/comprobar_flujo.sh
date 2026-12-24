#!/usr/bin/env bash
# Ejecuta todas las comprobaciones del flujo de trabajo por roles (docs/ROLES.md). Lo usa la CI y se puede usar en local.
# Uso: tools/comprobar_flujo.sh                 (todo, sin comparar contra git)
#      BASE=origin/<rama de trabajo> tools/comprobar_flujo.sh   (además: ninguna ficha avanza más de un paso respecto a BASE.
#      La CI lo hace en cada subida a una rama de trabajo, no en master, integration ni las PR: T-215)
# No incluye el test de recorridos (tools/test_recorridos.py), que tiene su propio trabajo en la CI.
set -uo pipefail
cd "$(dirname "$0")/.."
fallos=0
ejecutar() {
  echo "== $*"
  "$@" || { echo "!! FALLÓ: $*"; fallos=$((fallos + 1)); }
}

# 1. Pruebas de las propias herramientas
for t in comprobar_ficha comprobar_rol comprobar_grafo comprobar_pasaje pendientes revisar_texto rellenar_ficha preparar_implementacion prompt_arte etiquetar_dialogos maquetar_texto comparar_dorado pruebas_ci; do
  ejecutar python3 "tools/test_$t.py"
done

# 2. Datos del repositorio
ejecutar python3 tools/test_codigo.py --estatico   # tablas del código encadenado (la prueba con navegador es el trabajo «codigo» de la CI)
ejecutar python3 tools/pendientes.py --comprobar
ejecutar python3 tools/comprobar_ficha.py diseno
if [ -n "${BASE:-}" ] && ! [[ "$BASE" =~ ^0+$ ]] && git cat-file -e "$BASE^{commit}" 2>/dev/null; then
  ejecutar python3 tools/comprobar_ficha.py diseno --contra-git "$BASE"
fi
ejecutar python3 tools/comprobar_pasaje.py diseno

# 3. Diseño de cada capítulo frente a su código (un diseño sin código todavía es normal: se salta)
for d in diseno/cap*/diseno.md; do
  [ -e "$d" ] || continue
  n=$(echo "$d" | sed -E 's#diseno/cap([0-9]+)/.*#\1#')
  if [ -d "Capitulo $n/fuente" ] && [ -d "Capitulo $n/deployment" ]; then
    # A medio migrar (T-005): mientras quede el deployment, solo se compara lo que ya está en fuente/.
    ejecutar python3 tools/comprobar_grafo.py "$n" --parcial
  elif [ -d "Capitulo $n/fuente" ]; then
    ejecutar python3 tools/comprobar_grafo.py "$n"
  else
    echo "== (se salta $d: Capitulo $n aún no tiene fuente/)"
  fi
done

# 4. Texto de los capítulos: solo falla si hay BLOQUEA (markup roto); los avisos se muestran.
#    Ortografía y tiempo verbal (T-056) solo si están instalados Hunspell es_ES/spylls y spaCy; si no, se omiten con aviso.
for f in Capitulo\ */fuente; do
  [ -d "$f" ] && ejecutar python3 tools/revisar_texto.py "$f" --solo-resumen --ortografia --tiempo-verbal
done

echo
if [ "$fallos" -gt 0 ]; then echo "Comprobaciones del flujo: $fallos fallo(s)."; exit 1; fi
echo "Comprobaciones del flujo: todo correcto."
