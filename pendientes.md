# Pendientes entre roles

Tareas que pasan de un rol a otro. Reglas en `docs/ROLES.md`. Las dudas de canon (P-xx) viven en `bible/pendientes.md`.

Estados: `abierta` · `en curso` · `bloqueada` · `hecha`. Quien detecta algo fuera de su rol **lo añade aquí**; cada rol solo cierra las suyas. Cada tarea en una o dos frases; el detalle, en el diseño, la ficha o `docs/informes/`. Las tareas hechas están en `pendientes-archivo.md` (`python3 tools/pendientes.py --archivar` al cerrar la sesión).

## Siguiente sesión

_Actualizado: 2026-12-18, al cerrar la sesión de preparacion-pasaje del cap. 4 (seis fichas preparadas)._

**Abre con:** `Rol: arquitectura. Tarea: T-182` (lo eligió el autor: la regla nueva de preparacion-pasaje tiene que estar escrita antes de seguir con las fichas; `tools/pendientes.py` recomienda la más antigua, T-038, que no corre prisa).

**Qué es:** escribir en el contrato del rol preparacion-pasaje la regla que dio el autor el 2026-12-18. Si lo hablado o un borrador ya dice cómo es una escena, el rol puede escribir una narración breve con eso. Si el autor da texto, manda el suyo y se juntan. Donde deja huecos, o pide que se proponga, el rol los rellena y lo marca en el comentario de la ficha.

**Proceso:**
1. Leer `docs/ROLES.md`, `prompts/roles/arquitectura.md`, `prompts/roles/preparacion-pasaje.md` y `docs/roles.json`. Rama `capitulo-4` (o una nueva desde ella).
2. Cambiar `prompts/roles/preparacion-pasaje.md` («Te detienes» y «Cómo trabajas») y la fila de preparacion-pasaje en `docs/ROLES.md`, sin quitar «nunca inventas lo que no está ni en el texto ni en lo hablado». Revisar si `docs/FLUJO-DE-TRABAJO.md` o `prompts/` (prompt B) dicen lo contrario. Enseñar el cambio al autor antes del commit.
3. Comprobaciones: `tools/comprobar_flujo.sh` y `python3 tools/comprobar_rol.py arquitectura --contra integration`.
4. Después, seguir con preparacion-pasaje en el cap. 4: `Rol: preparacion-pasaje. Tarea: Campo Dibujo Dado y Campo Dibujo Negado` (el autor quiere que la IA proponga un borrador con lo hablado; ver «Dónde se quedó»).

**Dónde se quedó:**
- **Cap. 4, fichas preparadas** (rama `capitulo-4`, subida): `inicio`, `fuera-de-blackwood`, `valla-rota`, `valla-dibujo`, `campo-abierto` y `campo-cheshire`. Las demás siguen en esqueleto. Las siguientes son `campo-dibujo-dado` y `campo-dibujo-negado`: el autor aún no ha dado su texto y está pendiente de decir si la IA propone el borrador (la regla de T-182 lo permite). Las cuatro frases de Cheshire en el lago son T-179.
- **Decisiones del autor en las fichas (2026-12-18):** durante la persecución, las ubicaciones no muestran su descripción, solo el aviso de llegada y los caminos (lo aplican `fuera-de-blackwood`, `valla-rota` y `campo-abierto`; va al diseño en T-183). En «Fuera de Blackwood» no hay tapia (los muros altos son del patio). Tras la discusión con Cheshire, su texto para las visitas al campo está en `campo-abierto` (D4-12 no cambia).
- **Ramas:** `capitulo-4` = `integration` más los commits de esta sesión, sin fusionar (la fusión en `integration` necesita la aprobación del autor). `master` = `integration` antes de la sesión. Ramas fusionadas que siguen en GitHub y hay que borrar a mano (el proxy rechaza el borrado): `borrador-fragmento-2`, `borrador-f2-reaccion`, `cierre-fragmento-2`, `cierre-sesion-f2`, `verdad-f2-canon`, `verdad-f2-fichas`, `verdad-f2-narracion`, `verdad-f2-enriquecida`, `verdad-f2-aprobada`, `verdad-f2-implementacion`, `verdad-f2-temporal`, `web-ch3-prompts` y `web-ch2-marta-cutout`.
- **PR:** ninguna abierta.

| id | rol responsable | tarea | bloquea a | estado |
|---|---|---|---|---|
| T-038 | diseno-capitulos | Verdad en fragmentos desde el cap. 4 (M-11 y su tabla; P-002; P-11 = 6). **Cap. 4 hecho** (D4-17 a D4-20: un solo soporte, excepción del autor). Queda el reparto de los caps. 5-7: cada uno con al menos un soporte más de los fragmentos que reparte, compensar a quien sale del cap. 4 con 0 o 1, y el 6 legible en el cap. 7 para quien llegue con 5; el diseño lo demuestra con una tabla de recorridos. Se hace con el diseño de cada capítulo | — | abierta |
| T-177 | arquitectura | `tools/test_verdad.py` solo juega fragmentos de prueba (`tests/verdad/`). Añadir una prueba que compile los fragmentos reales de `shared/verdad/` y compruebe en Chromium que no pintan `tw-error`, que los corchetes de las acotaciones se ven y que la reacción del 2 sale con `_cheshire` en `"presente"` y en `"ausente"` (en T-175 se hizo a mano con un arnés provisional) | — | abierta |
| T-179 | autor | Dar las cuatro frases de Cheshire junto al lago, una por tramo de afinidad (DUDA-5 de `diseno/cap4/diseno.md`; ficha `diseno/cap4/fichas/lago-cheshire.md`). El resto del diseño del cap. 4 está aprobado (2026-12-17) | — | abierta |
| T-182 | arquitectura | Llevar a `prompts/roles/preparacion-pasaje.md` y `docs/ROLES.md` la regla del autor (2026-12-18): si lo hablado o un borrador ya dice cómo es una escena, preparacion-pasaje puede escribir una narración breve con eso. Si el autor da texto, manda el suyo y se juntan; donde deja huecos o pide que se proponga, se rellenan, marcados en el comentario de la ficha. Sigue prohibido inventar lo que no está ni en el texto ni en lo hablado | — | abierta |
| T-183 | diseno-capitulos | `diseno/cap4/diseno.md`, D4-27: añadir la decisión del autor (2026-12-18) de que en la persecución las ubicaciones no muestran su descripción ni lo que haya en ellas (Cheshire, el papel), solo `_frag/cap4/llegada` y los caminos. Ya la recogen las fichas `fuera-de-blackwood`, `valla-rota` y `campo-abierto`, y la seguirán las demás ubicaciones | — | abierta |
