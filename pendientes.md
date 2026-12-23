# Pendientes entre roles

Tareas que pasan de un rol a otro. Reglas en `docs/ROLES.md`. Las dudas de canon (P-xx) viven en `bible/pendientes.md`.

Estados: `abierta` · `en curso` · `bloqueada` · `hecha`. Quien detecta algo fuera de su rol **lo añade aquí**; cada rol solo cierra las suyas. Cada tarea en una o dos frases; el detalle, en el diseño, la ficha o `docs/informes/`. Las tareas hechas están en `pendientes-archivo.md` (`python3 tools/pendientes.py --archivar` al cerrar la sesión).

## Siguiente sesión

_Actualizado: 2026-12-22, al cerrar la sesión de T-199 (el llavero, `diseno-narrativo`) y T-200 a T-203 (herramientas, `arquitectura`)._

**Abre con:** el autor termina de jugar el cap. 4 y lo da por bueno (DUDA-10 ya está resuelta: D4-36, con el alcance no hay pullita); con eso, `Rol: implementacion. Tarea: T-190` pasa las 46 fichas a `verificada`.

**Qué es:** el cap. 4 está implementado y con sus imágenes; solo falta que el autor lo dé por bueno.

**Proceso:**
1. Leer `docs/ROLES.md`, `prompts/roles/implementacion.md` y la ficha de lo que haya que cambiar.
2. Aplicar lo que el autor pida al jugarlo, siempre desde su ficha, y pasar las fichas a `verificada` (un paso de ficha por subida).
3. `tools/build.sh 4`, `test_recorridos.py 4`, `comprobar_pasaje.py diseno` y `comprobar_flujo.sh`. El test de recorridos del cap. 4 pasa de 9 minutos con los 2 procesos de serie: lanzarlo en segundo plano con `--procesos 4`.

**Dónde se quedó:**
- **Arte del cap. 4:** póster (sin título, «El exterior» y el avance «Coming Soon»), `Campo abierto`, `La sombra` y el dibujo de Justin v2.0, aprobados y en `diseno/arte/registro.md`. Idea sin empezar: el lago con el reflejo (`_frag/cap4/lago/reflejo`).
- **Cap. 4:** implementado, las 46 fichas en `implementada`; falta que el autor termine de jugarlo (T-190). D4-11 cambiada (T-206): el dibujo de la valla solo sale tras ver a Cheshire buscando en el campo. DUDA-10 resuelta: cuando Cheshire alcanza a Samantha no hay pullita ni su −5 (D4-36); D4-35 y D4-37 a D4-39, como estaban.
- **Otras abiertas:** T-204 (la torre de la mansión, cap. 5), T-038 (reparto de la Verdad en los caps. 5-7).
- **Ramas:** se trabaja directamente en `integration`, con aprobación del autor en cada subida; `master` = `integration` de antes del 2026-12-18. Casi todas las ramas fusionadas ya no están en GitHub; de las nuestras queda `capitulo4-arte` (fusionada), que se borra a mano si el autor quiere. Las `web-…` son de Jorge. Vista previa de `integration` en Netlify del 2026-12-21, anterior a D4-36: https://6b2983b05a21da0cf181c356--the-samantha-sh-project.netlify.app (producción sin tocar).
- **Web:** desde el PR 20 (Jorge, 2026-12-22), `web/series.json` lleva el cap. 4 como borrador (`draft`).
- **Canon del fragmento 4:** el llavero de Cheshire es un regalo de Justin (CHE-16). En qué salida se lo da y qué se dicen se decide al preparar ese fragmento.
- **CI:** `833acc1` (D4-36, con `recorridos (4)`) y `c102c16` en verde; en `e196847` (T-200 a T-203) faltaba por terminar `codigo`. Regla: un paso de ficha por subida.
- **PR:** ninguna abierta.

| id | rol responsable | tarea | bloquea a | estado |
|---|---|---|---|---|
| T-190 | implementacion | Cap. 4 implementado en `Capitulo 4/fuente/` (las 46 fichas en `implementada`). Dorado grabado (`tests/dorado/capitulo-4.json`; regrabado en T-194 con la clave incompleta y el 2026-12-22 con D4-36, DUDA-10 resuelta). Falta que el autor juegue el capítulo (fichas a `verificada`) | — | abierta |
| T-038 | diseno-capitulos | Verdad en fragmentos desde el cap. 4 (M-11 y su tabla; P-002; P-11 = 6). **Cap. 4 hecho** (D4-17 a D4-20: un solo soporte, excepción del autor). Queda el reparto de los caps. 5-7: cada uno con al menos un soporte más de los fragmentos que reparte, compensar a quien sale del cap. 4 con 0 o 1, y el 6 legible en el cap. 7 para quien llegue con 5; el diseño lo demuestra con una tabla de recorridos. Se hace con el diseño de cada capítulo | — | abierta |
| T-204 | diseno-capitulos | Al diseñar el cap. 5, decidir si la torre de la mansión (EXT-09, visible en el póster y en el avance) se visita o queda cerrada: quien la vea querrá subir. El interior no está fijado en la biblia | — | abierta |
