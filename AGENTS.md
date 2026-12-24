# Project Silent Hill — Reglas para cualquier IA (y para humanos)

Novela interactiva en **Twee3 + Harlowe 3.3.9**, compilada con **Tweego**. Idioma de la obra: español.

## Estructura
- `shared/style/` CSS común · `shared/logic/` macros, HUD y estado comunes (pasajes `.twee`) · `shared/juego/` HUD, cordura y Game Over desde el cap. 3 (ver `docs/JUEGO.md`) · `shared/comun/` texto común a varios capítulos (Game Over) · `shared/aviso/` aviso de contenido, en todos los capítulos · `shared/verdad/` texto de los fragmentos de la Verdad, comunes a todos los capítulos desde el 3 (ver `docs/VERDAD.md`)
- `Capitulo N/fuente/` pasajes del capítulo, **un fichero por localización o escena** (fuente de verdad) · `Capitulo N/build/` HTML publicados
- `bible/` fuente de verdad narrativa (canon, personajes, lugares, estilo)
- `diseno/` producción: `capN/diseno.md` y `capN/fichas/` (una ficha por pasaje); `arte/` guía de arte para generar imágenes (estilo, fichas visuales, registro); `verdad/` fichas de los fragmentos de la Verdad; `comun/` fichas del texto común; `_borrador-*.md` brainstorming con el autor (no es canon); `_plantilla.md` y un ejemplo
- `tools/` build, lint, generador de contexto (índice en `tools/README.md`) · `.claude/skills/` skills de Claude Code (`cierre-sesion`, `arte`) · `Concept Art/` imágenes aprobadas (solo el rol `arte`, sin sobrescribir ni borrar) · `web/` no se toca

## Reglas de narrativa (ver `bible/estilo.md`)
1. El canon manda: `bible/` > memoria de la IA. Si algo no está en el canon ni en la ficha, **no se inventa**; se marca como DUDA.
2. Al enriquecer un texto: no cambiar hechos, orden de eventos, descripciones de personajes ni el estado que lee/escribe la ficha.
3. Toda adición sensorial nueva se declara en una lista "AÑADIDOS" para poder revisarla.

## Reglas de Harlowe (obligatorias)
1. Versión exacta: **Harlowe 3.3.9**. Si no estás seguro de que un macro existe en esa versión, dilo en lugar de inventarlo.
2. Un pasaje = una responsabilidad. Escenas navegables, fragmentos (`(display:)`, prefijo `_frag/`) y datos van separados.
3. Cada `(set:)`, `(if:)` y `(else:)` en su propia línea. Máximo 2 niveles de anidación; si hace falta más, se divide en pasajes.
4. Los cambios de estado solo dentro de `(link:)` o con una guarda de "primera vez". Nunca incondicionales en pasajes revisitables.
5. Estado agrupado: enums y datamaps (`$estado`), no booleanos sueltos. Valores acotados con `(min:)`/`(max:)`.
6. Nada de arrays de strings con enlaces: los menús se pintan con un bucle sobre una tabla.
7. Nunca copiar un pasaje: variantes con `(if:)` o fragmentos.
8. Nombres de pasaje sin comillas ni símbolos raros. Variables en `snake_case` español, sin typos.
9. Cada pasaje de escena lleva al inicio un comentario `<!-- lee: ... | escribe: ... -->`.

Antes de implementar, lee `docs/HARLOWE-TRAMPAS.md`: lo que falla en Harlowe 3.3.9 y cómo se escribe. Si descubres una trampa nueva, añádela allí.

## Roles de trabajo
Contratos completos en `docs/ROLES.md`; plan de implantación en `docs/PLAN-ROLES.md`.
- Si el primer mensaje de la sesión es `Rol: X. Tarea: Y`, lee `docs/ROLES.md` y `prompts/roles/X.md` y actúa **solo dentro de ese rol** (`arquitectura`, `diseno-narrativo`, `diseno-capitulos`, `preparacion-pasaje`, `generacion-pasaje`, `implementacion`, `arte`; este último sigue la skill `.claude/skills/arte/`). Si dice `Triaje`, ejecuta `python3 tools/pendientes.py` y recomienda la primera tarea. Si no hay rol, pregunta cuál toca antes de modificar nada.
- Solo `diseno-narrativo` escribe en `bible/`. Un rol no toca las carpetas de otro.
- Lo que detectes fuera de tu rol se añade a `pendientes.md` (qué y qué rol lo hace); no se arregla.
- **Subidas a git (T-132):** en la rama de trabajo de la sesión (la del capítulo o la tarea, p. ej. `capitulo-4`, `retrospectiva`) se sube sin preguntar cuando pasan las comprobaciones de «Antes de dar nada por terminado»; a `integration` y a `master` (merge o push), solo con aprobación explícita del autor. Nunca se fuerza un push ni se borra una rama sin que lo pida el autor. Sin instrucción del autor, el trabajo es de análisis y propuesta: no se modifica el repo.

## Flujo con la IA
Ver `docs/FLUJO-DE-TRABAJO.md` y `prompts/`. La IA propone y revisa; el autor decide. Cada sesión se cierra con `/cierre-sesion`: documentación al día, scripts útiles en `tools/`, «Siguiente sesión» en `pendientes.md`, commit local y `/clear`. Nunca edites `bible/` sin una propuesta aceptada; quien revisa no es quien creó.

## Antes de dar nada por terminado
- `python3 tools/lint_twee.py "Capitulo N/fuente" shared/logic` sin enlaces rotos ni pasajes vacíos nuevos.
- `tools/build.sh N` compila y `python3 tools/test_recorridos.py N` pasa (ver `docs/TESTS.md`; si el cambio de texto es intencionado, regrabar con `--actualizar` en el mismo commit).
- `tools/comprobar_flujo.sh` sin fallos (es lo que ejecuta la CI en el trabajo `basico`).
- Si tocaste el código entre capítulos (`shared/logic/codigo*.twee`): `python3 tools/test_codigo.py`.
- Si tocaste el lector de la Verdad (`shared/logic/verdad.twee`) o un fragmento (`shared/verdad/`): `python3 tools/test_verdad.py`.
- Si tocaste `shared/juego/` (HUD, cordura, Game Over, reacciones al código): `python3 tools/test_juego.py` y `python3 tools/test_codigo_reaccion.py`.
- Si tocaste el aviso de contenido (`shared/logic/aviso.twee`, `shared/aviso/`): `python3 tools/test_aviso.py`.
- Con rol asignado: `python3 tools/comprobar_rol.py <rol> --contra <rama base>` sin rutas ajenas.
- Si tocaste el diseño o los enlaces de un capítulo: `python3 tools/comprobar_grafo.py N` sin diferencias.
- Si tocaste texto de pasajes o fichas: `python3 tools/maquetar_texto.py <carpetas o ficheros>` sin líneas fuera de la maquetación (`bible/estilo.md`; `--aplicar` las arregla).
- Antes de proponer una narración enriquecida al autor: `python3 tools/revisar_texto.py <ficha>` sin BLOQUEA (con `--ortografia --tiempo-verbal` si están instalados Hunspell es_ES y spaCy; ver su docstring).
- Si tocaste fichas: `python3 tools/comprobar_ficha.py diseno` sin errores; si una ficha está implementada, `python3 tools/comprobar_pasaje.py diseno`.
- Cambios de canon → actualizar `bible/` en el mismo commit.
