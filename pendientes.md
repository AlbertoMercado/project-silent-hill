# Pendientes entre roles

Tareas que pasan de un rol a otro. Reglas en `docs/ROLES.md`. Las dudas de canon (P-xx) viven en `bible/pendientes.md`.

Estados: `abierta` · `en curso` · `bloqueada` · `hecha`. Quien detecta algo fuera de su rol **lo añade aquí**; cada rol solo cierra las suyas. Cada tarea en una o dos frases; el detalle, en el diseño, la ficha o `docs/informes/`. Las tareas hechas están en `pendientes-archivo.md` (`python3 tools/pendientes.py --archivar` al cerrar la sesión).

## Siguiente sesión

_Actualizado: 2026-12-21, al cerrar la sesión de T-184 (diseno-narrativo), T-183 (diseno-capitulos), T-185 y T-177 (arquitectura)._

**Abre con:** la revisión del autor de las fichas del cap. 4 (no es un rol de la IA: «aprobada» la pone el autor, `docs/ROLES.md`). En paralelo, si se quiere: `Rol: diseno-capitulos. Tarea: T-186` (cinco minutos). `tools/pendientes.py` recomienda T-038, pero esa se hace con el diseño de los caps. 5-7, después de implementar el 4.

**Qué es:** leer en cada ficha de `diseno/cap4/fichas/` la «Narración enriquecida» y la lista de AÑADIDOS, quitar lo que no se quiera y aprobarla: `estado: aprobada` y la fecha en `aprobacion:` (lo comprueba `python3 tools/comprobar_ficha.py`).

**Proceso:**
1. Leer las fichas en el orden del recorrido (`inicio`, `fuera-de-blackwood`, `valla-rota`, `valla-dibujo`, `campo-abierto`, `campo-cheshire`, `campo-dibujo-dado`/`negado`, `mirador`, `papeles*`, `lago*`, `fachada`, `cuenta-*`, `ataque`, `huida-cheshire`, `persecucion-*`, `mansion`, `epilogo`); las de datos y sin texto (`caminos-*`, `estado-inicial`, `mover`, `pullita`, `pullitas`, `llegada`, `codigo-erroneo`, `recapitulacion`, `charla*`) son rápidas. `python3 tools/revisar_texto.py <ficha>` ya no da los avisos falsos de `[Mujer]` ni de las formas de la plantilla (T-185).
2. Cambiar `estado:` a `aprobada` y poner `aprobacion: AAAA-MM-DD`. Comprobar: `python3 tools/comprobar_ficha.py diseno` y `tools/comprobar_flujo.sh`.
3. Con todo aprobado: `python3 tools/preparar_implementacion.py 4` y abrir `Rol: implementacion. Tarea: cap. 4`.

**Dónde se quedó:**
- **Cap. 4:** las 44 fichas en `enriquecida`. Canon y diseño al día con lo decidido el 2026-12-20: el enfermero del mirador es EXT-08 (`bible/lugares/exterior.md`, T-184); la persecución, en D4-27 (T-183).
- **Verdad:** `tools/test_verdad.py` juega ya los fragmentos reales de `shared/verdad/` (T-177); un fragmento nuevo se prueba solo (si su reacción usa una temporal, añadir su caso en `REACCIONES`; `docs/VERDAD.md` §4).
- **Abiertas:** T-038 (reparto de la Verdad en los caps. 5-7, con su diseño) y T-186 (diseño del cap. 4: DUDA-7 a DUDA-9 ya resueltas en el canon).
- **Ramas:** `capitulo-4` subida y por delante de `integration` (fusión con aprobación del autor). `master` = `integration` de antes del 2026-12-18. Ramas fusionadas que siguen en GitHub y hay que borrar a mano (el proxy rechaza el borrado): `regla-preparacion`, `borrador-fragmento-2`, `borrador-f2-reaccion`, `cierre-fragmento-2`, `cierre-sesion-f2`, `verdad-f2-canon`, `verdad-f2-fichas`, `verdad-f2-narracion`, `verdad-f2-enriquecida`, `verdad-f2-aprobada`, `verdad-f2-implementacion`, `verdad-f2-temporal`, `web-ch3-prompts` y `web-ch2-marta-cutout`.
- **PR:** ninguna abierta.

| id | rol responsable | tarea | bloquea a | estado |
|---|---|---|---|---|
| T-038 | diseno-capitulos | Verdad en fragmentos desde el cap. 4 (M-11 y su tabla; P-002; P-11 = 6). **Cap. 4 hecho** (D4-17 a D4-20: un solo soporte, excepción del autor). Queda el reparto de los caps. 5-7: cada uno con al menos un soporte más de los fragmentos que reparte, compensar a quien sale del cap. 4 con 0 o 1, y el 6 legible en el cap. 7 para quien llegue con 5; el diseño lo demuestra con una tabla de recorridos. Se hace con el diseño de cada capítulo | — | abierta |
| T-186 | diseno-capitulos | `diseno/cap4/diseno.md`: la cabecera y «Decisiones pendientes» siguen dando por abiertas DUDA-7 (M-09, empatía: ya en M-09), DUDA-8 (paso muy grave −20: ya en M-08) y DUDA-9 (el exterior: ya en `bible/lugares/exterior.md`), todas resueltas en T-178. Tacharlas como DUDA-1 a DUDA-6, con su referencia, y quitar de DUDA-8 que bloquea la implementación de `Campo Dibujo Negado` | — | abierta |
