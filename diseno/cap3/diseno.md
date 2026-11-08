# Diseño del capítulo 3 — La Huida

> Rol: diseno-capitulos (T-002). Parte del esquema literal del autor, hoy en
> `diseno/cap3/fichas/_esquema-autor.md` (**ubicación provisional**, no es una ficha; su sitio definitivo es
> `diseno/cap3/esquema-autor.md` cuando se cierre T-021).
> El `.twee` de `Capitulo 3/deployment/` es material de partida, no contrato: el autor ha decidido
> rehacer el capítulo casi por completo. Las tablas «Pasajes» y «Transiciones» y el grafo se
> comprobarán con `python3 tools/comprobar_grafo.py 3` cuando el capítulo esté en `fuente/` (T-005).
> **Estado: borrador. Primeras decisiones del autor recogidas (2026-11-08); siguiente paso, el grafo.**

## Objetivo del capítulo

(por completar cuando se cierren las decisiones D-xx)

## Información que debe aparecer

(por completar)

## Decisiones importantes

Decididas por el autor el 2026-11-08, salvo las marcadas «(rol)», que el autor delegó. El id es el de la
decisión pendiente que resuelve.

### Generales
- **G-1 El `.twee` se reescribe por completo** y se recupera de él lo que sea útil. Sus pasajes vacíos son trabajo a medias, no decisiones. *Porqué:* el capítulo quedó a medio hacer.
- **G-2 Donde el esquema y el `.twee` difieren en cordura y en Marta, manda el esquema.**
- **G-3 El esquema no narra.** Que no mencione un detalle del `.twee` (la estatua del hall, el contenido del expediente) no lo descarta. Solo se descarta lo que el esquema contradice.
- **G-4 Inventario: un objeto se conserva salvo que el diseño diga que se pierde.** Dentro del capítulo solo se pierden el cuchillo (segundo intento de defensa contra Marta) y el sándwich (si el deportista lo tira). Todo lo demás se conserva, también la llave tras un encierro (D-11). Al final del capítulo se pierden el sándwich y el acertijo si no se usaron (D-23).

### Estado de entrada
- **D-03 Cordura inicial: 4. Baja solo si Samantha llegó herida del cap. 2** (códigos BLOOD y REJECT), y baja a 3, un nivel (S-1, confirmado).
- **Cheshire espera tras la escalera** si pidió ayuda a Cheshire en el cap. 2: códigos HELP, OUR-WAY y NO-ESCAPE (más lo que resuelva D-01).
- **KNIFE implica que vio a la mujer.** *Porqué:* en el cap. 2 el cuchillo solo se usa contra ella.

### Cordura y Game Over
- **Niveles:** Tranquila 4 (verde), Incómoda 3 (amarillo), Nerviosa 2 (naranja), Pánico 1 (rojo). Nunca pasa de 4. Canon en T-017.
- **Restan cordura (−1):** que Marta atrape a Samantha y la encierre en la 207, y el susto de Cheshire en la escalera. Nada más. *Historia:* el autor dijo primero que solo restaba Marta y luego corrigió: el susto también resta (2026-11-08).
- **Suben la cordura:** los aseos (+1, una sola visita) y el baño de la 207 (+1 en cada visita, S-2 confirmado). El baño de la 207 sirve para recuperarla tras un encierro. Nunca pasa de 4.
- **D-04 Game Over es un pasaje común a todo el juego.** No importa que en el cap. 3 sea difícil de alcanzar. Vive fuera del capítulo: T-022, arquitectura.
- **D-05 Momento del Game Over:** en el pasaje donde la cordura baja de 1 el texto se muestra completo, pero cualquier enlace que elija lleva a `Game Over`.

### Hall y navegación
- **D-06 (rol) Hub único `Hall`.** Inicio (primera vez, Marta) y `Hall` (vueltas) pintan el mismo menú con un bucle sobre una tabla de destinos disponibles (regla 6). Todos los destinos vuelven a `Hall`. *Porqué:* el grafo es una estrella, hay un solo menú que mantener, los eventos del hall (Hartmann, Cheshire) viven en un único sitio y es más fácil de probar. *Descartado:* menú repetido en cada pasaje (malla, como el `.twee`), que ahorra un clic desde la puerta y la recepción, pero multiplica las transiciones.
- **Hartmann sale de la consulta la primera vez que Samantha vuelve a `Hall` desde una sala en la que tuvo que entrar: aseos, cafetería o biblioteca.** Volver desde la puerta principal, la recepción o la escalera no cuenta (S-3 rechazado por el autor). Desbloquea «Ir a la sala de consultas». *En el grafo:* con hub único, los enlaces «Volver al hall» de esas tres salas marcan que se vuelve de una sala, para que `Hall` sepa si toca la escena de Hartmann.
- **D-07 La escalera está disponible desde el principio hasta la primera visita.** Lo único que cambia es si Cheshire está allí haciendo señas, solo en Inicio y con los códigos de ayuda. Si Samantha elige otra cosa, Cheshire ya no estará; la escalera sigue disponible, ahora con el susto.
- **D-08 Al visitar la escalera se habilita el patio y la escalera desaparece del menú:** la opción pasa a ser «Salir al patio».
- **D-09 El final de la escalera es el mismo con o sin Cheshire esperando** (revela el patio y, si lleva el acertijo, se puede preguntar por él). El susto solo ocurre si Cheshire no esperaba.
- **D-10 Se puede preguntar a Cheshire por el acertijo en la escalera y en la 207,** cuando Cheshire abre la puerta. En el patio no: no hay vuelta atrás.

### Marta
- **D-11 Si Marta encierra a Samantha, ella conserva la llave** (G-4).
- **D-12 La recepción solo se puede visitar mientras no se tenga la llave.** Marta aparece al salir de la recepción con la llave recién cogida, y solo puede ocurrir una vez.
- **D-13 Segundo intento con el cuchillo:** Marta se lo quita y la encierra en la 207. Manda el esquema sobre el `.twee`.
- **D-14 Sin cuchillo y con el esquive gastado se muestra igualmente «Esquivar a Marta», que falla.**

### Consulta y expediente
- **D-15 (rol; el autor aceptó las dos opciones) Hay cicatriz reciente al leer el expediente si usó el cuchillo en el cap. 2 o si hirió a Marta en el cap. 3.** *Porqué:* la cicatriz que aparece al herir a Marta no puede desaparecer al mirarse los brazos después.
- **D-16 Se mantienen las cicatrices antiguas** del `.twee` (canon en C-11, T-020).
- **D-17 La consulta se cierra tras leer el expediente completo.**
- **D-18 El texto del expediente sigue la versión del `.twee` y de SAM-07** (G-3); el esquema solo lo resumía.
- **D-19 La estatua de Hartmann se mantiene en Inicio** (HAR-05, H-08).

### Salas
- **D-20 Cafetería:** revisitable siempre; «Acercarse a la mesa» (y coger la hoja) y «Hacer cola» siguen disponibles hasta hacerlas. Las visitas siguientes tienen texto corto.
- **D-21 Biblioteca:** revisitable siempre; «Explorar los pasillos» está disponible hasta obtener el acertijo. Después, solo la descripción y la recepcionista mirando mal a Samantha.
- **D-22 El dibujo no tiene uso en el cap. 3; es para el futuro,** así que su posesión tiene que llegar al cap. 4 (D-25).
- **D-24 La habitación 207 tras el encierro es un mini-hub** (cama, escritorio, baño con +1 de cordura) antes de que Cheshire abra la puerta.

## Decisiones pendientes

- **D-01 y D-02: propuesta aprobada por el autor (2026-11-08).** Paso de estado con una tabla común por frontera (ver abajo). La ejecuta arquitectura (T-023); el cambio del `Final` del cap. 2 será después una tarea de implementacion. Hasta entonces, el diseño del cap. 3 lee el estado con los supuestos de la tabla «Estado que llega del cap. 2». UNKNOWN deja de existir para los códigos nuevos y queda como código antiguo válido sin estado.
- **D-23 (decidida):** el sándwich solo sirve para el deportista. No se puede comer.
- **D-26 Afinidad con Cheshire en el cap. 3** (añadido del autor, 2026-11-08, al final del esquema). Regla del autor: **sube** cuando Samantha hace caso a Cheshire; **baja** cuando le lleva la contraria, discute con ella o no acepta su ayuda. Es clave para el final de la historia. Qué es y cómo se mide lo canoniza diseno-narrativo (T-024, conflicto C-16); el valor que trae del cap. 2 y su paso al cap. 4 van en T-023. Aquí se decide **qué decisiones del cap. 3 la mueven**. Candidatas sacadas del esquema, que confirma el autor (+ sube, − baja, ? a decidir):
  - Hall, Cheshire hace señas tras la escalera: acercarse (+); elegir otro destino (? cuenta como no aceptar su ayuda).
  - Escalera: preguntarle por el acertijo (+, le pide ayuda).
  - 207 tras el encierro: ignorar a Cheshire en el mini-hub (−) o acercarse a la puerta (+). Si ya había revelado el patio y Samantha no le hizo caso, ella se lo reprocha (? −).
  - Marta: defenderse con el cuchillo que le dio Cheshire (?).
  - Patio: ayudar al deportista (?, Cheshire le reprocha que ayude a los demás); ofrecerle el sándwich (?); ir directa con Cheshire (+).
  - Salida: por el patio, el plan de Cheshire (+), o por la puerta principal con la llave (? −, no sigue su plan).
  - Leer el expediente completo (? −): solo si diseno-narrativo lo confirma, porque Cheshire es el mecanismo que la aparta de la verdad (CHE-10, spoiler). No se aplica sin canon.
- **D-27 Afinidad: forma** (la cierra T-024 con el autor): ¿se ve en el HUD o es oculta? ¿escala numérica o niveles? ¿valor inicial? En el cap. 2, ¿aceptar el plan de distracción y luego arrepentirse da +1 −1 = 0 o queda en negativo?
- **D-25 Palabra de salida al cap. 4.** Usará el mecanismo de D-01. Debe transmitir al menos: Verdad (expediente completo), salida (puerta o patio), cuchillo (lo tiene, lo perdió, nunca lo tuvo), dibujo (D-22), cordura final y afinidad con Cheshire (D-26). El sándwich y el acertijo **no** cruzan (D-23). La lista definitiva depende de T-018.

### Propuesta para D-01 (y D-02, D-25), aprobada por el autor el 2026-11-08: una palabra por recorrido, sacada de una tabla común
**Problema.** El código del cap. 2 es una palabra elegida por una cadena de condiciones con prioridad. Solo transmite la primera dimensión que encaja. El cap. 3 reconstruye el estado con otra tabla escrita a mano, y las dos pueden desalinearse (el caso de KNIFE).

**Propuesta.**
1. **El código sigue siendo una sola palabra** (M-04 y «una palabra similar» del esquema), pero cada palabra corresponde a **una combinación completa** de las dimensiones que cruzan, no a la primera condición que se cumple.
2. **Hay una única tabla de datos por frontera** (cap. 2→3, cap. 3→4) en `shared/logic`: palabra → datamap con todas las dimensiones (p. ej. `mujer`, `herida`, `cuchillo`, `cheshire`). El capítulo que termina busca la palabra de su estado. El que empieza lee el estado de la palabra. Es la misma tabla en los dos lados, así que no pueden desalinearse.
3. **Las palabras antiguas del cap. 2 siguen valiendo:** entran en la tabla con los supuestos de la tabla «Estado que llega del cap. 2». Nadie que ya tenga un código se queda fuera.
4. **No hay palabra «desconocida»:** el capítulo que termina siempre encuentra su fila, porque la tabla cubre todas las combinaciones posibles. UNKNOWN deja de existir para los códigos nuevos y queda como código antiguo válido sin estado (D-02).
5. **Cuántas palabras:** las combinaciones alcanzables, que se cuentan con el grafo del cap. 2 (unas pocas decenas). Si son demasiadas, se reducen las dimensiones que cruzan, no la tabla.
6. **Las palabras las elige el autor** (tienen que «leerse» como resumen del recorrido, como HOPE o KNIFE).

*Consecuencias:* el grafo del cap. 3 no cambia; solo cambia el pasaje de la clave, que lee la tabla. Cambian el `Final` del cap. 2 (implementacion, capítulo publicado; hay que regrabar los recorridos) y `shared/logic` (arquitectura). Alternativas descartadas por ahora: un código compuesto (dos palabras o sufijos), que se lee peor y contradice «una palabra similar», y guardar el estado en el navegador entre capítulos, que no funciona si se cambia de dispositivo y es una decisión de arquitectura.

## Estado que llega del cap. 2

Deducido de `Capitulo 2/fuente/final.twee`, que elige la primera condición que se cumple. Datos
del cap. 2: `ataque_planta_3` es haber visto a la mujer; «utilizado» y `herida` solo ocurren tras
verla, y son excluyentes (con cuchillo lo usa, sin él la hiere). `?` = el código no lo transmite.

| código | mujer vista | herida en la cara | cuchillo | Cheshire en planta 1 |
|---|---|---|---|---|
| SPEED | no | no | sin_ofrecer | no la vio |
| IGNORE | no | no | sin_ofrecer | ignorada |
| ANGRY | no | no | sin_ofrecer | enfadada |
| HELP | no | no | sin_ofrecer | ayuda (plan de distracción) |
| SCARE | sí | no | sin_ofrecer | ? |
| BLOOD | sí | sí | sin_ofrecer | ? |
| REJECT | sí | sí | rechazado | ? |
| FEAR | sí | no | rechazado | ? |
| MY-WAY | no | no | rechazado | ignorada |
| MAD | no | no | rechazado | enfadada |
| OUR-WAY | no | no | rechazado | ayuda |
| NOTHING | no | no | rechazado | sin elección |
| HIDDEN | sí | no | aceptado | ? |
| CHANGE | no | no | aceptado o entregado ? | ignorada |
| CRAZY | no | no | aceptado o entregado ? | enfadada |
| NO-ESCAPE | no | no | aceptado o entregado ? | ayuda |
| GRATEFUL | no | no | aceptado | sin elección |
| KNIFE | sí | no | utilizado | ? |
| HOPE | ? | no | entregado (¿usado antes? ?) | ? |
| UNKNOWN | — | — | — | — |

Diferencias con la tabla del `.twee` («Configuración Variables Finales»): KNIFE no marca la mujer como vista, aunque usar el cuchillo implica haberla visto; la ayuda de Cheshire solo se marca con HELP, no con OUR-WAY ni NO-ESCAPE; HOPE se da por «usado».

## Conflictos con el canon

Una entrada por concepto. Estado: `pendiente de canonizar` / `canonizado` / `descartado (adaptado al canon)`.
Las zonas afectadas quedan como **DUDA** en el diseño y en sus fichas.

| id | concepto | origen | choca con / falta | tarea | zonas y fichas afectadas (DUDA) | estado |
|---|---|---|---|---|---|---|
| C-01 | Cafetería y biblioteca en la planta 1, con su gente (cola, cajera, gente sin rostro; recepcionista, lectores) | esquema (y enlaces vacíos del `.twee`) | HOS-06 sigue en [PROPUESTO]; HOS-01 no las lista | T-016 | Cafetería, Cafetería Mesa, Cafetería Cola, Biblioteca, Biblioteca Pasillos | pendiente de canonizar |
| C-02 | Aseos de la planta 1; puerta tras la escalera al patio; vitrina con candado de 4 cifras y llave «Puerta Principal» en recepción; arbustos y valla rota del patio | esquema (aseos y puerta del patio también en el `.twee`) | HOS-01 y HOS-04 no los incluyen | T-016 | Aseos, Escaleras, Recepción, Candado, Patio | pendiente de canonizar |
| C-03 | Cordura: Tranquila 4 (verde), Incómoda 3 (amarillo), Nerviosa 2 (naranja), Pánico 1 (rojo); tope 4; por debajo de 1, Game Over, pasaje común a todo el juego; restan el encierro de Marta y el susto de la escalera, suman los aseos y el baño de la 207 | esquema y decisiones del autor (2026-11-08) | M-05 [PROPUESTO] usa otros nombres (Normal, Nerviosa, Ansiosa, Pánico) y deja el 0 sin decidir | T-017 | HUD (fragmento), todos los pasajes que restan cordura, Game Over | pendiente de canonizar |
| C-04 | Escena de Game Over: Samantha con camisa de fuerza en un rincón de su habitación, tics; Hartmann tras la mirilla: «Lo siento, Sam…» | esquema | No existe en el canon; revisar C5: insinúa SAM-10 y MUJ-05 (la Samantha «actual» encerrada) | T-017 | Game Over | pendiente de canonizar |
| C-05 | Inventario y sus objetos: cuchillo, dibujo, sándwich, acertijo, llave | esquema | No está en `mundo.md` ni en `decisiones.md`; `contexto-minimo.md` solo cita cordura y HUD | T-018 | HUD, Aseos, Cafetería Mesa, Cafetería Cola, Biblioteca Pasillos, Recepción, Marta, Escaleras, Patio | pendiente de canonizar |
| C-06 | «Verdad»: hito al leer el expediente completo, que influye en el final de la historia | esquema | Mecánica nueva, sin canon (M-xx) | T-018 | Expediente, Expediente Cerrar, Epílogo (código) | pendiente de canonizar |
| C-07 | Acertijo de la biblioteca y combinación 0812 | esquema | Sin canon; ¿0812 significa algo en la historia (p. ej., los 8 años de SAM-07)? | T-018 | Biblioteca Pasillos, Escaleras, Candado | pendiente de canonizar |
| C-08 | Chico de la sudadera negra (dibuja a Cheshire con rasgos felinos; paga el sándwich; Samantha se sonroja), chica pelirroja del vestido, chico deportista: los tres expedientes de H-09 en persona | esquema | Personajes nuevos sin ficha; H-09 sin pago decidido; posible relación con CHE-09 y H-13 (spoiler) | T-019 | Cafetería, Cafetería Mesa, Cafetería Cola, Biblioteca Pasillos, Patio y sus ramas | pendiente de canonizar |
| C-09 | Figurantes con papel: cajera, recepcionista de la biblioteca, enfermeros del patio | esquema | Sin canon; el estilo prohíbe añadir personas que no estén en la ficha | T-019 | Cafetería Cola, Biblioteca, Patio | pendiente de canonizar |
| C-10 | Samantha: siempre le gustó leer (Alicia, Los tres mosqueteros, Jekyll y Hyde, Drácula); se sonroja con el chico; no lleva dinero | esquema | Pasado de Samantha no canonizado; Alicia enlaza con CHE-04 y CHE-09 | T-020 | Biblioteca, Biblioteca Pasillos, Cafetería, Cafetería Cola | pendiente de canonizar |
| C-11 | Heridas reflejadas: herir a la mujer (cap. 2) o a Marta (cap. 3) abre la misma herida o cicatriz en el antebrazo de Samantha; cicatrices antiguas (`.twee`) | esquema y `.twee` | H-12 abierto, sin pago; N8 (autolesión) | T-020 | Aseos, Marta Defensa, Expediente Cerrar | pendiente de canonizar |
| C-12 | Revelación al lector del expediente de Samantha (SAM-07, HAR-07, MAR-06). La versión del texto ya no es conflicto: sigue la del `.twee` y SAM-07 (D-18) | `.twee` | SAM-07, HAR-07 y MAR-06 son SPOILER-NO-REVELAR pero su fuente es este expediente | T-020 | Archivador, Expediente (páginas) | pendiente de canonizar |
| C-15 | Contrato de estado entre capítulos (entrada del cap. 2; salida al cap. 4) | esquema y `.twee` | `bible/decisiones.md` sigue en [PROPUESTO] | T-018 | Clave (entrada), Epílogo (código) | pendiente de canonizar |
| C-16 | Afinidad con Cheshire: mecánica nueva que sube al hacerle caso y baja al llevarle la contraria, discutir o rechazar su ayuda; clave para el final; se cuenta desde el cap. 2 (cuchillo aceptado o rechazado, plan de distracción aceptado o arrepentimiento) | añadido del autor al esquema (2026-11-08) | Sin canon; relación con CHE-10 y M-06 (spoiler: Cheshire es el mecanismo de defensa) | T-024 | Inicio/Hall, Escalera, 207 Cheshire, Marta, Patio y sus ramas, salidas, Epílogo (código) | pendiente de canonizar |

(C-13 y C-14 se reservaron para la estatua y las cicatrices antiguas; se tratan como decisiones D-19 y D-16, y solo pasan a conflicto si la decisión exige cambiar el canon.)

## Diferencias con el `.twee` actual

(se completa al cerrar el grafo; el análisis inicial está en la conversación del 2026-11-08 y se resume en las decisiones D-xx)

## Pasajes

(por diseñar)

## Grafo

(por diseñar)

## Transiciones

(por diseñar)

## Progreso

- **Hecho:**
  - Rama `capitulo-3`, subida.
  - Esquema literal del autor (ubicación provisional, ver más abajo).
  - Análisis inicial.
  - Tabla de estado que llega del cap. 2.
  - Registro de conflictos (C-01…C-12, C-15; tareas T-016…T-020).
  - Decisiones del autor: G-1…G-4, D-01…D-24 salvo D-25, y S-1 y S-2. S-3 rechazado: Hartmann solo aparece al volver de aseos, cafetería o biblioteca.
  - Tareas de arquitectura T-021, T-022 y T-023 (esta, aprobada).
  - Afinidad con Cheshire: el añadido del autor está al final del esquema; conflicto C-16, tarea T-024 y candidatas en D-26.
- **Falta:** objetivo, información que debe aparecer, pasajes, grafo, transiciones, diferencias con el `.twee` y esqueletos de ficha.
- **Decisiones pendientes:** D-25 (depende de T-018 y T-023); D-26 (qué decisiones del cap. 3 mueven la afinidad, la confirma el autor) y D-27 (forma de la afinidad, T-024).
- **Conflictos abiertos:** todos, pendientes de canonizar (T-016…T-020 y T-024).
- **Ubicación provisional del esquema:** `diseno/cap3/fichas/_esquema-autor.md` **no es una ficha**. Está ahí porque las comprobaciones aún no admiten `diseno/cap3/esquema-autor.md` (T-021). Cuando arquitectura cierre T-021: `git mv diseno/cap3/fichas/_esquema-autor.md diseno/cap3/esquema-autor.md`, quitar el aviso de su cabecera y actualizar las referencias (cabecera de este fichero, T-002, T-016 y T-021 en `pendientes.md`).
- **Por dónde seguir:**
  1. Dibujar el grafo completo con hub único: clave → Inicio/Hall → puerta, recepción y candado, aseos, cafetería, biblioteca, escalera, consulta y expediente, Marta, 207 mini-hub, patio, epílogo y Game Over. Las zonas que dependen de T-016…T-020 quedan marcadas DUDA.
  2. El autor revisa el grafo.
  3. Esqueletos de ficha.
