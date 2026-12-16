# Pendientes entre roles

Tareas que pasan de un rol a otro. Reglas en `docs/ROLES.md`. Las dudas de canon (P-xx) viven en `bible/pendientes.md`.

Estados: `abierta` · `en curso` · `bloqueada` · `hecha`. Quien detecta algo fuera de su rol **lo añade aquí**; cada rol solo cierra las suyas. Cada tarea en una o dos frases; el detalle, en el diseño, la ficha o `docs/informes/`. Las tareas hechas están en `pendientes-archivo.md` (`python3 tools/pendientes.py --archivar` al cerrar la sesión).

## Siguiente sesión

_Actualizado: 2026-12-16, al cerrar la sesión larga del código entre capítulos: brainstorming de los caps. 4-7 (borrador) y T-156 a T-161 (P-003 integrada; el cap. 3 genera `PALABRA_REGISTRO_C_A`). Todo en `integration` y en `master` (`61f0c5a`)._

**Aviso (2026-12-16, rama `brainstorm-caps4-7`):** no publicar el cap. 3 (T-144) sin la posición 15 del registro (T-163 a T-166): el cap. 4 la necesita. El esquema del cap. 4 avanza en el borrador, «Ubicaciones y escenas».

**Abre con:** `Rol: autor. Tarea: T-162` (avisar a Jorge) y T-144 (pasar a producción la vista previa nueva). Después, `Rol: autor. Tarea: T-078` (esquema del cap. 4), que es lo que recomienda `python3 tools/pendientes.py` entre las tareas con rol.

**Qué es:**
- **T-162 y T-144:** publicar el cap. 3 con el código nuevo. `master` ya lo lleva, y el lector de Jorge publica `master`: el aviso va primero.
- **T-078:** el esquema del cap. 4. Su base es `diseno/_borrador-estructura-caps4-7.md` (borrador, no canon), que ya trae decidido:
  - la isla, con el punto de partida según la salida del cap. 3;
  - el dibujo (−20 si se niega, +10 si se da);
  - la sombra (la mujer de la planta 3), con su cuenta atrás desde la mansión, el ataque (−1) y la persecución;
  - el lago (+1, una vez por visita);
  - Cheshire como guía «deprisa»;
  - los finales con la puerta de Hartmann.

**Proceso:**
1. **T-162:** mandar a Jorge el mensaje que está en la tarea (`docs/FLUJO-DE-TRABAJO.md` §F).
2. **T-144:** revisar la vista previa (https://6b22e5fb490eb933a1635c2f--the-samantha-sh-project.netlify.app). Comprobar que el epílogo del cap. 3 enseña un código del tipo `MARKS_JXXRCKVMDHDMRRH_2_SNOW`. Publicar con Netlify *Publish deploy* o con Actions → `deploy` y «producción».
3. **T-078:** el autor responde las DUDAS del borrador:
   - si en la isla hay lugares de su infancia;
   - la hora y el clima;
   - si se ve Blackwood;
   - las zonas;
   - dónde van el dibujo y los soportes de la Verdad (F2, y F1 para quien no lo leyó).

   Se guarda literal en `diseno/cap4/esquema-autor.md` y diseno-capitulos lo convierte en diseño (T-038, T-040, T-076). Al diseñar, cada decisión se clasifica para el registro: no viaja, va al registro o ya está en la afinidad o la cordura (`bible/decisiones.md`, «Reglas del registro» 6 y 7). El registro del cap. 3 queda **congelado** en cuanto se publique el cap. 4.
4. **Comprobaciones:** las de `AGENTS.md`. Si se toca el código: `python3 tools/test_codigo.py`.

**Dónde se quedó:**
- **Ramas:** `integration` = `master` = `61f0c5a`. `publicar-cap3` ya está mergeada, y de `brainstorm-estructura` solo queda la copia remota. GitHub no deja borrarlas desde la sesión: las borra el autor con `git push origin --delete publicar-cap3 brainstorm-estructura`.
- **Producción en Netlify:** sin tocar.
- **Borrador de los caps. 4-7:** quedan sin decidir el enlace del 5 al 6, los secretos de Valerie y Derek y la mecánica de la sombra en los caps. 5-7.

| id | rol responsable | tarea | bloquea a | estado |
|---|---|---|---|---|
| T-038 | diseno-capitulos | Verdad en fragmentos desde el cap. 4 (`bible/propuestas/P-002-la-verdad.md`; M-11 con su tabla; P-11 = 6, orden y forma fijos: F1, F2 y F6 expediente de Hartmann; F3-F5 diario de Samantha). **Mínimo comprobable:** cada capítulo desde el 4 tiene al menos un soporte de verdad más de los fragmentos que espera repartir, y **el último capítulo con soportes permite leer el fragmento 6 a quien llegue con 5** (y, si cabe, ponerse al día a quien llegue con menos). El diseño lo demuestra con una tabla de recorridos (fragmentos al entrar → soportes disponibles). **El fragmento 6 cerca del final:** lleva el porqué de Cheshire y la premisa de la confrontación. Ningún texto dice que Cheshire es Samantha; el fragmento 3 completa las pistas (CHE-09). Reglas de forma por fragmento en M-11 (sin diagnósticos, nunca el cómo del daño; el 6 solo con lo que Hartmann vio y el atestado; el «gracias…» en ningún documento). Del cap. 3 se llega con 0 o 1 fragmento; si el primer soporte del cap. 4 muestra el fragmento 1, lleva con él la reacción de los brazos y las cicatrices (`diseno/cap3/diseno.md` V-4, SAM-14). En el capítulo final, la última sesión con Hartmann (admitir o negar la Verdad, solo con 6) y la confrontación con el tramo fijado al entrar (M-09) **Excepción del cap. 4 (autor, 2026-12-16):** el exterior tiene **un solo** soporte (papeles tirados: F1 como expediente o F2 como grabación, T-167); la mansión y el instituto tendrán más y compensan a quien llegue con 0. **Despriorizada (autor, 2026-12-02):** no se diseña sin la estructura del cap. 4 (T-078). Falta además saber cuántos capítulos tiene el juego, que no está en `bible/`. | — | bloqueada (T-078) |
| T-040 | diseno-capitulos | Cap. 4, siembra de H-16 (`bible/hilos.md`; CHE-15; idea del autor, 2026-11-16, P-002): si Samantha lleva el dibujo felino (D-22, eslabón `dibujo`), Cheshire exige que se lo dé y se enfada si se niega (afinidad −); si se lo da (afinidad +), lo mira un momento y se gira para que no la vea, y Samantha, extrañada, se asoma y la ve abrazar el dibujo con los ojos cerrados. No se explica nada. Si se lo da, el dibujo sale del inventario; su posible regreso en el final aliado queda abierto (P-002, N1) **Despriorizada (autor, 2026-12-02):** espera a la estructura del cap. 4 (T-078). | — | bloqueada (T-078) |
| T-076 | diseno-capitulos | Con el diseño del cap. 4: ficha común `diseno/comun/codigo-reaccion-incompleto.md` (`_frag/codigo/reaccion/incompleto`, faltan partes; por ejemplo, un código antiguo del cap. 2 solo), con los tres niveles de D-32 y las mismas reglas que las otras cinco (T-054), y la ficha del añadido del cap. 4 por posición (`_frag/cap4/codigo/erroneo`, dice qué parte falla con `$codigo's erroneos` y `orden`). Hasta que exista `incompleto`, el cap. 4 mostraría «ERROR DE MONTAJE» con ese resultado. No bloquea T-055, que solo necesita las cinco del cap. 3 **Espera (autor, 2026-12-02)** a la estructura del cap. 4 (T-078). | — | bloqueada (T-078) |
| T-078 | autor | Estructura de la historia del cap. 4, al menos formal: un esquema como `diseno/cap3/esquema-autor.md` (qué ocurre, en qué orden, lugares y personajes, y las decisiones principales). **Requisito para diseñar el cap. 4** (decidido por el autor, 2026-12-02): sin él, diseno-capitulos no empieza T-038, T-040 ni T-076. Cuando llegue, se guarda literal en `diseno/cap4/esquema-autor.md` y se abre la tarea de diseño del cap. 4 | T-038, T-040, T-076 | abierta |
| T-144 | autor | Revisar la vista previa de T-138 a T-143 (https://6b21462b44649076a209005e--the-samantha-sh-project.netlify.app; **la última, con el código nuevo del cap. 3 (2026-12-16, desde `integration` = `master`):** https://6b22e5fb490eb933a1635c2f--the-samantha-sh-project.netlify.app) y, si vale, pasarla a producción; avisar a Jorge de que el acertijo va en un papel dentro de `Biblioteca Pasillos` (D-47; su lector solo trata como documento pasajes enteros); y decir si alguna pausa del cap. 3 que la maquetación pegó a la narración («Clac.» en la puerta principal, «Samantha no se mueve.» en el Game Over) debe quedarse como excepción | — | abierta |
| T-162 | autor | Avisar a Jorge (`docs/FLUJO-DE-TRABAJO.md` §F) de que el código de salida del cap. 3 cambia de formato: de `KNIFE_MARKS_2_SNOW` (la cadena) a `PALABRA_REGISTRO_C_A`, por ejemplo `MARKS_JXXRCKVMDHDMRRH_2_SNOW` (P-003, T-158, T-159). El `carry` de `web/series.json` (`codigo_final` → `codigo_capitulo_anterior`) no cambia; el código es más largo y lleva un registro de consonantes. **Urgente:** `master` ya lleva el cambio (merge del 2026-12-16), y el lector de Jorge publica `master`. Mensaje preparado: «Antes de publicar el cap. 3 hemos cambiado el formato del código de salida: ya no es la cadena `KNIFE_MARKS_2_SNOW`, sino `PALABRA_REGISTRO_C_A` (p. ej. `MARKS_JXXRCKVMDHDMRRH_2_SNOW`). El `carry` de `web/series.json` no cambia; solo es un código más largo. Detalle en `docs/CODIGO-ENCADENADO.md`. Es tu propuesta del resumen del estado, en versión registro» | — | abierta |
| T-163 | diseno-capitulos | Registro del cap. 3, **posición 15**: escalera (`sin_visitar`, `visitada`; clave `c3's escalera`, que ya existe). La necesita el cap. 4: Cheshire espera en la valla rota a quien salió por la puerta solo si en el cap. 3 le enseñó el patio (borrador de los caps. 4-7, «Ubicaciones y escenas», autor 2026-12-16). Hoy solo se deduce con la salida por el patio o con `cheshire_hall` = `esperando`. Añadirla a D-25 (tabla de posiciones) y a las tablas del `Epílogo` en `diseno/cap3/diseno.md`. **Antes de T-144**: si el cap. 3 se publica sin ella, esos códigos la leen como `desconocido` | T-164, T-165, T-166, T-144 | abierta |
| T-164 | diseno-narrativo | Canon tras T-163: en `bible/decisiones.md`, «PALABRA y registro del cap. 3», la posición 15 (escalera: sin_visitar, visitada) y su valor `desconocido` para los códigos que no la traen | T-144 | abierta |
| T-165 | arquitectura | Posición 15 del registro (T-163): `_datos/codigo/comun`, generar y leer en `shared/logic/codigo*.twee`, `docs/CODIGO-ENCADENADO.md` y `tools/test_codigo.py` | T-166, T-144 | abierta |
| T-166 | implementacion | Cap. 3, posición 15 (T-163, T-165): el `Epílogo` pasa `escalera` a `_frag/codigo/generar`; regrabar recorridos (`tools/test_recorridos.py 3 --actualizar`) | T-144 | abierta |
| T-167 | diseno-narrativo | M-11, cambio menor (autor, 2026-12-16): el fragmento 2 es una **grabación** de Hartmann de una sesión con Samantha, no un expediente. El contenido no cambia; se ve igual, con estilo de hoja, como transcripción, y el texto deja claro que Samantha escucha una cinta. En el cap. 4 sale de una especie de grabadora entre papeles tirados (borrador de los caps. 4-7) | T-038 | abierta |
