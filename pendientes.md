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
| T-038 | diseno-capitulos | Verdad en fragmentos desde el cap. 4 (M-11 y su tabla; P-002; P-11 = 6; orden y forma fijos: F1 y F6 expediente de Hartmann, **F2 grabación**, F3-F5 diario). **Mínimo comprobable:** cada capítulo desde el 4 tiene un soporte más de los fragmentos que espera repartir, y el último con soportes deja leer el 6 a quien llegue con 5; el diseño lo demuestra con una tabla de recorridos (fragmentos al entrar → soportes). El 6, cerca del final. **Todo soporte que pueda mostrar el F2 es una grabadora**: su pasaje narra que Samantha pulsa play y su cierre define `_cheshire` para la reacción (T-170). Si el primer soporte del cap. 4 muestra el F1, lleva su reacción (V-4, `_brazos`). Del cap. 3 se llega con 0 o 1. **Excepción del cap. 4 (autor, 2026-12-16):** un solo soporte en el exterior; la mansión y el instituto compensan. Se hace con T-168. | — | abierta |
| T-040 | diseno-capitulos | Cap. 4, siembra de H-16 (`bible/hilos.md`; CHE-15; idea del autor, 2026-11-16, P-002): si Samantha lleva el dibujo felino (D-22, eslabón `dibujo`), Cheshire exige que se lo dé y se enfada si se niega (afinidad −); si se lo da (afinidad +), lo mira un momento y se gira para que no la vea, y Samantha, extrañada, se asoma y la ve abrazar el dibujo con los ojos cerrados. No se explica nada. Si se lo da, el dibujo sale del inventario; su posible regreso en el final aliado queda abierto (P-002, N1) **Despriorizada (autor, 2026-12-02):** espera a la estructura del cap. 4 (T-078). | — | abierta |
| T-076 | diseno-capitulos | Con el diseño del cap. 4: ficha común `diseno/comun/codigo-reaccion-incompleto.md` (`_frag/codigo/reaccion/incompleto`, faltan partes; por ejemplo, un código antiguo del cap. 2 solo), con los tres niveles de D-32 y las mismas reglas que las otras cinco (T-054), y la ficha del añadido del cap. 4 por posición (`_frag/cap4/codigo/erroneo`, dice qué parte falla con `$codigo's erroneos` y `orden`). Hasta que exista `incompleto`, el cap. 4 mostraría «ERROR DE MONTAJE» con ese resultado. No bloquea T-055, que solo necesita las cinco del cap. 3 **Espera (autor, 2026-12-02)** a la estructura del cap. 4 (T-078). | — | abierta |
| T-168 | diseno-capitulos | Diseño del cap. 4 (`diseno/cap4/diseno.md` y esqueletos de ficha) a partir de `diseno/cap4/esquema-autor.md` y del borrador de los caps. 4-7 («Cap. 4»: ubicaciones, mapa, dibujo, charlas, pullitas, cuenta atrás, ataque y persecución). Incluye T-038 (un solo soporte en el exterior: excepción del autor), T-040 y T-076; la tabla de afinidad y la comprobación de que existe un recorrido con aliada y la Verdad; qué hace la valla con la escalera `desconocido` (registro, posición 15); qué pasa al registro del cap. 4 (regla «registrar de más»); y los cinco riesgos de «Riesgos para el diseño (T-168)» del borrador | T-038, T-040, T-076 | abierta |
| T-177 | arquitectura | `tools/test_verdad.py` solo juega fragmentos de prueba (`tests/verdad/`). Añadir una prueba que compile los fragmentos reales de `shared/verdad/` y compruebe en Chromium que no pintan `tw-error`, que los corchetes de las acotaciones se ven y que la reacción del 2 sale con `_cheshire` en `"presente"` y en `"ausente"` (en T-175 se hizo a mano con un arnés provisional) | — | abierta |
