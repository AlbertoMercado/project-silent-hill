# Pendientes entre roles

Tareas que pasan de un rol a otro. Reglas en `docs/ROLES.md`. Las dudas de canon (P-xx) viven en `bible/pendientes.md`.

Estados: `abierta` · `en curso` · `bloqueada` · `hecha`. Quien detecta algo fuera de su rol **lo añade aquí**; cada rol solo cierra las suyas. Cada tarea en una o dos frases; el detalle, en el diseño, la ficha o `docs/informes/`. Las tareas hechas están en `pendientes-archivo.md` (`python3 tools/pendientes.py --archivar` al cerrar la sesión).

## Siguiente sesión

_Actualizado: 2026-12-25, al cerrar la sesión del canon del cap. 5 (T-207), el aviso de contenido (T-208, T-211 a T-213) y el arranque del fragmento 3 (T-214). Rama `capitulo-5`._

**Abre con:** `Rol: diseno-capitulos. Tarea: T-038` si el autor trae ya el croquis de la mansión. Sin croquis: el fragmento 4 de la Verdad, el diario sin firma (aún sin tarea: abrirla al empezar), con el mismo proceso que el 3 (T-214 a T-221): borrador con el texto literal del autor, esqueletos, `narración`, enriquecida, aprobación e implementación.

**Fragmento 3 (el diario de Justin):** implementado. Falta su soporte, en el diseño del cap. 5: el cierre define `_cheshire` y `_charlas_dibujo` (`docs/VERDAD.md` §2) y el soporte no dice de quién es el diario.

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
| T-219 | diseno-narrativo | `bible/estilo.md`: anotar que sobre el papel de la Verdad (`.pagina-libro`) la etiqueta de Justin va en `#8a5018`, como el ocre de Samantha (`#c0803a` no se lee bien) | — | abierta |
| T-222 | implementacion | Fragmento 3: quitar la firma de la hoja 3 y poner el nombre en la reacción, al cerrar el diario (F3-13, `diseno/verdad/_borrador-fragmento-3.md`), en las fichas y en `shared/verdad/fragmento-3.twee`. Espera la aprobación del autor al texto propuesto | — | abierta |
