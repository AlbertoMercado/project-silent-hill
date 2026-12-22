# Pendientes entre roles

Tareas que pasan de un rol a otro. Reglas en `docs/ROLES.md`. Las dudas de canon (P-xx) viven en `bible/pendientes.md`.

Estados: `abierta` · `en curso` · `bloqueada` · `hecha`. Quien detecta algo fuera de su rol **lo añade aquí**; cada rol solo cierra las suyas. Cada tarea en una o dos frases; el detalle, en el diseño, la ficha o `docs/informes/`. Las tareas hechas están en `pendientes-archivo.md` (`python3 tools/pendientes.py --archivar` al cerrar la sesión).

## Siguiente sesión

_Actualizado: 2026-12-22, tras resolver DUDA-10 del cap. 4 (T-190)._

**Abre con:** el autor termina de jugar el cap. 4 y lo da por bueno (DUDA-10 ya está resuelta: D4-36, con el alcance no hay pullita); con eso, `Rol: implementacion. Tarea: T-190` pasa las 46 fichas a `verificada`.

**Qué es:** el cap. 4 está implementado y con sus imágenes; solo falta que el autor lo dé por bueno.

**Proceso:**
1. Leer `docs/ROLES.md`, `prompts/roles/implementacion.md` y la ficha de lo que haya que cambiar.
2. Aplicar lo que el autor pida al jugarlo, siempre desde su ficha, y pasar las fichas a `verificada` (un paso de ficha por subida).
3. `tools/build.sh 4`, `test_recorridos.py 4`, `comprobar_pasaje.py diseno` y `comprobar_flujo.sh`.

**Dónde se quedó:**
- **Arte del cap. 4:** póster (sin título, «El exterior» y el avance «Coming Soon»), `Campo abierto`, `La sombra` y el dibujo de Justin v2.0, aprobados y en `diseno/arte/registro.md`. Idea sin empezar: el lago con el reflejo (`_frag/cap4/lago/reflejo`).
- **Pregunta abierta al autor (T-199):** quién le regala el peluche a Cheshire y cuándo.
- **Cap. 4:** implementado, las 46 fichas en `implementada`; falta jugarlo (T-190).
- **Otras abiertas:** T-200 (comparar imágenes), T-038 (reparto de la Verdad en los caps. 5-7).
- **Ramas:** `capitulo4-arte` fusionada en `integration` (avance directo, con aprobación del autor, 2026-12-22); el cierre de esta sesión va en un commit posterior de `capitulo4-arte`. `capitulo-4` ya no existe en GitHub. Antes: `capitulo-4` fusionada en `integration` (avance directo, con aprobación del autor, 2026-12-21); vista previa de `integration` en Netlify: https://6b2983b05a21da0cf181c356--the-samantha-sh-project.netlify.app (producción sin tocar). `capitulo-4-implementacion` era una copia de seguridad: borrarla a mano en GitHub. `master` = `integration` de antes del 2026-12-18. Ramas fusionadas que siguen en GitHub y hay que borrar a mano (el proxy rechaza el borrado): `regla-preparacion`, `borrador-fragmento-2`, `borrador-f2-reaccion`, `cierre-fragmento-2`, `cierre-sesion-f2`, `verdad-f2-canon`, `verdad-f2-fichas`, `verdad-f2-narracion`, `verdad-f2-enriquecida`, `verdad-f2-aprobada`, `verdad-f2-implementacion`, `verdad-f2-temporal`, `web-ch3-prompts` y `web-ch2-marta-cutout`.
- **CI:** `db4e428` en verde (`recorridos` no se ejecutó: no había cambios que lo pidieran). Regla: un paso de ficha por subida.
- **PR:** ninguna abierta.

| id | rol responsable | tarea | bloquea a | estado |
|---|---|---|---|---|
| T-190 | implementacion | Cap. 4 implementado en `Capitulo 4/fuente/` (las 46 fichas en `implementada`). Dorado grabado (`tests/dorado/capitulo-4.json`; regrabado en T-194 con la clave incompleta y el 2026-12-22 con D4-36, DUDA-10 resuelta). Falta que el autor juegue el capítulo (fichas a `verificada`) | — | abierta |
| T-201 | arquitectura | `.gitignore` ignora `Capitulo 3/build/` entero: la imagen de T-198 se añadió con `git add -f`, y una nueva pasaría inadvertida y no se publicaría. Ignorar solo el HTML (`Capitulo 3/build/index.html`) y hacer lo mismo con el del cap. 4, que hoy no se ignora | — | abierta |
| T-199 | diseno-narrativo | El llavero de peluche de Cheshire (CHE-03) es un regalo **posterior** al dibujo felino de Justin (autor, 2026-12-22); la biblia no lo dice (CHE-14 solo lo relaciona con su estilo). Falta que el autor diga quién se lo regala y cuándo; probable spoiler | — | abierta |
| T-200 | arquitectura | `tools/imagen_arte.py`: orden `comparar <antes> <despues> <salida.png>` (diferencia de dos imágenes del mismo tamaño, multiplicada ×4, para ver que una edición de Gemini solo cambió lo pedido) y opción `--aclarar N` en `recortar` (destapa lo que se esconde en una silueta). En la sesión de arte del cap. 4 se hizo a mano cuatro veces con PIL (`ImageChops.difference`, `ImageEnhance.Brightness`). Con ellas, una línea en la skill `arte`, paso 3 | — | abierta |
| T-038 | diseno-capitulos | Verdad en fragmentos desde el cap. 4 (M-11 y su tabla; P-002; P-11 = 6). **Cap. 4 hecho** (D4-17 a D4-20: un solo soporte, excepción del autor). Queda el reparto de los caps. 5-7: cada uno con al menos un soporte más de los fragmentos que reparte, compensar a quien sale del cap. 4 con 0 o 1, y el 6 legible en el cap. 7 para quien llegue con 5; el diseño lo demuestra con una tabla de recorridos. Se hace con el diseño de cada capítulo | — | abierta |
| T-202 | arquitectura | `tools/titulo_poster.py`: opción para la franja de avance («COMING SOON» y «CAPÍTULO N» sobre el póster sin título), que en el cap. 4 se hizo con un script suelto de PIL. Medidas en `diseno/arte/registro.md`, «Poster Capitulo 4 - Avance v1.0»; la altura de la franja, como parámetro, porque depende de dónde estén los personajes. Con ella, una línea en la skill `arte`, paso 6 | — | abierta |
