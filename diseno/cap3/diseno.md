# Diseño del capítulo 3 — La Huida

> Rol: diseno-capitulos (T-002). Parte del esquema literal del autor (`diseno/cap3/esquema-autor.md`).
> El `.twee` de `Capitulo 3/deployment/` es material de partida, no contrato: el autor ha decidido
> rehacer el capítulo casi por completo. Las tablas «Pasajes» y «Transiciones» y el grafo se
> comprobarán con `python3 tools/comprobar_grafo.py 3` cuando el capítulo esté en `fuente/` (T-005).
> **Estado: borrador. Análisis inicial hecho; esperando decisiones del autor y canon.**

## Objetivo del capítulo

(por completar cuando se cierren las decisiones D-xx)

## Información que debe aparecer

(por completar)

## Decisiones importantes

Decisiones tomadas por el autor, con su porqué. Las abiertas están en «Decisiones pendientes».

- (ninguna todavía)

## Decisiones pendientes

Cada una con sus opciones y lo que supone para el grafo. Las decide el autor; al decidir se pasa a
«Decisiones importantes».

### Entrada desde el cap. 2
- **D-01 Estado que el código del cap. 2 no transmite.** El código es una sola palabra con prioridad (`Capitulo 2/fuente/final.twee`) y pierde información. Ver la tabla «Estado que llega del cap. 2». Se pierde: si pidió ayuda a Cheshire cuando además vio a la mujer (SCARE, BLOOD, REJECT, FEAR, HIDDEN, KNIFE); si conserva el cuchillo o lo entregó (CHANGE, CRAZY, NO-ESCAPE); y si lo usó antes de entregarlo (HOPE).
  - A. Aceptar la pérdida con supuestos fijos (tabla). El grafo no cambia; algunos jugadores que ayudaron a Cheshire no la verán tras la escalera.
  - B. Cambiar los códigos del cap. 2 para que transmitan todo (otra palabra o códigos compuestos): tarea para implementacion sobre un capítulo publicado, manteniendo válidos los códigos antiguos con la tabla A.
  - C. Como A, pero con supuestos favorables a la experiencia, p. ej. CHANGE, CRAZY y NO-ESCAPE cuentan como «tiene el cuchillo», y HOPE como «lo usó».
- **D-02 Códigos especiales.** `UNKNOWN` (el cap. 2 lo emite si ninguna condición encaja) y `SPEED` (válido, sin estado).
  - A. Como el `.twee`: UNKNOWN da un pasaje sin salida («repasa lo que has hecho») y SPEED entra con el estado por defecto.
  - B. UNKNOWN se trata como código válido sin estado: nadie se queda bloqueado.
  - C. UNKNOWN se trata como código erróneo: vuelve a pedir la clave.
- **D-03 Cordura inicial.**
  - A. Siempre 4.
  - B. 3 si llega herida (BLOOD, REJECT), como el `.twee`.
  - C. Calculada con más factores (mujer vista, cuchillo usado…).

### Cordura y Game Over
- **D-04 ¿Se puede llegar a Game Over?** Con el esquema, la cordura solo baja con el susto de la escalera (−1) y con cada encierro de Marta (−1, como mucho 2), y sube una vez en los aseos (+1). Desde 4 no se llega a 0; desde 3 (D-03 B), solo con el peor recorrido y sin pasar por los aseos.
  - A. Aceptarlo: Game Over raro, solo en el peor camino.
  - B. Añadir pérdidas: leer el expediente completo, ver la cicatriz, la mujer en la escalera, la reacción del chico deportista…
  - C. Cambiar los valores: p. ej. el encierro resta 2.
- **D-05 ¿Cuándo se comprueba el Game Over?** En cuanto la cordura baja de 1 (en el mismo pasaje que la resta), o al volver al hall. Un solo pasaje `Game Over` en ambos casos.

### Hall y navegación
- **D-06 Forma del hub.**
  - A. Un pasaje `Hall` único: todo vuelve a él y desde él se pinta un menú con las opciones disponibles (regla 6 de Harlowe). El aviso de Hartmann la primera vez vive en `Hall`.
  - B. Como el `.twee` y el esquema («desde la puerta principal se puede ir a cualquiera de los otros pasajes»): cada pasaje pinta el mismo menú con un fragmento compartido, y «Volver al hall» solo existe desde las salas (aseos, cafetería, biblioteca, consulta, recepción).
  - Consecuencia: A da un grafo en estrella y fácil de probar; B evita un clic, pero el grafo es una malla.
- **D-07 La escalera desde el hall.** El esquema lista 4 destinos iniciales, pero la sección Escaleras supone que se puede subir sin Cheshire.
  - A. «Subir las escaleras» siempre disponible.
  - B. Solo cuando Cheshire espera allí; si no, aparece tras otro evento.
- **D-08 Escalera ya visitada.** El esquema no dice qué pasa al volver.
  - A. Tras la primera visita, la opción pasa a «Salir al patio» (`.twee`): el susto no se repite.
  - B. Escalera revisitable con texto corto, sin restar cordura, y con «Salir al patio».
- **D-09 Diálogo con Cheshire esperando en la escalera.** ¿Revela también la puerta del patio y permite preguntar por el acertijo, como el susto?
  - A. Sí: el mismo cierre en los dos casos.
  - B. Solo revela el patio.
- **D-10 Preguntar por el acertijo si se consigue después de la escalera.**
  - A. Solo en la escalera: si no lo llevas entonces, te lo pierdes.
  - B. También en la escalera revisitada (requiere D-08 B).
  - C. También en el patio, antes de la valla, o en la 207.

### Marta
- **D-11 La llave y Marta.** Si Marta la encierra al salir de recepción con la llave:
  - A. Conserva la llave: tras la 207 puede salir por la puerta.
  - B. Marta devuelve la llave a la vitrina: hay que volver a abrir el candado.
  - C. Marta se queda la llave: solo queda el patio.
- **D-12 ¿Cuántas veces sale Marta al salir de recepción con la llave?**
  - A. Solo la primera vez.
  - B. Siempre que salga con la llave.
- **D-13 Cuchillo perdido.** El esquema dice que Samantha acaba encerrada en la 207; el `.twee` («Perder cuchillo») la deja escapar al hall. Confirmar el esquema.
- **D-14 Encuentro sin opciones.** Sin cuchillo y con el esquivar ya gastado, la única opción es fallar. ¿Se muestra un solo enlace («Intentar esquivar»), o el encuentro va directo a «Atrapada»?

### Consulta y expediente
- **D-15 Cicatriz al leer el expediente.**
  - A. Solo si usó el cuchillo en el cap. 2 (esquema).
  - B. También si ya hirió a Marta en el cap. 3.
- **D-16 Cicatrices antiguas.** El `.twee` («Cicatriz») describe muchas cicatrices antiguas además de la reciente; el esquema dice «una cicatriz».
  - A. Solo la reciente.
  - B. Mantener las antiguas (canon y N8, ver C-11).
- **D-17 Consulta tras leer el expediente completo.**
  - A. Ya no disponible (`.twee`).
  - B. Disponible, con texto corto.
- **D-18 Contenido del expediente.** Ver C-12. El esquema (quejido de dolor; «es como los demás») difiere del `.twee` y de SAM-07 (no se queja, sonríe; «Ahora soy como los demás»). Lo cierra diseno-narrativo, pero el autor dice qué versión quiere.
- **D-19 Estatua de Hartmann en el hall** (`.twee` Inicio, canon HAR-05 y H-08). El esquema no la menciona.
  - A. Se mantiene en el pasaje de inicio del hall.
  - B. Se quita; habría que corregir el canon (HAR-05 cita «cap3 Inicio»).

### Salas
- **D-20 Cafetería revisitada.** Si no cogió la hoja o no hizo cola, ¿puede hacerlo después?
  - A. Sí: cada acción se ofrece hasta hacerla.
  - B. Solo en la primera visita.
- **D-21 Biblioteca revisitada.** ¿Se puede volver a explorar los pasillos?
  - A. Sí, hasta coger el acertijo; después, no.
  - B. Solo en la primera visita.
- **D-22 Para qué sirve el dibujo.** En el cap. 3 no tiene uso.
  - A. Solo ambientación.
  - B. Cheshire reacciona si lo llevas (escalera, patio o 207).
  - C. Cruza al cap. 4 dentro del código.
- **D-23 Sándwich.** Si solo ayuda al chico, el sándwich se queda en el inventario. ¿Algún otro uso (comérselo, +1 de cordura)?
  - A. No.
  - B. Sí, con su coste o efecto.
- **D-24 Habitación 207 tras el encierro.**
  - A. Lineal, como el esquema: introspección → Cheshire abre → hall.
  - B. Mini-hub del `.twee` (cama, escritorio, baño con +1 de cordura, ignorar a Cheshire).

### Salida
- **D-25 Contrato de salida al cap. 4 (palabra del epílogo).**
  - A. Pocas dimensiones: Verdad (sí/no) × salida (puerta/patio) × cuchillo (lo tiene o no) = 8 palabras.
  - B. Más dimensiones (Marta herida, reacción del chico, dibujo, cordura final): muchas más palabras.
  - C. Código compuesto (dos palabras o palabra con sufijo).
  - Depende de T-018.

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
| C-03 | Cordura: Tranquila 4 (verde), Incómoda 3 (amarillo), Nerviosa 2 (naranja), Pánico 1 (rojo); tope 4; por debajo de 1, Game Over | esquema | M-05 [PROPUESTO] usa otros nombres (Normal, Nerviosa, Ansiosa, Pánico) y deja el 0 sin decidir | T-017 | HUD (fragmento), todos los pasajes que restan cordura, Game Over | pendiente de canonizar |
| C-04 | Escena de Game Over: Samantha con camisa de fuerza en un rincón de su habitación, tics; Hartmann tras la mirilla: «Lo siento, Sam…» | esquema | No existe en el canon; revisar C5: insinúa SAM-10 y MUJ-05 (la Samantha «actual» encerrada) | T-017 | Game Over | pendiente de canonizar |
| C-05 | Inventario y sus objetos: cuchillo, dibujo, sándwich, acertijo, llave | esquema | No está en `mundo.md` ni en `decisiones.md`; `contexto-minimo.md` solo cita cordura y HUD | T-018 | HUD, Aseos, Cafetería Mesa, Cafetería Cola, Biblioteca Pasillos, Recepción, Marta, Escaleras, Patio | pendiente de canonizar |
| C-06 | «Verdad»: hito al leer el expediente completo, que influye en el final de la historia | esquema | Mecánica nueva, sin canon (M-xx) | T-018 | Expediente, Expediente Cerrar, Epílogo (código) | pendiente de canonizar |
| C-07 | Acertijo de la biblioteca y combinación 0812 | esquema | Sin canon; ¿0812 significa algo en la historia (p. ej., los 8 años de SAM-07)? | T-018 | Biblioteca Pasillos, Escaleras, Candado | pendiente de canonizar |
| C-08 | Chico de la sudadera negra (dibuja a Cheshire con rasgos felinos; paga el sándwich; Samantha se sonroja), chica pelirroja del vestido, chico deportista: los tres expedientes de H-09 en persona | esquema | Personajes nuevos sin ficha; H-09 sin pago decidido; posible relación con CHE-09 y H-13 (spoiler) | T-019 | Cafetería, Cafetería Mesa, Cafetería Cola, Biblioteca Pasillos, Patio y sus ramas | pendiente de canonizar |
| C-09 | Figurantes con papel: cajera, recepcionista de la biblioteca, enfermeros del patio | esquema | Sin canon; el estilo prohíbe añadir personas que no estén en la ficha | T-019 | Cafetería Cola, Biblioteca, Patio | pendiente de canonizar |
| C-10 | Samantha: siempre le gustó leer (Alicia, Los tres mosqueteros, Jekyll y Hyde, Drácula); se sonroja con el chico; no lleva dinero | esquema | Pasado de Samantha no canonizado; Alicia enlaza con CHE-04 y CHE-09 | T-020 | Biblioteca, Biblioteca Pasillos, Cafetería, Cafetería Cola | pendiente de canonizar |
| C-11 | Heridas reflejadas: herir a la mujer (cap. 2) o a Marta (cap. 3) abre la misma herida o cicatriz en el antebrazo de Samantha; cicatrices antiguas (`.twee`) | esquema y `.twee` | H-12 abierto, sin pago; N8 (autolesión) | T-020 | Aseos, Marta Defensa, Expediente Cerrar | pendiente de canonizar |
| C-12 | Revelación al lector del expediente de Samantha (SAM-07, HAR-07, MAR-06) y su versión (quejido de dolor, «es como los demás») | esquema y `.twee` | SAM-07, HAR-07 y MAR-06 son SPOILER-NO-REVELAR pero su fuente es este expediente; la versión del esquema difiere de SAM-07 | T-020 | Archivador, Expediente (páginas) | pendiente de canonizar |
| C-15 | Contrato de estado entre capítulos (entrada del cap. 2; salida al cap. 4) | esquema y `.twee` | `bible/decisiones.md` sigue en [PROPUESTO] | T-018 | Clave (entrada), Epílogo (código) | pendiente de canonizar |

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
  - Rama `capitulo-3`.
  - Esquema literal del autor en `diseno/cap3/esquema-autor.md`.
  - T-002 en curso.
  - Análisis inicial: esquema frente al `.twee`, el canon y el cap. 2.
  - Tabla de estado que llega del cap. 2.
  - Registro de conflictos (C-01…C-12, C-15) con tareas T-016…T-020 para diseno-narrativo.
  - T-021 para arquitectura (ruta del esquema).
- **Falta:** objetivo, información que debe aparecer, pasajes, grafo, transiciones, diferencias con el `.twee` y esqueletos de ficha.
- **Decisiones pendientes:** D-01…D-25.
- **Conflictos abiertos:** todos, pendientes de canonizar (T-016…T-020).
- **Por dónde seguir:**
  1. El autor responde a las D-xx que no dependen del canon: D-01, D-02, D-05…D-17, D-20, D-21 y D-24.
  2. Con eso se puede dibujar el grafo del hub, la consulta, Marta, la escalera, la recepción y la puerta.
  3. Cafetería, biblioteca, patio, Game Over y epílogo quedan como DUDA hasta T-016…T-020.
  4. Antes de subir nada: que arquitectura resuelva T-021, o que el autor diga dónde guardar el esquema.
