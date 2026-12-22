# Pendientes entre roles

Tareas que pasan de un rol a otro. Reglas en `docs/ROLES.md`. Las dudas de canon (P-xx) viven en `bible/pendientes.md`.

Estados: `abierta` · `en curso` · `bloqueada` · `hecha`. Quien detecta algo fuera de su rol **lo añade aquí**; cada rol solo cierra las suyas. Cada tarea en una o dos frases; el detalle, en el diseño, la ficha o `docs/informes/`. Las tareas hechas están en `pendientes-archivo.md` (`python3 tools/pendientes.py --archivar` al cerrar la sesión).

## Siguiente sesión

_Actualizado: 2026-12-22, al cerrar la sesión de `arte` sobre el póster y las escenas del cap. 4._

**Abre con:** `Rol: implementacion. Tarea: T-198` (meter el dibujo de Justin en los caps. 3 y 4). Va antes que T-190 para que el autor, al jugar el cap. 4, ya vea el dibujo.

**Qué es:** el texto que describe el dibujo es común a los dos capítulos (`shared/comun/dibujo.twee`), pero la imagen no sale en ninguno. La buena es `Concept Art/Personajes/Justin/Dibujo de Justin - Cheshire felina v2.0.png`; la v1.0 no se usa (spoiler: brazos sin guantes).

**Proceso:**
1. Leer `docs/ROLES.md`, `prompts/roles/implementacion.md`, `docs/HARLOWE-TRAMPAS.md`, `shared/comun/dibujo.twee` y las fichas `diseno/cap3/fichas/cafeteria-dibujo.md` y `diseno/cap4/fichas/valla-dibujo.md`.
2. El fragmento se muestra a mitad de frase: decidir dónde va la imagen sin partirla. Modelo: las imágenes del cap. 2 (`resources/images/`, clase `espejo-img`).
3. `tools/build.sh` y `test_recorridos.py` de los caps. 3 y 4, `comprobar_pasaje.py`, `comprobar_flujo.sh`, y ver la imagen en Chromium. Volver a publicar el cap. 3 solo con el sí del autor.
4. Después: el autor juega el cap. 4 y decide DUDA-10 (D4-35 a D4-39 de `diseno/cap4/diseno.md`); con eso, T-190 pasa las 46 fichas a `verificada`.

**Dónde se quedó:**
- **Arte del cap. 4:** póster (sin título y «El exterior»), `Campo abierto`, `La sombra` y el dibujo de Justin v2.0, aprobados y en `diseno/arte/registro.md`. Idea sin empezar: el lago con el reflejo (`_frag/cap4/lago/reflejo`).
- **Pregunta abierta al autor (T-199):** quién le regala el peluche a Cheshire y cuándo.
- **Cap. 4:** implementado, las 46 fichas en `implementada`; falta jugarlo (T-190).
- **Otras abiertas:** T-197 (la mansión, en la biblia antes del cap. 5), T-200 (comparar imágenes), T-038 (reparto de la Verdad en los caps. 5-7).
- **Ramas:** `capitulo4-arte` fusionada en `integration` (avance directo, con aprobación del autor, 2026-12-22); el cierre de esta sesión va en un commit posterior de `capitulo4-arte`. `capitulo-4` ya no existe en GitHub. Antes: `capitulo-4` fusionada en `integration` (avance directo, con aprobación del autor, 2026-12-21); vista previa de `integration` en Netlify: https://6b2983b05a21da0cf181c356--the-samantha-sh-project.netlify.app (producción sin tocar). `capitulo-4-implementacion` era una copia de seguridad: borrarla a mano en GitHub. `master` = `integration` de antes del 2026-12-18. Ramas fusionadas que siguen en GitHub y hay que borrar a mano (el proxy rechaza el borrado): `regla-preparacion`, `borrador-fragmento-2`, `borrador-f2-reaccion`, `cierre-fragmento-2`, `cierre-sesion-f2`, `verdad-f2-canon`, `verdad-f2-fichas`, `verdad-f2-narracion`, `verdad-f2-enriquecida`, `verdad-f2-aprobada`, `verdad-f2-implementacion`, `verdad-f2-temporal`, `web-ch3-prompts` y `web-ch2-marta-cutout`.
- **CI:** `db4e428` en verde (`recorridos` no se ejecutó: no había cambios que lo pidieran). Regla: un paso de ficha por subida.
- **PR:** ninguna abierta.

| id | rol responsable | tarea | bloquea a | estado |
|---|---|---|---|---|
| T-190 | implementacion | Cap. 4 implementado en `Capitulo 4/fuente/` (las 46 fichas en `implementada`). Dorado grabado (`tests/dorado/capitulo-4.json`; regrabado en T-194 con la clave incompleta). Falta que el autor juegue el capítulo (fichas a `verificada`) | — | abierta |
| T-197 | diseno-narrativo | Aspecto exterior de la mansión (EXT-05, EXT-07 no lo definen): el autor acepta el del póster del cap. 4 (2026-12-22): caserón victoriano oscuro, torre central puntiaguda, tejados a dos aguas con buhardillas y chimeneas, porche con escalones de piedra y ventanas encendidas. Llevarlo a `bible/lugares/exterior.md` con el sí del autor, antes de diseñar el cap. 5. Referencia: `Concept Art/Posters/Capitulo 4/Poster Capitulo 4 v1.0.png` | — | abierta |
| T-198 | implementacion | Mostrar el dibujo de Justin en los caps. 3 y 4: `Concept Art/Personajes/Justin/Dibujo de Justin - Cheshire felina v2.0.png` (no la v1.0: spoiler), junto a su descripción común en `shared/comun/dibujo.twee`, que muestran `Cafetería Dibujo` y `Valla Dibujo` a mitad de frase. Copia para el juego en `Capitulo N/build/resources/images/`, como las imágenes del cap. 2; texto sin cambios; comprobar los dorados de los dos capítulos. El cap. 3 ya está publicado: hay que volver a publicarlo, con el sí del autor | — | abierta |
| T-199 | diseno-narrativo | El llavero de peluche de Cheshire (CHE-03) es un regalo **posterior** al dibujo felino de Justin (autor, 2026-12-22); la biblia no lo dice (CHE-14 solo lo relaciona con su estilo). Falta que el autor diga quién se lo regala y cuándo; probable spoiler | — | abierta |
| T-200 | arquitectura | `tools/imagen_arte.py`: orden `comparar <antes> <despues> <salida.png>` (diferencia de dos imágenes del mismo tamaño, multiplicada ×4, para ver que una edición de Gemini solo cambió lo pedido) y opción `--aclarar N` en `recortar` (destapa lo que se esconde en una silueta). En la sesión de arte del cap. 4 se hizo a mano cuatro veces con PIL (`ImageChops.difference`, `ImageEnhance.Brightness`). Con ellas, una línea en la skill `arte`, paso 3 | — | abierta |
| T-038 | diseno-capitulos | Verdad en fragmentos desde el cap. 4 (M-11 y su tabla; P-002; P-11 = 6). **Cap. 4 hecho** (D4-17 a D4-20: un solo soporte, excepción del autor). Queda el reparto de los caps. 5-7: cada uno con al menos un soporte más de los fragmentos que reparte, compensar a quien sale del cap. 4 con 0 o 1, y el 6 legible en el cap. 7 para quien llegue con 5; el diseño lo demuestra con una tabla de recorridos. Se hace con el diseño de cada capítulo | — | abierta |
