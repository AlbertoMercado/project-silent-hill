# Pendientes entre roles

Tareas que pasan de un rol a otro. Reglas en `docs/ROLES.md`. Las dudas de canon (P-xx) viven en `bible/pendientes.md`.

Estados: `abierta` · `en curso` · `bloqueada` · `hecha`. Quien detecta algo fuera de su rol **lo añade aquí**; cada rol solo cierra las suyas. Cada tarea en una o dos frases; el detalle, en el diseño, la ficha o `docs/informes/`. Las tareas hechas están en `pendientes-archivo.md` (`python3 tools/pendientes.py --archivar` al cerrar la sesión).

## Siguiente sesión

_Actualizado: 2026-12-21, al aprobar el autor las 44 fichas del cap. 4._

**Abre con:** `Rol: implementacion. Tarea: cap. 4` (sesión nueva). `tools/pendientes.py` recomienda T-038, pero esa se hace con el diseño de los caps. 5-7, después de implementar el 4.

**Qué es:** escribir en Harlowe 3.3.9 los 44 pasajes del cap. 4 en `Capitulo 4/fuente/`, un fichero por localización o escena, desde las fichas aprobadas de `diseno/cap4/fichas/` (aprobadas por el autor el 2026-12-21). `python3 tools/preparar_implementacion.py 4` da 0 BLOQUEA, 0 ADAPTAR y 0 AVISO.

**Proceso:**
1. Leer `docs/ROLES.md`, `prompts/roles/implementacion.md`, `docs/HARLOWE-TRAMPAS.md`, `diseno/cap4/diseno.md` (D4-01 a D4-34, tablas «Pasajes» y «Transiciones») y, por pasaje, su ficha. Prompt D: `python3 tools/prompt.py` (ver `prompts/`).
2. Montar el capítulo como el 3: piezas comunes de `shared/` (código, Verdad, HUD y cordura, aviso), `_datos/cap4/…` y `_frag/cap4/…`. Texto compartido con el cap. 3 (`recapitulacion`, la descripción del dibujo en `valla-dibujo`, el final común de `campo-cheshire`): con `(display:)` o variantes, nunca copiado (regla 7). Registro del cap. 4 (D4-32): lo implanta arquitectura en `shared/logic/codigo*.twee`; si falta, pendiente para arquitectura.
3. Al terminar: `lint_twee.py "Capitulo 4/fuente" shared/logic`, `tools/build.sh 4`, `test_recorridos.py 4` (grabar), `comprobar_grafo.py 4`, `comprobar_pasaje.py diseno`, `comprobar_flujo.sh`; fichas a `implementada`.

**Dónde se quedó:**
- **Cap. 4:** las 44 fichas en `aprobada` (2026-12-21). Última decisión de diseño: si Samantha no entra en la mansión mientras Cheshire busca, Cheshire se va (D4-21; ficha `mover`). Sin dudas abiertas en el diseño.
- **Abiertas:** T-038 (reparto de la Verdad en los caps. 5-7, con su diseño).
- **Ramas:** `capitulo-4` subida y por delante de `integration` (fusión con aprobación del autor). `master` = `integration` de antes del 2026-12-18. Ramas fusionadas que siguen en GitHub y hay que borrar a mano (el proxy rechaza el borrado): `regla-preparacion`, `borrador-fragmento-2`, `borrador-f2-reaccion`, `cierre-fragmento-2`, `cierre-sesion-f2`, `verdad-f2-canon`, `verdad-f2-fichas`, `verdad-f2-narracion`, `verdad-f2-enriquecida`, `verdad-f2-aprobada`, `verdad-f2-implementacion`, `verdad-f2-temporal`, `web-ch3-prompts` y `web-ch2-marta-cutout`.
- **PR:** ninguna abierta.

| id | rol responsable | tarea | bloquea a | estado |
|---|---|---|---|---|
| T-038 | diseno-capitulos | Verdad en fragmentos desde el cap. 4 (M-11 y su tabla; P-002; P-11 = 6). **Cap. 4 hecho** (D4-17 a D4-20: un solo soporte, excepción del autor). Queda el reparto de los caps. 5-7: cada uno con al menos un soporte más de los fragmentos que reparte, compensar a quien sale del cap. 4 con 0 o 1, y el 6 legible en el cap. 7 para quien llegue con 5; el diseño lo demuestra con una tabla de recorridos. Se hace con el diseño de cada capítulo | — | abierta |
