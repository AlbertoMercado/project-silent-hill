# Pendientes entre roles

Tareas que pasan de un rol a otro. Reglas en `docs/ROLES.md`. Las dudas de canon (P-xx) viven en `bible/pendientes.md`.

Estados: `abierta` · `en curso` · `bloqueada` · `hecha`. Quien detecta algo fuera de su rol **lo añade aquí**; cada rol solo cierra las suyas. Cada tarea en una o dos frases; el detalle, en el diseño, la ficha o `docs/informes/`. Las tareas hechas están en `pendientes-archivo.md` (`python3 tools/pendientes.py --archivar` al cerrar la sesión).

## Siguiente sesión

_Actualizado: 2026-12-24, al cerrar la sesión del canon del cap. 5 (T-207), el aviso de contenido (T-208, T-211 a T-213) y el arranque del fragmento 3 (T-214). Rama `capitulo-5`._

**Abre con:** `Rol: diseno-capitulos. Tarea: T-214`. Si el autor trae ya el croquis de la mansión, `Rol: diseno-capitulos. Tarea: T-038` (`tools/pendientes.py` recomienda T-038, pero su mapa espera al croquis).

**Qué es T-214:** el fragmento 3 de la Verdad, el diario de Justin. No depende del croquis.

**Proceso de T-214:**
1. Leer `docs/ROLES.md`, `prompts/roles/diseno-capitulos.md`, `diseno/verdad/_borrador-fragmento-3.md` entero y, como modelo, `diseno/verdad/_borrador-fragmento-2.md` y las fichas del fragmento 2. Canon: M-11, SAM-15, JUS-02, JUS-04, CHE-01, CHE-02 y P-002 Parte 3.
2. Pedir al autor lo que falta: si valen las **tres hojas** (F3-1; se le preguntó y no contestó), F3-2 a F3-4 y **su texto**, hoja a hoja o seguido. Se guarda literal en el borrador.
3. Esqueletos de ficha (`fragmento-3-pagina-P.md`, `fragmento-3-reaccion.md`) y tareas para preparacion-pasaje, generacion-pasaje, el autor e implementacion, como T-170 a T-175. Si la reacción usa `_cheshire`, fila nueva en la tabla de `docs/VERDAD.md` (arquitectura).
4. Comprobaciones: `tools/comprobar_flujo.sh` y `python3 tools/comprobar_rol.py diseno-capitulos --contra <rama base>`.

**Proceso de T-038 (cap. 5, «Secretos Ocultos»), cuando haya croquis:**
1. Leer `diseno/_borrador-cap5.md` entero (la trama, de la llegada al epílogo; los hechos ya están en `bible/`), `diseno/_borrador-estructura-caps4-7.md` y `diseno/cap4/diseno.md` como modelo.
2. **El mapa** (apartado 5; el esquema que hay es antiguo). Tiene que cumplir:
   - una puerta doble a la izquierda, otra a la derecha y la primera planta por la gran escalera (D5-az);
   - las tres zonas, unidas también por el pasillo del servicio, con **escalera de servicio** a la primera planta (D5-bi). Revisar si el despacho sigue perdiéndose con el hall bloqueado;
   - qué salas dan al hall: en ellas se leen los ruidos de la mujer (D5-bi).
3. Repasar con él los puntos en PROPUESTA o DUDA. Los que más pesan: si la discusión exige haber hablado con Justin (D5-ab); si la mujer se va del hall con «Medianoche»; si Justin llama «Cheshire» a la chica (D5-ao); si Samantha le dice «¿Justin?» (D5-am); si el trato se acepta bajando al sótano (D5-bc). Menores: D5-aw, D5-bb, D5-bd, D5-al (cómo conoce Samantha el diario de Justin) y P-17 (`bible/pendientes.md`).
4. `diseno/cap5/esquema-autor.md` (los mensajes literales del borrador), `diseno/cap5/diseno.md` y los esqueletos de ficha, con la tabla de recorridos de la cordura, la Verdad y la afinidad aliada.

**Dónde se quedó:**
- **Aviso de contenido:** hecho en `capitulo-5`; se publica con el cap. 5, no antes (autor). Hasta entonces, `integration` y `master` siguen con el anterior.
- **Publicar el cap. 4 el 1 de enero de 2027:** el despliegue se lanza a mano desde `master` (Actions → deploy → `producción = true`), con la vista previa antes. `master` ya tiene el cap. 4 completo. Hasta enero el repo es público; después el autor lo vuelve a poner privado.
- **Regla aprendida (T-211):** una ficha no salta estados en una misma subida. De `preparada` a `implementada` de golpe, la CI falla en `comprobar_ficha.py --contra-git`, que en local solo se ejecuta con la variable puesta: `BASE=origin/<rama> tools/comprobar_flujo.sh` antes de subir.
- **Regrabar los dorados de los caps. 3 y 4** pasa de 10 minutos: lanzarlo en segundo plano, los dos a la vez.
- **Cap. 5, acordado:** la escena de inicio, el cuadro, el primer encuentro con Valerie, la puerta del hall y el ataque (mensajes 34 a 46); el «casoplón» es un homenaje que no se quita ni se carga más (D5-bg). Justin es un recuerdo y su cuaderno (mensajes 47 a 50; JUS-07, JUS-08).
- **Acordado antes:** la torre (se visita: responde a T-204, que se cierra con el diseño), el puzle del sótano, las 4 fases del monstruo y sus lugares, los 3 finales, las 2 salidas, el epílogo y las reglas para tratar el sexo (apartado 4, de obligado cumplimiento).
- **La Verdad cambió (ya en `bible/`, M-11 y SAM-15):** fragmentos 3 y 5, diario de Justin; 4, diario sin firma; 6, Hartmann. Siguen siendo 6. Samantha ya no le hace ningún corte a Justin; el suyo fue el único y sin intención (JUS-05).
- **Cap. 6:** apunte de la nota del vestuario en `diseno/_borrador-estructura-caps4-7.md`.
- **Hartmann:** no sale en el cap. 5 por ahora (D5-ae).
- **Ramas:** `capitulo-5` sale de `integration` (cap. 4 aprobado) y está subida. **No se fusiona en `integration` hasta que esté el cap. 5** (autor, 2026-12-24). **PR:** ninguna abierta.
- **Arte del cap. 4:** idea sin empezar, el lago con el reflejo (`_frag/cap4/lago/reflejo`). **Web:** el cap. 4 está como borrador (`draft`) en `web/series.json` (Jorge).

| id | rol responsable | tarea | bloquea a | estado |
|---|---|---|---|---|
| T-038 | diseno-capitulos | Verdad en fragmentos desde el cap. 4 (M-11 y su tabla; P-002; P-11 = 6). **Cap. 4 hecho** (D4-17 a D4-20: un solo soporte, excepción del autor). Queda el reparto de los caps. 5-7: cada uno con al menos un soporte más de los fragmentos que reparte, compensar a quien sale del cap. 4 con 0 o 1, y el 6 legible en el cap. 7 para quien llegue con 5; el diseño lo demuestra con una tabla de recorridos. Se hace con el diseño de cada capítulo | — | abierta |
| T-204 | diseno-capitulos | Al diseñar el cap. 5, decidir si la torre de la mansión (EXT-09, visible en el póster y en el avance) se visita o queda cerrada: quien la vea querrá subir. El interior no está fijado en la biblia | — | abierta |
| T-209 | arquitectura | `docs/roles.json` y el mapa de carpetas de `docs/ROLES.md` no dicen de quién son los borradores de brainstorming (`diseno/_borrador-*.md`), y `tools/comprobar_rol.py diseno-capitulos` los da como ajenos. Asignarlos (propuesta: `diseno-capitulos` y `diseno-narrativo`) | — | abierta |
| T-214 | diseno-capitulos | Fragmento 3 de la Verdad, el diario de Justin: brainstorming con el autor en `diseno/verdad/_borrador-fragmento-3.md` (estructura, voz, reacción y su texto) y, con eso, los esqueletos de ficha (`diseno/verdad/fragmento-3-pagina-P.md` y `fragmento-3-reaccion.md`). Después, los pasos de siempre, como el fragmento 2 (T-170 a T-175) | — | abierta |
