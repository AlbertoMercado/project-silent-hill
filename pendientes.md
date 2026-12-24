# Pendientes entre roles

Tareas que pasan de un rol a otro. Reglas en `docs/ROLES.md`. Las dudas de canon (P-xx) viven en `bible/pendientes.md`.

Estados: `abierta` · `en curso` · `bloqueada` · `hecha`. Quien detecta algo fuera de su rol **lo añade aquí**; cada rol solo cierra las suyas. Cada tarea en una o dos frases; el detalle, en el diseño, la ficha o `docs/informes/`. Las tareas hechas están en `pendientes-archivo.md` (`python3 tools/pendientes.py --archivar` al cerrar la sesión).

## Siguiente sesión

_Actualizado: 2026-12-24, tras pasar al canon lo acordado del cap. 5 (T-207, rama `capitulo-5`)._

**Abre con:** `Rol: diseno-capitulos. Tarea: T-038`: cerrar el mapa de la mansión, terminar el borrador del cap. 5 y pasar al diseño. El autor está terminando el croquis.

**Qué es:** el cap. 5, «Secretos Ocultos»: la mansión y Valerie. La trama está en `diseno/_borrador-cap5.md`, de la llegada al epílogo. Los hechos aceptados ya están en `bible/` (T-207); la trama la fija el diseño.

**Proceso:**
1. Leer `docs/ROLES.md`, `prompts/roles/diseno-capitulos.md`, `diseno/_borrador-cap5.md` entero, `diseno/_borrador-estructura-caps4-7.md` y `diseno/cap4/diseno.md` como modelo.
2. **El mapa** (apartado 5). Pregunta sin contestar al autor: ¿trae él el croquis o propone la IA un mapa para que lo corrija? El esquema que hay es anterior a esta sesión. El nuevo tiene que cumplir:
   - una puerta doble a la izquierda, otra a la derecha y la primera planta por la gran escalera (D5-az);
   - las tres zonas, unidas también por el pasillo del servicio, con **escalera de servicio** a la primera planta (D5-bi). Revisar si el despacho sigue perdiéndose con el hall bloqueado;
   - qué salas dan al hall: en ellas se leen los ruidos de la mujer (D5-bi).
3. Repasar con él los puntos en PROPUESTA o DUDA. Los que más pesan: si la discusión exige haber hablado con Justin (D5-ab); si la mujer se va del hall con «Medianoche»; si Justin llama «Cheshire» a la chica (D5-ao); si Samantha le dice «¿Justin?» (D5-am); si el trato se acepta bajando al sótano (D5-bc). Menores: D5-aw, D5-bb y D5-bd.
4. Con el canon ya al día (T-207), preguntar al autor P-17 (`bible/pendientes.md`; las escribe diseno-narrativo). Después, `diseno/cap5/esquema-autor.md` (los mensajes literales del borrador), `diseno/cap5/diseno.md` y los esqueletos de ficha.
5. Comprobaciones: `tools/comprobar_flujo.sh`; en el diseño, tabla de recorridos de la cordura, la Verdad y la afinidad aliada (T-038).

**Dónde se quedó:**
- **Acordado en esta sesión** (mensajes 34 a 46): la escena de inicio en el hall y su orden; el cuadro de la familia y la escalera de la torre detrás; Valerie golpea la pared; el primer encuentro con ella y cómo se sabe su nombre; la puerta del hall (aviso y luego ataque), el ataque y los ruidos en las salas contiguas; el «casoplón» es un homenaje que no se quita ni se carga más (D5-bg).
- **Acordado antes:** la torre (se visita: responde a T-204, que se cierra con el diseño), el puzle del sótano, las 4 fases del monstruo y sus lugares, los 3 finales, las 2 salidas, el epílogo y las reglas para tratar el sexo (apartado 4, de obligado cumplimiento).
- **La Verdad cambió (ya en `bible/`, M-11 y SAM-15):** fragmentos 3 y 5, diario de Justin; 4, diario sin firma; 6, Hartmann. Siguen siendo 6: la IA lo entendió así y el autor no lo ha corregido. Se quita el corte que Samantha le hacía a Justin.
- **Cap. 6:** apunte de la nota del vestuario en `diseno/_borrador-estructura-caps4-7.md`.
- **Hartmann:** no sale en el cap. 5 por ahora (D5-ae).
- **Ramas:** `capitulo-5` sale de `integration` (cap. 4 aprobado) y está subida, sin fusionar. **PR:** ninguna abierta.
- **Arte del cap. 4:** idea sin empezar, el lago con el reflejo (`_frag/cap4/lago/reflejo`). **Web:** el cap. 4 está como borrador (`draft`) en `web/series.json` (Jorge).

| id | rol responsable | tarea | bloquea a | estado |
|---|---|---|---|---|
| T-038 | diseno-capitulos | Verdad en fragmentos desde el cap. 4 (M-11 y su tabla; P-002; P-11 = 6). **Cap. 4 hecho** (D4-17 a D4-20: un solo soporte, excepción del autor). Queda el reparto de los caps. 5-7: cada uno con al menos un soporte más de los fragmentos que reparte, compensar a quien sale del cap. 4 con 0 o 1, y el 6 legible en el cap. 7 para quien llegue con 5; el diseño lo demuestra con una tabla de recorridos. Se hace con el diseño de cada capítulo | — | abierta |
| T-204 | diseno-capitulos | Al diseñar el cap. 5, decidir si la torre de la mansión (EXT-09, visible en el póster y en el avance) se visita o queda cerrada: quien la vea querrá subir. El interior no está fijado en la biblia | — | abierta |
| T-208 | diseno-capitulos | Ampliar el aviso de contenido (`diseno/comun/aviso-contenido.md`, común a todos los capítulos) para nombrar el contenido sexual del cap. 5. **Ficha reabierta (2026-12-24)**, en `esqueleto`. Faltan dos decisiones del autor: si se recomienda una edad (DUDA-8) y cómo se nombra el tema (DUDA-9). Antes de publicar el cap. 5 | — | abierta |
| T-209 | arquitectura | `docs/roles.json` y el mapa de carpetas de `docs/ROLES.md` no dicen de quién son los borradores de brainstorming (`diseno/_borrador-*.md`), y `tools/comprobar_rol.py diseno-capitulos` los da como ajenos. Asignarlos (propuesta: `diseno-capitulos` y `diseno-narrativo`) | — | abierta |
| T-211 | preparacion-pasaje | Aviso de contenido: cambiar «Narración» en `diseno/comun/aviso-contenido.md` con lo que decida el autor en T-208. Después, los pasos de siempre (generacion-pasaje, aprobación del autor, implementacion en `shared/aviso/aviso.twee`). Al implementarlo hay que regrabar los dorados de todos los capítulos, porque todos empiezan por el aviso, y recompilar los HTML | T-208 | abierta |
| T-212 | arquitectura | Aviso de contenido: quien pulsó «no volver a mostrar este aviso» en los caps. 1 a 4 no verá el tema nuevo, porque la preferencia (`project-silent-hill/aviso-oculto`, `shared/logic/aviso.twee`, T-074) no sabe que el texto cambió. Hacer que vuelva a salir una vez cuando cambien los temas (propuesta: un número de versión en la preferencia), con su caso en `tools/test_aviso.py` y `docs/JUEGO.md` §6. A la vez que T-211 | — | abierta |
| T-213 | autor | Avisar a Jorge antes de publicar el cap. 5: su web tiene un aviso propio (`web/game.json`, `title.warning`: «terror psicológico, violencia, sangre y temas de salud mental»), que no nombra la autolesión ni el contenido sexual. Lo cambia él (`web/` no se toca) | T-208 | abierta |
