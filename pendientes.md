# Pendientes entre roles

Tareas que pasan de un rol a otro. Reglas en `docs/ROLES.md`. Las dudas de canon (P-xx) viven en `bible/pendientes.md`.

Estados: `abierta` · `en curso` · `bloqueada` · `hecha`. Quien detecta algo fuera de su rol **lo añade aquí**; cada rol solo cierra las suyas. Cada tarea en una o dos frases; el detalle, en el diseño, la ficha o `docs/informes/`. Las tareas hechas están en `pendientes-archivo.md` (`python3 tools/pendientes.py --archivar` al cerrar la sesión).

## Siguiente sesión

_Actualizado: 2026-12-17, al cerrar la sesión del fragmento 2 de la Verdad (T-144, T-167 y T-169 a T-176, con el rol de cada tarea a petición del autor)._

**Abre con:** `Rol: diseno-capitulos. Tarea: T-168` (recomendación de `tools/pendientes.py`).

**Qué es:** el diseño del cap. 4: `diseno/cap4/diseno.md` y los esqueletos de ficha, a partir de `diseno/cap4/esquema-autor.md` y del borrador de los caps. 4-7 («Cap. 4»). Incluye T-038 (soportes de la Verdad), T-040 (H-16) y T-076.

**Proceso:**
1. Leer `docs/ROLES.md`, `prompts/roles/diseno-capitulos.md`, el esquema, `diseno/_borrador-estructura-caps4-7.md` («Cap. 4», con sus riesgos para T-168), `diseno/cap3/diseno.md` como modelo y `docs/VERDAD.md`. Rama nueva desde `integration` (p. ej. `capitulo-4`).
2. **El soporte del exterior** (papeles tirados): con 0 fragmentos, el expediente (F1, con `_brazos`); con 1, la grabadora (F2). El pasaje de la grabadora narra que Samantha pulsa play; el lector muestra las dos hojas; el cierre define `_cheshire` (`"presente"` si Cheshire la acompaña) y muestra la reacción, que ya narra que la cinta se para (`docs/VERDAD.md` §2 y §5).
3. Tabla de afinidad, recorrido con aliada y la Verdad (T-038), qué pasa al registro del cap. 4. Comprobaciones de `AGENTS.md` (`comprobar_grafo.py 4`, `comprobar_ficha.py`, `comprobar_flujo.sh`).

**Dónde se quedó:**
- **Fragmento 2 de la Verdad, completo:** canon (P-002 Parte 2, M-11, SAM-17 Ward, CHE-12, HAR-09, excepción de EST-02 para las transcripciones), fichas en `implementada` y `shared/verdad/fragmento-2.twee`. Pasa a `verificada` cuando el autor lo juegue en el cap. 4. El borrador de la sesión, con el texto literal del autor, sigue en `diseno/verdad/_borrador-fragmento-2.md`.
- **Ramas:** `integration` = todo lo de la sesión, más este cierre si el autor lo aprueba. `master` no cambia. Ramas fusionadas que siguen en GitHub y hay que borrar a mano, porque el proxy rechaza el borrado (403): `borrador-fragmento-2`, `borrador-f2-reaccion`, `cierre-fragmento-2`, `verdad-f2-canon`, `verdad-f2-fichas`, `verdad-f2-narracion`, `verdad-f2-enriquecida`, `verdad-f2-aprobada`, `verdad-f2-implementacion` y `verdad-f2-temporal`.
- **Abierta para arquitectura:** T-177, la prueba en Chromium de los fragmentos reales.

| id | rol responsable | tarea | bloquea a | estado |
|---|---|---|---|---|
| T-038 | diseno-capitulos | Verdad en fragmentos desde el cap. 4 (M-11 y su tabla; P-002; P-11 = 6). **Cap. 4 hecho** (D4-17 a D4-20: un solo soporte, excepción del autor). Queda el reparto de los caps. 5-7: cada uno con al menos un soporte más de los fragmentos que reparte, compensar a quien sale del cap. 4 con 0 o 1, y el 6 legible en el cap. 7 para quien llegue con 5; el diseño lo demuestra con una tabla de recorridos. Se hace con el diseño de cada capítulo | — | abierta |
| T-040 | diseno-capitulos | Cap. 4, siembra de H-16: Cheshire exige el dibujo y, si se lo dan, lo abraza a escondidas. **Hecho (2026-12-17):** en el diseño del cap. 4 (D4-12) y en la ficha `diseno/cap4/fichas/campo-dibujo-dado.md`. | — | hecha |
| T-076 | diseno-capitulos | Ficha común `incompleto` y añadido del cap. 4 al código. **Hecho (2026-12-17):** `diseno/comun/codigo-reaccion-incompleto.md` y `diseno/cap4/fichas/codigo-erroneo.md` (D4-31), en `esqueleto`. | — | hecha |
| T-168 | diseno-capitulos | Diseño del cap. 4 (`diseno/cap4/diseno.md` y esqueletos de ficha) a partir de `diseno/cap4/esquema-autor.md` y del borrador de los caps. 4-7 («Cap. 4»: ubicaciones, mapa, dibujo, charlas, pullitas, cuenta atrás, ataque y persecución). Incluye T-038 (un solo soporte en el exterior: excepción del autor), T-040 y T-076; la tabla de afinidad y la comprobación de que existe un recorrido con aliada y la Verdad; qué hace la valla con la escalera `desconocido` (registro, posición 15); qué pasa al registro del cap. 4 (regla «registrar de más»); y los cinco riesgos de «Riesgos para el diseño (T-168)» del borrador **Hecho (2026-12-17):** `diseno/cap4/diseno.md` (propuesta del rol, D4-01 a D4-33, con tabla de afinidad y recorrido aliada + Verdad) y 43 esqueletos en `diseno/cap4/fichas/`; falta la aprobación del autor (T-179). | T-038, T-179, T-180 | hecha |
| T-177 | arquitectura | `tools/test_verdad.py` solo juega fragmentos de prueba (`tests/verdad/`). Añadir una prueba que compile los fragmentos reales de `shared/verdad/` y compruebe en Chromium que no pintan `tw-error`, que los corchetes de las acotaciones se ven y que la reacción del 2 sale con `_cheshire` en `"presente"` y en `"ausente"` (en T-175 se hizo a mano con un arnés provisional) | — | abierta |
| T-178 | diseno-narrativo | Canon que pide el diseño del cap. 4 (`diseno/cap4/diseno.md`, DUDA-7 a DUDA-9): el paso «muy grave» (−20) en M-08, que solo usa el dibujo; el exterior como lugar nuevo en `bible/lugares/` (la isla, anochecer con niebla, mirador, lago con +1 de cordura, la mansión) y la sombra (la mujer de la planta 3 ataca, −1); y, si el autor lo acepta, el sentido de empatía de la afinidad en M-09 | T-180 | abierta |
| T-179 | autor | Diseño del cap. 4 (`diseno/cap4/diseno.md`): aprobar las decisiones (rol) que quedan (DUDA-4: D4-25, la fachada nunca dispara el ataque, y las técnicas) y dar las cuatro frases de Cheshire en el lago, una por tramo (DUDA-5). Título, código, palabras y lago en la persecución, ya decididos (2026-12-17) | T-180 | abierta |
| T-180 | arquitectura | Código del cap. 4 (D4-31 a D4-33 de `diseno/cap4/diseno.md`): posiciones 16-20 del registro, los valores nuevos del dibujo (dado, negado), la tabla de PALABRAS del cap. 4 (D4-33, ya elegidas) y las longitudes; la entrada al cap. 4 ya existe | — | abierta |
