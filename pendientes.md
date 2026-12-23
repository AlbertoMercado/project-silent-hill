# Pendientes entre roles

Tareas que pasan de un rol a otro. Reglas en `docs/ROLES.md`. Las dudas de canon (P-xx) viven en `bible/pendientes.md`.

Estados: `abierta` · `en curso` · `bloqueada` · `hecha`. Quien detecta algo fuera de su rol **lo añade aquí**; cada rol solo cierra las suyas. Cada tarea en una o dos frases; el detalle, en el diseño, la ficha o `docs/informes/`. Las tareas hechas están en `pendientes-archivo.md` (`python3 tools/pendientes.py --archivar` al cerrar la sesión).

## Siguiente sesión

_Actualizado: 2026-12-23, al aprobar el autor el cap. 4 (T-190, `implementacion`)._

**Abre con:** `Rol: diseno-capitulos. Tarea: T-038`: el reparto de la Verdad se hace con el diseño de cada capítulo, así que toca empezar el cap. 5; al diseñarlo se decide también T-204 (la torre).

**Qué es:** el cap. 4 está terminado: jugado y aprobado por el autor, con las 46 fichas en `verificada`.

**Proceso:**
1. Leer `docs/ROLES.md`, `prompts/roles/diseno-capitulos.md`, el canon de `bible/`, `diseno/cap4/diseno.md` y `diseno/_borrador-estructura-caps4-7.md`.
2. Con el autor, el esquema del cap. 5; de él salen `diseno/cap5/diseno.md` y los esqueletos de ficha.
3. Si falta canon, no se inventa: DUDA y pendiente para `diseno-narrativo`.

**Dónde se quedó:**
- **Arte del cap. 4:** póster (sin título, «El exterior» y el avance «Coming Soon»), `Campo abierto`, `La sombra` y el dibujo de Justin v2.0, aprobados y en `diseno/arte/registro.md`. Idea sin empezar: el lago con el reflejo (`_frag/cap4/lago/reflejo`).
- **Cap. 4:** aprobado por el autor el 2026-12-23, las 46 fichas en `verificada` (T-190). Último cambio: D4-11 (T-206): el dibujo de la valla solo sale tras ver a Cheshire buscando en el campo. DUDA-10 resuelta: cuando Cheshire alcanza a Samantha no hay pullita ni su −5 (D4-36); D4-35 y D4-37 a D4-39, como estaban.
- **Otras abiertas:** T-204 (la torre de la mansión, cap. 5), T-038 (reparto de la Verdad en los caps. 5-7).
- **Ramas:** se trabaja directamente en `integration`, con aprobación del autor en cada subida; `master` = `integration` de antes del 2026-12-18. Casi todas las ramas fusionadas ya no están en GitHub; de las nuestras queda `capitulo4-arte` (fusionada), que se borra a mano si el autor quiere. Las `web-…` son de Jorge. Vista previa de `integration` en Netlify del 2026-12-23, con T-206: https://6b2be58289b1093468f61800--the-samantha-sh-project.netlify.app (producción sin tocar).
- **Web:** desde el PR 20 (Jorge, 2026-12-22), `web/series.json` lleva el cap. 4 como borrador (`draft`).
- **Canon del fragmento 4:** el llavero de Cheshire es un regalo de Justin (CHE-16). En qué salida se lo da y qué se dicen se decide al preparar ese fragmento.
- **CI:** `4aa11f3` (T-206, con `recorridos 4`) en verde. Regla: un paso de ficha por subida.
- **PR:** ninguna abierta.

| id | rol responsable | tarea | bloquea a | estado |
|---|---|---|---|---|
| T-038 | diseno-capitulos | Verdad en fragmentos desde el cap. 4 (M-11 y su tabla; P-002; P-11 = 6). **Cap. 4 hecho** (D4-17 a D4-20: un solo soporte, excepción del autor). Queda el reparto de los caps. 5-7: cada uno con al menos un soporte más de los fragmentos que reparte, compensar a quien sale del cap. 4 con 0 o 1, y el 6 legible en el cap. 7 para quien llegue con 5; el diseño lo demuestra con una tabla de recorridos. Se hace con el diseño de cada capítulo | — | abierta |
| T-204 | diseno-capitulos | Al diseñar el cap. 5, decidir si la torre de la mansión (EXT-09, visible en el póster y en el avance) se visita o queda cerrada: quien la vea querrá subir. El interior no está fijado en la biblia | — | abierta |
| T-207 | diseno-narrativo | Al cerrar el brainstorming del cap. 5 (`diseno/_borrador-cap5.md`), pasar a `bible/` lo aceptado: M-08, la afinidad también sube al ayudar a Valerie hasta el final (+10, tras el −5 de enfrentarse a Cheshire; apartado 7, D5-ag), y por qué Cheshire es reacia a ayudar; la historia de Valerie (apartado 2); el fragmento 3 pasa a ser el diario de Justin y el 4, un diario sin firma que termina con el regalo en la azotea ; el nuevo contenido del 5 y el 6 (apartados 9 a 11, con los ids que cambian) | — | abierta |
| T-208 | diseno-capitulos | Ampliar el aviso de contenido (`diseno/comun/aviso-contenido.md`, común a todos los capítulos) para nombrar el contenido sexual del cap. 5, y preguntar al autor si se recomienda una edad (`diseno/_borrador-cap5.md`, apartado 4). Antes de publicar el cap. 5 | — | abierta |
