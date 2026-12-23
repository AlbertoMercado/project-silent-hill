# Pendientes entre roles

Tareas que pasan de un rol a otro. Reglas en `docs/ROLES.md`. Las dudas de canon (P-xx) viven en `bible/pendientes.md`.

Estados: `abierta` · `en curso` · `bloqueada` · `hecha`. Quien detecta algo fuera de su rol **lo añade aquí**; cada rol solo cierra las suyas. Cada tarea en una o dos frases; el detalle, en el diseño, la ficha o `docs/informes/`. Las tareas hechas están en `pendientes-archivo.md` (`python3 tools/pendientes.py --archivar` al cerrar la sesión).

## Siguiente sesión

_Actualizado: 2026-12-23, al cerrar el brainstorming del cap. 5 con el autor (rama `capitulo-5`)._

**Abre con:** `Rol: diseno-capitulos. Tarea: T-038`: con el croquis de la mansión, terminar el borrador del cap. 5 y pasar al diseño. Si el autor aún no tiene el croquis, `Rol: diseno-narrativo. Tarea: T-207` (canon), que no depende de él.

**Qué es:** el cap. 5, «Secretos Ocultos»: la mansión y Valerie. La trama está completa en `diseno/_borrador-cap5.md`, de la llegada al epílogo; no es canon todavía.

**Proceso:**
1. Leer `docs/ROLES.md`, `prompts/roles/diseno-capitulos.md`, `diseno/_borrador-cap5.md` entero, `diseno/_borrador-estructura-caps4-7.md` y `diseno/cap4/diseno.md` como modelo.
2. Pedir al autor el croquis y rehacer con él «Mapa de la mansión» (apartado 5). El borrador marca qué salas tienen ya función.
3. Repasar con él los puntos en PROPUESTA o DUDA. Los que más pesan: cómo se presenta Valerie a quien no mire el cuadro (D5-bc) y si el cuadro cuenta como descubrimiento (D5-bf); por qué da el golpe Valerie (D5-ax) y los ajustes de la escena de inicio (D5-av, D5-aw, D5-bb, D5-bd, D5-be); si la discusión exige haber hablado con Justin (D5-ab); si la mujer se va del hall con «Medianoche»; si Justin llama «Cheshire» a la chica (D5-ao); si Samantha le dice «¿Justin?» (D5-am).
4. Antes del diseño, T-207: el canon tiene que recoger lo aceptado. Después, `diseno/cap5/esquema-autor.md` (los mensajes literales del borrador), `diseno/cap5/diseno.md` y los esqueletos de ficha.
5. Comprobaciones: `tools/comprobar_flujo.sh`; en el diseño, tabla de recorridos de la cordura, la Verdad y la afinidad aliada (T-038).

**Dónde se quedó:**
- **Acordado:** la torre (se visita: responde a T-204, que se cierra con el diseño), el puzle del sótano, las 4 fases del monstruo y sus lugares, los 3 finales, las 2 salidas, el epílogo y las reglas para tratar el sexo (apartado 4, de obligado cumplimiento).
- **La Verdad cambia (sin tocar `bible/` aún):** fragmentos 3 y 5, diario de Justin; 4, diario sin firma; 6, Hartmann. Siguen siendo 6: la IA lo entendió así y el autor no lo ha corregido. Se quita el corte que Samantha le hacía a Justin.
- **Cap. 6:** apunte de la nota del vestuario en `diseno/_borrador-estructura-caps4-7.md`.
- **Hartmann:** no sale en el cap. 5 por ahora (D5-ae).
- **Ramas:** `capitulo-5` sale de `integration` (cap. 4 aprobado) y está subida, sin fusionar. **PR:** ninguna abierta.
- **Arte del cap. 4:** idea sin empezar, el lago con el reflejo (`_frag/cap4/lago/reflejo`). **Web:** el cap. 4 está como borrador (`draft`) en `web/series.json` (Jorge).

| id | rol responsable | tarea | bloquea a | estado |
|---|---|---|---|---|
| T-038 | diseno-capitulos | Verdad en fragmentos desde el cap. 4 (M-11 y su tabla; P-002; P-11 = 6). **Cap. 4 hecho** (D4-17 a D4-20: un solo soporte, excepción del autor). Queda el reparto de los caps. 5-7: cada uno con al menos un soporte más de los fragmentos que reparte, compensar a quien sale del cap. 4 con 0 o 1, y el 6 legible en el cap. 7 para quien llegue con 5; el diseño lo demuestra con una tabla de recorridos. Se hace con el diseño de cada capítulo | — | abierta |
| T-204 | diseno-capitulos | Al diseñar el cap. 5, decidir si la torre de la mansión (EXT-09, visible en el póster y en el avance) se visita o queda cerrada: quien la vea querrá subir. El interior no está fijado en la biblia | — | abierta |
| T-207 | diseno-narrativo | Al cerrar el brainstorming del cap. 5 (`diseno/_borrador-cap5.md`), pasar a `bible/` lo aceptado: M-08, la afinidad también sube al ayudar a Valerie hasta el final (+10, tras el −5 de enfrentarse a Cheshire; apartado 7, D5-ag), y por qué Cheshire es reacia a ayudar; la historia de Valerie (apartado 2); el fragmento 3 pasa a ser el diario de Justin y el 4, un diario sin firma que termina con el regalo en la azotea; el nuevo contenido del 5 y el 6 (apartados 9 a 11, con los ids que cambian) | — | abierta |
| T-208 | diseno-capitulos | Ampliar el aviso de contenido (`diseno/comun/aviso-contenido.md`, común a todos los capítulos) para nombrar el contenido sexual del cap. 5, y preguntar al autor si se recomienda una edad (`diseno/_borrador-cap5.md`, apartado 4). Antes de publicar el cap. 5 | — | abierta |
