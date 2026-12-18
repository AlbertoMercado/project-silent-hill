# Pendientes entre roles

Tareas que pasan de un rol a otro. Reglas en `docs/ROLES.md`. Las dudas de canon (P-xx) viven en `bible/pendientes.md`.

Estados: `abierta` · `en curso` · `bloqueada` · `hecha`. Quien detecta algo fuera de su rol **lo añade aquí**; cada rol solo cierra las suyas. Cada tarea en una o dos frases; el detalle, en el diseño, la ficha o `docs/informes/`. Las tareas hechas están en `pendientes-archivo.md` (`python3 tools/pendientes.py --archivar` al cerrar la sesión).

## Siguiente sesión

_Actualizado: 2026-12-17, al cerrar la sesión del diseño del cap. 4 (T-168, aprobado por el autor) y de la fusión de `integration` en `master`._

**Abre con:** `Rol: diseno-narrativo. Tarea: T-178` (recomendación de `tools/pendientes.py`).

**Qué es:** llevar a `bible/` el canon que pide el diseño del cap. 4: el paso «muy grave» (−20) de M-08 para negarle el dibujo, el exterior como lugar nuevo (la isla, anochecer con niebla, mirador, lago con +1 de cordura, la mansión), la sombra (la mujer de la planta 3 ataca, −1) y, si el autor lo acepta, la empatía en M-09. Desbloquea T-180 (código del cap. 4).

**Proceso:**
1. Leer `docs/ROLES.md`, `prompts/roles/diseno-narrativo.md`, `bible/README.md`, `diseno/cap4/diseno.md` (DUDA-7 a DUDA-9) y el borrador de los caps. 4-7 («Cheshire como guía», «El exterior es una isla», «La sombra»). Rama nueva desde `integration`.
2. Crítica de editor y propuesta al autor; con su visto bueno, `bible/lugares/` (lugar nuevo), M-08, `mundo.md` y, si toca, M-09 y `bible/hilos.md`. Commit propio `canon: …`.
3. Comprobaciones: `tools/comprobar_flujo.sh` y `python3 tools/comprobar_rol.py diseno-narrativo --contra integration`.

**Dónde se quedó:**
- **Cap. 4:** diseño aprobado (2026-12-17) y 44 esqueletos en `diseno/cap4/fichas/` más la ficha común `diseno/comun/codigo-reaccion-incompleto.md`. Falta el texto del autor para preparación; las cuatro frases de Cheshire en el lago son T-179.
- **Ramas:** `master` = `integration` (`b53e240`), más este cierre en `integration` si el autor lo aprueba. Producción sin desplegar (Actions → `deploy`, «producción»). Ramas fusionadas que siguen en GitHub y hay que borrar a mano (el proxy rechaza el borrado): `borrador-fragmento-2`, `borrador-f2-reaccion`, `cierre-fragmento-2`, `cierre-sesion-f2`, `capitulo-4`, `verdad-f2-canon`, `verdad-f2-fichas`, `verdad-f2-narracion`, `verdad-f2-enriquecida`, `verdad-f2-aprobada`, `verdad-f2-implementacion`, `verdad-f2-temporal`, `web-ch3-prompts` y `web-ch2-marta-cutout`.
- **PR:** ninguna abierta.

| id | rol responsable | tarea | bloquea a | estado |
|---|---|---|---|---|
| T-038 | diseno-capitulos | Verdad en fragmentos desde el cap. 4 (M-11 y su tabla; P-002; P-11 = 6). **Cap. 4 hecho** (D4-17 a D4-20: un solo soporte, excepción del autor). Queda el reparto de los caps. 5-7: cada uno con al menos un soporte más de los fragmentos que reparte, compensar a quien sale del cap. 4 con 0 o 1, y el 6 legible en el cap. 7 para quien llegue con 5; el diseño lo demuestra con una tabla de recorridos. Se hace con el diseño de cada capítulo | — | abierta |
| T-177 | arquitectura | `tools/test_verdad.py` solo juega fragmentos de prueba (`tests/verdad/`). Añadir una prueba que compile los fragmentos reales de `shared/verdad/` y compruebe en Chromium que no pintan `tw-error`, que los corchetes de las acotaciones se ven y que la reacción del 2 sale con `_cheshire` en `"presente"` y en `"ausente"` (en T-175 se hizo a mano con un arnés provisional) | — | abierta |
| T-178 | diseno-narrativo | Canon que pide el diseño del cap. 4 (`diseno/cap4/diseno.md`, DUDA-7 a DUDA-9): el paso «muy grave» (−20) en M-08, que solo usa el dibujo; el exterior como lugar nuevo en `bible/lugares/` (la isla, anochecer con niebla, mirador, lago con +1 de cordura, la mansión) y la sombra (la mujer de la planta 3 ataca, −1); y, si el autor lo acepta, el sentido de empatía de la afinidad en M-09  **Hecho (2026-12-17):** M-08 (paso muy grave −20), M-09 (empatía), M-05 (cordura en el cap. 4), M-16 (la sombra), MUJ-08, `bible/lugares/exterior.md` (EXT-01 a EXT-07), H-16 diseñado y una línea en `contexto-minimo.md`. | T-180 | hecha |
| T-179 | autor | Dar las cuatro frases de Cheshire junto al lago, una por tramo de afinidad (DUDA-5 de `diseno/cap4/diseno.md`; ficha `diseno/cap4/fichas/lago-cheshire.md`). El resto del diseño del cap. 4 está aprobado (2026-12-17) | — | abierta |
| T-180 | arquitectura | Código del cap. 4 (D4-31 a D4-33 de `diseno/cap4/diseno.md`): posiciones 16-20 del registro, los valores nuevos del dibujo (dado, negado), la tabla de PALABRAS del cap. 4 (D4-33, ya elegidas) y las longitudes; la entrada al cap. 4 ya existe  **Hecho (2026-12-17):** `shared/logic/codigo_datos.twee` (posiciones 16-20, dibujo dado/negado, escalera con `desconocido`, `_datos/codigo/cap4` con 8 palabras y longitud 21); `tools/test_codigo.py` con la tabla real (sin `tests/codigo/cap4_relleno.twee`) y la ida y vuelta del cap. 4; `docs/CODIGO-ENCADENADO.md`; `tools/test_recorridos.py` sube en su copia el tope de 500 filas del panel de Harlowe, que ocultaba las variables del código (`docs/TESTS.md`). | T-181 | hecha |
| T-181 | diseno-narrativo | `bible/decisiones.md`: añadir «PALABRA y registro del cap. 4» (posiciones 16-20 y los valores dado y negado del dibujo, D4-32; las 8 palabras, D4-33, de `diseno/cap4/diseno.md`), como está implantado en `shared/logic/codigo_datos.twee` (T-180)  **Hecho (2026-12-18):** sección «PALABRA y registro del cap. 4» en `bible/decisiones.md`. | — | hecha |
| T-182 | arquitectura | Llevar a `prompts/roles/preparacion-pasaje.md` y `docs/ROLES.md` la regla del autor (2026-12-18): si lo hablado o un borrador ya dice cómo es una escena, preparacion-pasaje puede escribir una narración breve con eso. Si el autor da texto, manda el suyo y se juntan; donde deja huecos o pide que se proponga, se rellenan, marcados en el comentario de la ficha. Sigue prohibido inventar lo que no está ni en el texto ni en lo hablado | — | abierta |
