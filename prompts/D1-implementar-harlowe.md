---
tarea: D1
nombre: Implementar el pasaje en Harlowe 3.3.9
contexto: harlowe
entrada: ficha del pasaje y --texto con el texto final aprobado
sesion: Claude Code (o IA con acceso al repo, para poder ejecutar lint y build)
---
{{CONTEXTO}}

# FICHA DEL PASAJE (contrato: no se puede cambiar ni ampliar)
{{ENTRADA}}

# TAREA
Escribe el pasaje en Twee3 para Harlowe 3.3.9 a partir de la ficha y del texto final. Respeta las **Reglas de Harlowe** del contexto.

TEXTO FINAL:
{{TEXTO}}

# REGLAS
- Si no estás seguro de que un macro exista en Harlowe 3.3.9, dilo en lugar de inventarlo.
- Un pasaje, una responsabilidad; no copies otros pasajes. Incluye al principio `<!-- lee: ... | escribe: ... -->`.
- Cambios de estado solo en `(link:)` o con guarda de primera vez. Valores acotados.
- Guárdalo en `Capitulo N/fuente/<localización>.twee` con el nombre de pasaje de la ficha.
# SALIDA
1) El pasaje (y fragmentos) en bloque Twee. 2) Variables nuevas a declarar en `estado.twee`. 3) Ejecuta `python3 tools/lint_twee.py "Capitulo N/fuente" shared/logic` y `tools/build.sh N` e informa del resultado. 4) 3-5 casos a probar jugando (con el estado previo de cada uno).
