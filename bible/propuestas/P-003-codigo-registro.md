---
id: P-003
titulo: Código entre capítulos con registro posicional (sustituye la cadena de M-04)
estado: integrada   # A1 (T-156); A2: REVISAR; versión 2; segunda A2: ACEPTAR CON CAMBIOS; versión 3; aceptada por el autor; A3 (todo el 2026-12-16)
tipo: idea
personajes: [cheshire, mujer]
lugares: []
afecta: [cap3 Epílogo, cap3 Salida Puerta, cap3 Salida Patio, cap3 Consulta Escritorio]   # cap. 3 no publicado en producción
---
<!-- T-156. Recoge lo que el autor decidió el 2026-12-16 en el brainstorming de los caps. 4-7 (detalle y recorrido de la decisión en `diseno/_borrador-estructura-caps4-7.md`, «Código entre capítulos»). La idea de partida es de Jorge (resumen del estado en vez de cadena). Las lecturas del editor van marcadas como tales. -->

## Propuesta (qué se añade o decide)

*Versión 3 (2026-12-16), tras dos revisiones A2.* Recoge las respuestas del autor a las preguntas de las dos revisiones (todas «sí» a la recomendación del editor). Los cambios de cada versión están en «Cambios tras la A2» y «Cambios tras la segunda A2», al final de esta sección.

**Desde la salida del cap. 3, el código deja de encadenar una palabra por capítulo** (M-04). Pasa a ser un resumen del estado que **se reemplaza** en cada capítulo:

```
PALABRA_REGISTRO_C_A          (ejemplo orientativo: MARKS_KQBTHRWXPNZDM_2_WIND)
```

| Pieza | Qué es | Cambia respecto a hoy |
|---|---|---|
| PALABRA | la palabra del capítulo que **acaba de terminar**. Se «lee» como resumen de ese capítulo y la elige el autor. **No transmite estado:** el juego no saca ningún dato de ella; solo dice qué capítulo generó el código (la versión la da la longitud del registro, regla 6) | ya no se acumulan las de los capítulos anteriores, y deja de transmitir estado |
| REGISTRO | una cadena en la que **cada posición es siempre el mismo dato**, de cualquier capítulo, terminada en un **carácter de control** que cubre también C y A | nueva |
| C | cordura al terminar el capítulo, del 1 al 4 (M-05) | igual |
| A | palabra del tramo de afinidad: RAIN, FOG, WIND, SNOW (M-08) | igual |

**Reglas del registro:**
1. **Solo crece.** Un dato nuevo es una posición nueva al final, justo antes del carácter de control. Las posiciones nunca se reordenan ni se reutilizan, aunque un dato deje de leerse.
   - **Congelación:** en cuanto se publica un capítulo, el registro de los anteriores queda **congelado**: una versión nueva de un capítulo que ya tiene otro publicado detrás no puede añadir posiciones (chocarían con las del capítulo siguiente). Puede corregir su texto, pero no lo que guarda. *Porqué (autor, 2026-12-16):* un dato que no se guardó tampoco lo tienen los códigos que ya pasaron por el capítulo siguiente; la defensa es la regla 8, no reabrir el registro. *Descartado:* un registro por bloques de capítulo, más largo y sin ganancia.
2. **Dos clases de posición:**
   - **hecho**, que nace en un capítulo y no cambia (por ejemplo, si vio a Valerie en el cap. 3);
   - **estado**, que cualquier capítulo posterior puede actualizar (la Verdad, el cuchillo, el dibujo).

   Cada posición se declara de una de las dos clases.
3. **El estado se guarda tal cual, no interpretado.** Cada posición copia una clave del estado del capítulo (o la combinación mínima de dos claves que dependen una de otra), no una lectura de varias. Así ningún dato está dos veces (por ejemplo, «no llegó al patio» no se guarda en Derek: ya lo dice la salida).
4. **La PALABRA no transmite estado.** Ningún capítulo saca estado de ella; si la PALABRA y el registro parecen contradecirse, manda el registro. La PALABRA solo sirve para:
   - que el código se siga «leyendo» como resumen del capítulo (M-04);
   - saber qué capítulo generó el código, y con eso qué longitudes de registro son válidas (regla 6).

   **Puede depender de todo lo que pasó en su capítulo,** también de si se leyó un fragmento (como las 14 palabras del cap. 3: UNARMED o PAST). Describe el capítulo, no lleva la cuenta de la Verdad, así que no choca con la regla 10 (autor, 2026-12-16).

   Una PALABRA que no está en la tabla del capítulo anterior es `erroneo`, como hoy.
5. **Carácter de control.** El último carácter del registro se calcula con los demás **y con C y A**. Si no cuadra, el código es `erroneo`: una letra mal copiada, o una cordura o una palabra de afinidad cambiadas, no cambian el estado sin avisar. Cheshire no puede señalar qué letra falla, solo que el registro no cuadra. *Porqué:* la suma de control se había descartado porque el código tenía que «leerse» (`decisiones.md`, regla 4). El registro ya no se lee, y crece en cada capítulo (autor, 2026-12-16).
6. **Longitud y códigos antiguos.** La **longitud del registro**, comprobada con el carácter de control, dice qué versión del capítulo anterior lo generó; la PALABRA dice qué capítulo. Cada capítulo guarda las longitudes que ha publicado cada versión del capítulo anterior (por la regla 1, dos versiones nunca tienen la misma). *Descartado:* que lo dijera la PALABRA, que obligaría a palabras nuevas en cada versión (autor, 2026-12-16). Con esa longitud:
   - **igual a la de la versión actual:** válido;
   - **igual a la de una versión anterior publicada:** código antiguo; las posiciones que le faltan valen `desconocido`, y quien las lee les da un valor neutro (regla 5 de `decisiones.md`);
   - **cualquier otra longitud menor:** `incompleto` (solo se reintenta, como decidió el autor el 2026-11-10);
   - **mayor:** `sobrante`.
7. **`desconocido` dentro del registro.** Cuando un dato no se conoce, por ejemplo porque el cap. 3 empezó con la palabra antigua UNKNOWN, se escribe un carácter propio en esa posición.
8. **Registrar de más.** Al publicar un capítulo, su registro guarda todo lo que pueda importar después, aunque hoy no lo lea nadie, **también lo que llegó de capítulos anteriores**. Lo que no se guarda se dice por escrito en el diseño del capítulo, con su motivo. *Porqué (autor):* los caps. 4-7 son borradores, y un dato que no se guardó en un capítulo publicado no se recupera nunca.
9. **Dónde va cada decisión** (cada `diseno.md` la clasifica):
   - si solo la usa su propio capítulo, no viaja;
   - si la puede leer un capítulo posterior, va al registro;
   - si ya está dentro de la afinidad o la cordura, se guarda igualmente si se quiere conocer el hecho concreto. **Leerlo no vuelve a mover la afinidad ni la cordura:** ya están dentro del tramo y del número (regla 2 de `decisiones.md`).
10. **Lo que el registro no puede dejar ver:**
    - **la Verdad es totalmente oculta (M-11):** su posición usa una tabla barajada, sin orden alfabético ni numérico, para que comparar dos partidas no la delate;
    - **la afinidad** sigue viajando solo en A (D-27).
11. **Forma de los caracteres:** la fija arquitectura, con estas condiciones:
    - mayúsculas, un solo carácter por posición, sin espacios, «_» ni «-»;
    - **sin vocales ni Y,** para que la cadena no forme palabras reales que el lector lea como mensaje (por ejemplo, en los arañazos de la mujer). La Y hace de vocal (CRY, SHY);
    - **una prueba de secuencias prohibidas:** los tests rechazan registros que contengan siglas desafortunadas, como KYS o KMS («kill yourself», «kill myself»), con la lista en los tests de arquitectura;
    - sin caracteres que se confundan al copiar (I, L, 1, O, 0…);
    - que el código siga cumpliendo M-04 «Cómo aparece dentro de la ficción»: una sola vez, completo, sin partir, y con el «_» distinguible del «-» de palabras como RED-HANDED.
12. **Las vistas previas no cuentan.** Los códigos con la cadena que mostraron las vistas previas del cap. 3 en Netlify no se aceptan en el cap. 4: nunca fueron producción (autor, 2026-12-16).

**Del cap. 2 al 3 no cambia nada:** el código para empezar el cap. 3 sigue siendo la palabra del cap. 2 (sus 20 palabras y UNKNOWN), con la tabla actual.

**Registro que escribe el cap. 3** (lista del autor del 2026-12-16, ampliada con lo que llega del cap. 2; posiciones en este orden):

| Pos. | Dato | Clase | Valores | De dónde sale |
|---|---|---|---|---|
| 1 | Verdad (fragmentos leídos en total) | estado | 0-6 (en el cap. 3, 0 o 1) | `$estado's verdad` |
| 2 | Cuchillo | estado | nunca, guardado, usado, perdido | `cuchillo` del cap. 3 (D-34) |
| 3 | Dibujo felino | estado | no, sí (desde el cap. 4 lo amplía su diseño: dado, negado…) | inventario |
| 4 | La mujer de la planta 3 en el cap. 2 | hecho | no, sí, desconocido | `encuentro` del cap. 2 |
| 5 | Herida en la cara en el cap. 2 | hecho | no, sí, desconocido | `herida` del cap. 2 |
| 6 | Cuchillo en el cap. 2 | hecho | sin_ofrecer, rechazado, aceptado, utilizado, entregado, desconocido | `cuchillo` del cap. 2 |
| 7 | Cheshire en la planta 1 del cap. 2 | hecho | sin_encuentro, ignorada, enfadada, plan, desconocido | `cheshire` del cap. 2 |
| 8 | Salida del cap. 3 | hecho | puerta, patio | **clave nueva** (`Salida Puerta`, `Salida Patio`) |
| 9 | Valerie y el acertijo | hecho | sin_encontrar (no la vio), encontrado (la vio), preguntado (además preguntó a Cheshire) | `acertijo` (a la pelirroja solo se la ve en `Biblioteca Pasillos`) |
| 10 | Derek | hecho | sin_ayudar, levantado, sandwich | `deportista`. Si no llegó al patio lo dice la posición 8, y si fue directa con Cheshire, sin_ayudar con salida patio |
| 11 | Justin | hecho | sin_visitar (no lo vio), visitada (lo vio), cola (además le pagó el sándwich) | `cafeteria` y `cola`, que depende de ella. Que cogiera el dibujo está en la 3 |
| 12 | Expedientes del escritorio | hecho | sin_leer, leidos | **clave nueva** (`Consulta Escritorio`) |
| — | carácter de control | — | — | regla 5 |

**Lo que el cap. 3 no guarda, y por qué** (regla 8):
- **el expediente leído a medias:** no tiene efecto; el siguiente soporte vuelve a mostrar el fragmento 1 (M-11, V-6);
- **los encuentros con Marta, el esquive y los encierros:** su efecto está en la cordura (C) y en el cuchillo (usado, perdido). Que hiriera a Marta lo dice el cuchillo (`usado`, `perdido`);
- **la 207, la escalera y Cheshire en el hall:** su efecto está en la afinidad (A) y en la cordura, y ningún capítulo previsto los lee. *Lectura del editor:* son baratos; si el autor quiere registrar más de lo pedido, las candidatas son `cheshire_hall` (si siguió sus señas) y `habitacion_207` (si acabó encerrada, que da sentido a «parece que te gusta estar encerrada»). Se decide en T-157;
- **el sándwich, el acertijo como objeto y la llave:** no cruzan (D-23, M-12).

*Lectura del editor:*
- La posición 1 es el total de la Verdad, no los fragmentos de un capítulo. Al ser un estado, el capítulo que la lee no tiene que sumar nada, y la regla 1 de `decisiones.md` (sumar `fragmentos` de cada palabra) se reescribe.
- Hay combinaciones imposibles entre posiciones (Derek con el sándwich exige que Justin se lo pagara; «perdido» exige Verdad ≥ 1). No se validan una a una: el carácter de control ya detecta la copia equivocada, y un código inventado a propósito se acepta, como hoy (`docs/CODIGO-ENCADENADO.md` §9).

**Cambios tras la A2** (respuestas del autor, 2026-12-16):
- **C4 (BLOQUEA):** las cuatro dimensiones del cap. 2 pasan al registro como hechos (posiciones 4-7), con `desconocido` escrito para UNKNOWN (regla 7).
- **C1:**
  - la PALABRA no se lee (regla 4);
  - el estado se guarda tal cual, sin datos repetidos (regla 3);
  - los registros más cortos se distinguen por versión (regla 6).
- **C2:** Valerie se lee de `acertijo` (posición 9).
- **C5:** la Verdad, con tabla barajada (regla 10).
- **N4:** la lista de lo que no se guarda.
- **N7:** carácter de control (regla 5) y sin caracteres confundibles.
- **N8:** sin vocales (regla 11).
- **Pregunta 5:** los códigos de las vistas previas no se aceptan (regla 12).

**Cambios tras la segunda A2** (respuestas del autor, 2026-12-16):
- **C4, posiciones que chocan:** congelación del registro de un capítulo cuando se publica el siguiente (regla 1).
- **C1, versión:** la da la longitud con el control, no la PALABRA (regla 6).
- **C1, «leer»:** la regla 4 pasa a llamarse «La PALABRA no transmite estado».
- **C5, PALABRA del cap. 3:** puede seguir dependiendo del fragmento leído en ese capítulo (regla 4).
- **N7:** el control cubre también C y A (regla 5).
- **N8:** sin Y y con prueba de secuencias prohibidas (regla 11).
- **MUJ-07:** el `Epílogo` no cambia. El código entero sigue siendo una tira sin espacios, que es lo que justifica «parecen formar una palabra»; solo se actualiza el porqué de MUJ-07.
- **Lista de la Biblia:** completada con lo que faltaba.

## Por qué (qué problema resuelve)

- **Leer el pasado:** con la cadena, cada capítulo tenía que aceptar y saber leer todas las palabras de todos los capítulos anteriores (782 códigos al entrar en el cap. 4), y la regla «manda el último eslabón» repartía un mismo dato entre varias palabras. Con el registro, **cada dato está en un solo sitio y se lee solo**.
- *Lectura del editor, tras la A2:* el número de registros posibles **no** es menor que el de la cadena (el del cap. 3 admite miles de combinaciones con C y A). Lo que se gana es que ninguna tabla multiplica a otra y que no hay que inventar una palabra por combinación. Las pruebas recorren muestras, como hoy (`docs/TESTS.md`).
- **Flexibilidad:** añadir un dato es añadir una posición.
- **Longitud para el jugador:** cuatro piezas desde el cap. 4 hasta el final. El registro sí se alarga poco a poco: 13 caracteres al salir del cap. 3, control incluido.
- **Momento:** el cap. 3 no está en producción, así que su código de salida cambia sin códigos de jugadores que mantener (autor, 2026-12-16).
- *Descartado (autor, en la misma sesión):*
  - **la cadena actual;**
  - **una sola palabra de resumen,** que exigiría miles de palabras para entrar en el cap. 7;
  - **ranuras de palabras por tema** (Verdad, Objetos, Personas), porque cada dato nuevo obliga a rehacer una tabla de palabras.

## Qué abre y qué cierra (hilos)

- **Hilos:** no abre ni cierra ninguno (H-xx); es una regla del juego, no de la historia.
- **Lo que hace posible:** que lleguen a los caps. 4-7 el cap. 2 (la mujer, el cuchillo, la herida, el plan de Cheshire), el dibujo y la salida del cap. 3, y los tres jóvenes de H-09 (borrador: Valerie y Derek en los caps. 5-6; la mujer como sombra).
- **Lectura del editor (M-04):** se pierde la idea de que el código entero es un pequeño diario del recorrido (KNIFE_MARKS…). Queda en parte con la PALABRA del último capítulo. El autor lo aceptó al adoptar la propuesta.
- **MUJ-07 (AVISO ya aceptado):** con letras sin vocales, el registro no se lee como «lo que hizo Samantha». No refuerza la insinuación de MUJ-05.

## Dependencias

**Canon que da por supuesto:**
- M-04 «Cómo aparece dentro de la ficción»: una sola vez, completo, al final del epílogo y dentro de la ficción;
- M-05 y M-08: C y A, sin cambios;
- M-11: la Verdad en orden fijo y oculta;
- D-27: la afinidad, oculta;
- reglas 2, 3 y 5 de `decisiones.md` (reescritas, ver abajo);
- el eslabón del cap. 2 y su tabla, que siguen siendo la entrada al cap. 3.

**Pasajes ya escritos que cambian** (cap. 3, no publicado en producción):
- `Epílogo`: genera el formato nuevo;
- `Salida Puerta` y `Salida Patio`: guardan la salida;
- `Consulta Escritorio`: marca los expedientes.

**Fuera del canon** (T-157, T-158 y T-159):
- `diseno/cap3/diseno.md` (D-25, D-34, C-15, C-17), las fichas `epilogo.md` y `estado-inicial.md`, y las fichas de las reacciones de Cheshire (`diseno/comun/codigo-reaccion-*.md`: `incompleto` y `sobrante` hablan de eslabones): diseno-capitulos;
- `docs/CODIGO-ENCADENADO.md`, `shared/logic/codigo*.twee`, `_datos/codigo/cap3`, `tests/combinaciones/capitulo-3.json` y `tools/test_codigo.py`: arquitectura;
- `shared/comun/codigo_reacciones.twee` y los pasajes del cap. 3: implementacion;
- `web/` (el lector de Jorge lleva el código de un capítulo a otro): aviso a Jorge en T-158.

## Informe de revisión
### A2 de la versión 1
A2, 2026-12-16, sesión distinta de A1 (subagente).

**VEREDICTO:** REVISAR. El mecanismo (registro que solo crece, C y A sin cambios) es sólido y mejor que la cadena, pero la tabla del cap. 3 pierde estado del cap. 2 que el canon ya obliga a leer después (D-15, M-15, la sombra), deriva mal una posición y la lista de cambios de la Biblia está incompleta. Se arregla sin tocar la idea: reformular la tabla y las reglas 3 y 4 antes de A3.

| Control | Semáforo | Evidencia | Sugerencia mínima |
|---|---|---|---|
| C1 Canon | AVISO | (1) La propuesta borra la regla 4 porque «cada dato está una sola vez», y no es cierto: la posición 6 («no llegó al patio») repite la 4 (puerta); Derek «le ofreció el sándwich» exige Justin «le pagó el sándwich» (`Cafetería Cola` da el sándwich, `Patio Deportista` solo lo ofrece si lo lleva); dibujo «sí» exige Justin «lo vio»; cuchillo «perdido» exige Verdad ≥ 1 (14 combinaciones, `decisiones.md`). Si la PALABRA del cap. 3 sigue siendo una de las 14, además repite Verdad, cuchillo y dibujo. (2) La regla 3 («posiciones que faltan = `desconocido`») choca con la decisión del autor de 2026-11-10: con un código incompleto «solo se puede reintentar» (`docs/CODIGO-ENCADENADO.md`, reacción `incompleto`). Sin otra pista, un registro al que el jugador le comió una letra se leería como código antiguo y daría estado falso sin avisar. (3) Lista de cambios de la Biblia incompleta (ver abajo) | Sustituir la regla 4 por una regla de coherencia: o una posición no repite otra (quitar «no llegó al patio» o la 4) y las combinaciones imposibles dan `erroneo`, o se dice qué manda. Que la PALABRA identifique el capítulo y la versión, y que la longitud esperada salga de ella: más corto que eso = `incompleto`; `desconocido` solo para versiones antiguas reales |
| C2 Cronología y conocimiento | AVISO | Posición 5: «Valerie… `biblioteca` (la ve en la primera visita)». En la fuente la primera visita de `Biblioteca` es el carrito y la recepcionista; a la chica pelirroja solo la ve en `Biblioteca Pasillos`, opcional, que pone `acertijo` a encontrado. Con `biblioteca` visitada, el registro diría que la vio cuando no la vio. Las demás derivaciones cuadran: Justin sale en la primera visita de `Cafetería` y paga en `Cafetería Cola` (`cafeteria`, `cola`); Derek, de `deportista` y la salida | Valerie = `acertijo` distinto de sin_encontrar (sin clave nueva) |
| C3 Reglas del mundo | OK | M-04 «Cómo aparece dentro de la ficción»: un solo código, completo, en el epílogo; la condición 7 lo mantiene. M-05, M-08 y D-27 no cambian (C y A igual). | Que el texto de M-04 diga que el registro también va «sin partir» y que el «_» siga distinguiéndose del «-» (RED-HANDED) |
| C4 Estado y decisiones | BLOQUEA | El registro del cap. 3 sustituye la cadena, así que desde el cap. 4 **se pierde todo el eslabón del cap. 2** (`encuentro`, `herida`, `cuchillo`, `cheshire`), y la propia regla 4 de la propuesta dice que un dato no guardado «no se recupera nunca». El canon ya lo necesita: D-15 (cicatriz reciente «si usó el cuchillo en el cap. 2 o si hirió a Marta») y M-15; la posición 2 junta aceptado y utilizado del cap. 2 en «guardado», y sin_ofrecer, rechazado y **entregado** (Cheshire tiene el cuchillo) en «nunca». La sombra de los caps. 4-7 es la mujer (borrador, «La sombra», ACORDADO), y sus atisbos del cap. 3 dependen de `encuentro`; también se pierde que la mujer hirió a Samantha (`herida`) o que Samantha la hirió a ella. Además, la combinatoria no baja: el registro del cap. 3 admite hasta 2·4·2·2·2·4·3·2 = 1536 valores (×16 con C y A), más que las 782 que se citan; lo que mejora es que cada posición se lee sola | Añadir al registro del cap. 3 las dimensiones del cap. 2 como hechos (al menos `encuentro`, `herida`, `cuchillo` con sus 5 valores, `cheshire`), con un valor `desconocido` **escrito** para quien entró con UNKNOWN (la regla 3 solo cubre posiciones que faltan, no valores desconocidos dentro del código). Reescribir el porqué «Crecimiento» en términos de lectura, no de combinaciones |
| C5 Spoilers | AVISO | M-11 «totalmente oculta»: la posición 1 es un contador de 0 a 6 que cambia siempre en el mismo sitio y en el mismo sentido. Si arquitectura usa letras en orden (A-G o similar), es un marcador legible para quien compare dos partidas. MUJ-07 (AVISO aceptado): un registro que anota a Valerie, Derek y Justin es más «diario» de lo que hizo Samantha que una palabra; en letras sin sentido apenas se nota | Condición 7: el carácter de la Verdad, sin orden alfabético ni numérico (tabla barajada, o mezclado con otra posición). Mantener letras, no dígitos (de acuerdo con la lectura del editor) |
| N1 Tópico | OK | Es una regla del juego; no añade recurso de terror. Los arañazos ya eran canon (MUJ-07) | — |
| N2 Credibilidad | OK | Nadie actúa distinto: la mujer araña lo que ya arañaba | — |
| N3 Deus ex machina | OK | No resuelve ningún conflicto | — |
| N4 Siembra y pago | AVISO | Lo sembrado en el cap. 2 que la cadena llevaba al final (KNIFE, el cuchillo entregado, haber visto a la mujer) se queda sin destino desde el cap. 4 (ver C4). Lo que sí gana: el dibujo, la salida y los tres jóvenes de H-09 llegan a los caps. 4-7 (borrador: Valerie y Derek en los caps. 5-6) | Lo mismo que C4. Y que el diseño del cap. 3 diga qué datos del cap. 3 **no** guarda y por qué (`acertijo` preguntado a Cheshire, expediente leído a medias, encuentros con Marta, `cheshire_207`), para que «registrar de más» sea una decisión escrita y no un olvido |
| N5 Misterio | OK | El registro no explica nada en pantalla y M-04 prohíbe explicar los eslabones | — |
| N6 Agencia | OK | Más decisiones con consecuencias posibles más adelante | — |
| N7 Ritmo y tono | AVISO | «Longitud fija para el jugador» solo vale para las piezas: el registro crece en cada capítulo (8 al salir del cap. 3, bastantes más en el 6) y se copia a mano sin suma de control (`docs/CODIGO-ENCADENADO.md` §9). Una letra mal copiada en una posición válida cambia el estado sin que nadie lo note | Pedir a arquitectura un alfabeto sin confusiones al copiar (I/L/1, O/0, etc.) y valorar un carácter de control al final del registro |
| N8 Sensibilidad | AVISO | Una cadena de letras al azar escrita por la mujer puede formar palabras reales (y en un juego sobre autolesión, alguna desafortunada) que el lector leería como mensaje | Condición 7: alfabeto o tabla que no forme palabras (por ejemplo, sin vocales) o comprobación de subcadenas prohibidas en los tests |

**QUÉ ABRE / QUÉ CIERRA:** no abre ni cierra hilos. Afecta al pago de H-11 (Cheshire pide el código; sin cambio) y a lo que pueden pagar los caps. 4-7 de H-09 (Valerie, Derek, Justin) y de la mujer como sombra (MUJ-05, MUJ-07), que hoy depende de `encuentro` del cap. 2.

**ALTERNATIVAS:** N1 y N3 son OK. Para el bloqueo de C4, dos salidas:
1. Copiar al registro del cap. 3 las dimensiones del cap. 2 como hechos (posiciones nuevas, con `desconocido` escrito para UNKNOWN). Es lo más fiel a «registrar de más».
2. Guardar solo lo que el canon ya lee (una posición de estado «herida reflejada / cicatriz» que acumule cap. 2 y cap. 3, D-15, y `encuentro`), y descartar por escrito lo demás del cap. 2. Más corto, pero contradice el porqué del autor.

**CAMBIOS DE CANON QUE IMPLICARÍA** (además de los de la lista de la propuesta, que se quedan corta):
- `decisiones.md`:
  - la entradilla («Qué codifica cada eslabón del código encadenado»);
  - regla 2: «las decisiones de los eslabones anteriores no se vuelven a contar» tiene que decir que los hechos del registro que ya están en la afinidad (salida, deportista; D-26) **no** vuelven a moverla;
  - regla 5: «se arrastra por toda la cadena» y cómo se escribe `desconocido` dentro del registro;
  - «No entran en el eslabón del cap. 3»: hoy excluye la salida y el deportista, que pasan a las posiciones 4 y 6;
  - el porqué de «nunca» cita la regla 4, que desaparece;
  - la tabla de las 14 palabras está indexada por `fragmentos`, cuchillo y dibujo: si la PALABRA sigue así, repite el registro (C1);
  - la fila `verdad` de «Estado dentro de un capítulo» («cruza en `fragmentos` de cada palabra»);
  - el título «Eslabones de estado».
- `mundo.md`: M-04 entero, también «Cómo aparece dentro de la ficción» («con los «_»… sin repetir ningún eslabón») y su porqué («no se pierde información de capítulos anteriores», que con la propuesta tal cual deja de ser verdad); M-08, «Entre capítulos viaja el tramo» («basta un eslabón A»).
- `mujer-planta3.md`: MUJ-07, como dice la propuesta.
- `hilos.md`, `contexto-minimo.md`, `cheshire.md` (CHE-08): nada (solo dicen «código»).

**PASAJES YA ESCRITOS QUE HABRÍA QUE CORREGIR:** `Epílogo` (genera el formato nuevo), `Salida Puerta` y `Salida Patio` (si la salida se guarda en una clave), `Consulta Escritorio` (hoy `lee: — | escribe: —`). Fuera de pasajes, y fuera del canon: además de lo que lista la propuesta, las fichas y textos de las reacciones de Cheshire (`diseno/comun/codigo-reaccion-*.md`, `shared/comun/codigo_reacciones.twee`: `incompleto` y `sobrante` hablan de eslabones), las fichas `diseno/cap3/fichas/epilogo.md` y `estado-inicial.md`, C-15 y C-17 de `diseno/cap3/diseno.md`, `_datos/codigo/cap3` y `tests/combinaciones/capitulo-3.json`. Se apuntan para T-157 y T-158; no se tocan aquí.

**PREGUNTAS PARA EL AUTOR:**
1. ¿Se copian al registro las dimensiones del cap. 2 (`encuentro`, `herida`, `cuchillo` con entregado y utilizado, `cheshire`)? Sin ellas, desde el cap. 4 no se puede saber si hay cicatriz por el cap. 2 (D-15), si Cheshire tiene el cuchillo ni si Samantha ya había visto a la mujer que la perseguirá.
2. ¿La PALABRA del cap. 3 sigue siendo una de las 14 (que ya dicen Verdad, cuchillo y dibujo) o pasa a ser otra cosa? Si sigue, ¿qué manda si la PALABRA y el registro se contradicen?
3. Un registro más corto de lo que corresponde a su PALABRA, ¿es `incompleto` (solo reintentar, como hoy) o un código antiguo con `desconocido`? ¿Cómo se distinguen?
4. ¿Se quita «no llegó al patio» de la posición 6 (ya está en la 4) o se quita la posición 4?
5. Si las vistas previas del cap. 3 (Netlify) enseñaban ya el código de la cadena, ¿confirmas que no hay que aceptar esos códigos en el cap. 4?

### A2 de la versión 2
A2 de la versión 2, 2026-12-16, sesión distinta de A1 y de la A2 anterior (subagente).

**Hallazgos de la A2 v1:**

| Hallazgo v1 | Estado en la v2 | Evidencia |
|---|---|---|
| C1 (1) datos repetidos; regla 4 de la v1 | resuelto | Regla 3 («el estado se guarda tal cual»); Derek ya no lleva «no llegó al patio» (posición 10); las combinaciones imposibles se aceptan por escrito («No se validan una a una»); si la PALABRA y el registro chocan, «manda el registro» (regla 4) |
| C1 (2) `incompleto` frente a `desconocido` | parcialmente | La regla 6 distingue por versión, pero no dice cómo «la PALABRA dice cuál», y choca con la regla 1 cuando se republica un capítulo que ya tiene otro detrás (ver C4) |
| C1 (3) lista de cambios de la Biblia | parcialmente | Recoge casi todo lo que pedía la A2 v1. Faltan el título «Eslabón del cap. 2» y su columna «dónde se usa» (hoy solo «cap. 3: …», y ahora esos datos se leen desde el cap. 4: D-15), el título «Estado dentro de un capítulo (no es un eslabón)» y la segunda «cadena» de MUJ-07 con su porqué (ver C1) |
| C2 Valerie | resuelto | Posición 9 = `acertijo`: pasa a encontrado en `Biblioteca Pasillos` (`biblioteca.twee`) y a preguntado en `Escalera` (`escalera.twee`) |
| C3 «sin partir» y «_» frente a «-» | resuelto | Regla 11, último punto |
| C4 (BLOQUEA) se pierde el cap. 2 | resuelto | Posiciones 4-7 con los valores de «Eslabón del cap. 2» más `desconocido` (regla 7). Con UNKNOWN, `_frag/cap3/estado_inicial` da cuchillo «nunca» (`inicio.twee`), así que la posición 2 nunca es desconocida. El porqué ya no promete menos combinaciones |
| C5 la Verdad legible | parcialmente | Tabla barajada en el registro (regla 10), pero la PALABRA del cap. 3, si siguen las 14, sigue indexada por `fragmentos` (ver C5) |
| N4 lo que no se guarda | resuelto | «Lo que el cap. 3 no guarda, y por qué», con las candidatas `cheshire_hall` y `habitacion_207` para T-157 |
| N7 copia sin control | resuelto | Regla 5 (carácter de control) y regla 11 (sin confundibles); quedan detalles del alfabeto (ver N7) |
| N8 palabras reales | parcialmente | Sin vocales (regla 11), pero quedan la Y y las siglas sin vocal (ver N8) |
| Preguntas 1-5 | respondidas | «Cambios tras la A2» y regla 12 |

**VEREDICTO:** ACEPTAR CON CAMBIOS. El bloqueo de la v1 está resuelto y cada posición del cap. 3 sale de una clave real. Antes de A3 hay que precisar cómo conviven las reglas 1 y 6 cuando cambia una versión, decidir si la PALABRA del cap. 3 sigue dependiendo de la Verdad y completar la lista de la Biblia. Nada de esto toca la idea.

| Control | Semáforo | Evidencia | Sugerencia mínima |
|---|---|---|---|
| C1 Canon | AVISO | (1) La regla 4 se titula «La PALABRA no se lee», y M-04 dice que las palabras «se tienen que "leer" como resumen del capítulo»: misma palabra, dos sentidos (el lector frente al juego). (2) MUJ-07 [CANON] justifica «parecen formar una palabra» con «como la cadena no tiene espacios». Con 13 consonantes en medio (`MARKS_KQBTHRWXPNZDM_2_WIND`), eso ya no se sostiene igual, y la lista dice «sin cambio de sentido». El texto del `Epílogo` y la ficha `epilogo.md` usan la misma frase. (3) Lista incompleta (ver la tabla de arriba). La regla 9 sí cuadra con la regla 2 de `decisiones.md`: la salida y Derek (D-26) se guardan, pero no vuelven a mover la afinidad | Retitular la regla 4: «El juego no saca estado de la PALABRA». Reescribir el porqué de MUJ-07, no solo su palabra «cadena» (ver la pregunta 5). Añadir a la lista los tres puntos que faltan |
| C2 Cronología y conocimiento | OK | Las 12 posiciones salen de claves reales y alcanzables. Verdad: `$estado's verdad` (`Expediente`). Cuchillo: D-34 (`inicio.twee`). Acertijo: `biblioteca.twee` y `escalera.twee`. Derek: `patio.twee`; en `Patio`, Samantha siempre lo ve caer, así que «sin_ayudar» con salida por el patio es «lo vio y no lo ayudó». Justin: `cafeteria` y `cola` (pendiente o hecha). Cap. 2: `$estado's heredado's cap2`. Claves nuevas: la salida, que es implementable en el enlace, y `Consulta Escritorio`, que solo se alcanza por enlaces y admite una guarda de primera vez | — |
| C3 Reglas del mundo | OK | M-04 «Cómo aparece dentro de la ficción»: la regla 11 conserva «una sola vez, completo, sin partir» y el «_» distinguible. M-05, M-08 y D-27 no cambian (C y A igual; regla 10). M-11, «Consecuencia para el contrato de estado» (0-6), encaja con la posición 1 | — |
| C4 Estado y decisiones | AVISO | (1) **Las reglas 1 y 6 chocan al republicar.** Las posiciones son globales («cada posición es siempre el mismo dato, de cualquier capítulo»), y un dato nuevo va «al final». Si el cap. 3 publica una versión 2 con una posición 13 cuando el cap. 4 ya existe, la 13 del cap. 3 y la primera del cap. 4 son el mismo sitio. El cap. 4 tendría que mover sus posiciones, y eso es reordenar. (2) La regla 6 dice que «la PALABRA dice» la versión, pero no cómo. Si la PALABRA resume el recorrido (M-04), cada versión que cambie la longitud necesita un juego nuevo de palabras sin repetir (hoy, 14), justo lo que la propuesta quería evitar. Con la regla 1, en cambio, la longitud ya identifica la versión de forma única. (3) La regla 1 protege las posiciones, no los valores: si una versión cambia el significado de un carácter dentro de una posición, la misma longitud tiene dos lecturas. (4) Una letra perdida que dé la longitud de una versión anterior solo la detecta el control con probabilidad 1 − 1/k (k = tamaño del alfabeto, unos 14-19) | Elegir entre las alternativas de abajo y escribirlo en la regla 1. Añadir que el significado de un carácter, una vez publicado, no cambia; los valores solo se añaden. Si la PALABRA no hace falta para la versión, quitarle ese papel en la regla 4 |
| C5 Spoilers | AVISO | M-11, «Totalmente oculta». La regla 10 baraja la Verdad dentro del registro, pero la propia propuesta deja como PALABRA del cap. 3 «la tabla de las 14 palabras, o las que elija el autor en T-157», y esas 14 están indexadas por `fragmentos` (`decisiones.md`: UNARMED/PAST, SKETCH/PORTRAIT…). Junto al registro, la palabra dice lo que el registro esconde. Es heredado (las 14 ya eran canon), pero la regla 10 pierde su sentido si no se toca | Que la PALABRA del cap. 3 no dependa de la Verdad (por ejemplo, solo del cuchillo y el dibujo, o de otras posiciones), o aceptar por escrito que la palabra la deja ver (ver la pregunta 3) |
| N1 Tópico | OK | Regla del juego, sin recurso de terror nuevo | — |
| N2 Credibilidad | OK | La mujer araña lo que ya arañaba (MUJ-07) | — |
| N3 Deus ex machina | OK | No resuelve ningún conflicto | — |
| N4 Siembra y pago | OK | Lo sembrado en el cap. 2 (posiciones 4-7) y en el cap. 3 (dibujo, salida, H-09) tiene ahora un sitio para pagarse en los caps. 4-7. Lo que no se guarda está escrito y razonado (regla 8) | — |
| N5 Misterio | OK | El registro no se explica (M-04); con la Verdad barajada, comparar códigos no la delata | — |
| N6 Agencia | OK | Más decisiones con consecuencias posibles más adelante | — |
| N7 Ritmo y tono | AVISO | (1) La regla 5 queda bien justificada frente a `docs/CODIGO-ENCADENADO.md` §9: sus dos motivos eran la legibilidad, que el registro ya no tiene, y aceptar los códigos inventados, que se mantiene («un código inventado a propósito se acepta»). Pero el control solo cubre el registro: un 2 copiado como 3 en C sigue cambiando la cordura sin avisar, como hoy. Meter C y A en el cálculo no cuesta nada. (2) Cheshire, con `erroneo`: la reacción común no señala la parte que falla (`codigo-reaccion-erroneo.md`: «Decir… cuál de las partes falla» está prohibido). El añadido del cap. 4 solo podría decir «la parte del medio» (`erroneos` = pieza 2), nunca qué letra; el lector tiene que copiar el registro entero otra vez. Es aceptable, pero arquitectura tiene que fijar qué vale `erroneos` cuando falla el control. (3) Alfabeto: quitar las vocales y la L deja 20 consonantes (19 sin la Y). Si además se quitan las que se confunden con cifras o entre sí con letra arañada (S/5, Z/2, B/8, G/6, Q/O), quedan 14. Hacen falta 7 caracteres para la Verdad (0-6) y 6 para el cuchillo del cap. 2, más el de `desconocido` si es único: sobra sitio. El «_» se mantiene distinguible, porque ningún carácter del registro es «_» ni «-» | Calcular el control sobre REGISTRO, C y A. Que la regla 11 cite también S, Z, B, G y Q como candidatas a quitar (lo decide arquitectura). Que `erroneos` señale el registro entero cuando falla el control |
| N8 Sensibilidad | AVISO | «Sin vocales» no evita todo. La Y hace de vocal en inglés (CRY, DRY, SHY), y hay siglas sin vocal que, en un juego sobre autolesión, se leen solas: KMS y KYS («kill myself», «kill yourself» en la jerga de internet). La A2 v1 ya proponía como alternativa una comprobación de subcadenas prohibidas | Quitar la Y del alfabeto y añadir a `tools/test_codigo.py` una lista de subcadenas prohibidas (KMS, KYS…), comprobada con todos los registros generables |

**QUÉ ABRE / QUÉ CIERRA:** no abre ni cierra hilos. Hace posible pagar en los caps. 4-7 lo del cap. 2 (la mujer como sombra, MUJ-05; D-15, M-15) y H-09 (Valerie, Derek, Justin). H-11 (Cheshire pide el código) no cambia.

**ALTERNATIVAS (C4, reglas 1 y 6; N1 y N3 son OK):**
1. **Congelar el registro de un capítulo cuando se publica el siguiente.** Desde entonces, el capítulo solo puede corregir texto, no añadir posiciones. Un dato olvidado lo guarda el capítulo siguiente si lo puede deducir; si no, se pierde, y la regla 8 lo tiene en cuenta. Las posiciones siguen siendo globales, la longitud identifica la versión y la PALABRA queda solo para el lector.
2. **Registro por bloques de capítulo.** Cada capítulo tiene su bloque, que solo crece por su final, y quien lee conoce la longitud de cada bloque en cada versión. Admite republicar cualquier capítulo, pero las posiciones dejan de ser globales (la regla 1 se reescribe), y hace falta saber dónde empieza cada bloque: la PALABRA no basta.

**CAMBIOS DE CANON QUE IMPLICARÍA** (además de la lista de la propuesta):
- `decisiones.md`:
  - el título «Eslabón del cap. 2» y su columna «dónde se usa», que tiene que añadir las posiciones 4-7 y su lectura desde el cap. 4;
  - el título «Estado dentro de un capítulo (no es un eslabón)»;
  - la regla 1 del registro: que los valores de una posición no cambian de significado (C4).
- `mundo.md`: M-04, el alfabeto (sin Y) y las subcadenas prohibidas, si el autor las acepta (N8).
- `mujer-planta3.md`: MUJ-07, el porqué de «parecen formar una palabra», no solo «cadena» (C1).

**PASAJES YA ESCRITOS QUE HABRÍA QUE CORREGIR:** los de la propuesta (`Epílogo`, `Salida Puerta`, `Salida Patio`, `Consulta Escritorio`). Además, según la pregunta 5, la frase «parecen formar una palabra» del `Epílogo` y de su ficha. Fuera de pasajes, y fuera del canon: la lista de la propuesta cita «`incompleto` y `sobrante` hablan de eslabones», pero en `diseno/comun/` no hay ficha de `incompleto` (en el cap. 3 no se puede producir), y la de `sobrante` habla de «partes» y de «en el cap. 3, más de una palabra». Habrá que ampliarla para un registro más largo, y crear la de `incompleto` para un registro más corto (T-157 y T-158). No se tocan aquí.

**PREGUNTAS PARA EL AUTOR:**
1. Si un capítulo ya tiene otro publicado detrás, ¿puede añadir posiciones al registro? ¿Alternativa 1 (congelar) o 2 (bloques por capítulo)?
2. ¿La versión se saca de la longitud del registro (más el control), o la PALABRA tiene que identificarla? En el segundo caso, cada versión que cambie la longitud necesita palabras nuevas que no repitan las anteriores.
3. La PALABRA del cap. 3, ¿sigue indexada por la Verdad (PAST frente a UNARMED), aunque el registro la esconda?
4. ¿Se quita también la Y del alfabeto y se prueban subcadenas prohibidas (KMS, KYS…)? ¿Se mete C y A en el carácter de control?
5. MUJ-07: con un registro de consonantes, ¿los arañazos siguen «pareciendo una palabra», o cambia la frase del `Epílogo` (por ejemplo, a que parecen escritura)?

## Decisión
**Aceptada** por el autor (2026-12-16), en su versión 3, con las respuestas a las dos revisiones A2 ya incorporadas. No quedan AVISOS por aceptar: los de la segunda A2 se resolvieron en la versión 3.

## Cambios en la Biblia (A3, al integrar; hecha el 2026-12-16)
- [x] `mundo.md`:
  - **M-04 entero:**
    - el código en cuatro piezas desde la salida del cap. 3, con las reglas del registro y un ejemplo nuevo;
    - «Cómo aparece dentro de la ficción»: completo y sin partir, «_» distinguible de «-», el registro sin vocales;
    - su porqué: «no se pierde información de capítulos anteriores» pasa a ser cierto por la regla 8, no por la cadena;
    - *Historia:* la cadena (2026-11-09 a 2026-12-16) y por qué se dejó.
  - **M-08,** «Entre capítulos viaja el tramo»: «basta un eslabón A» pasa a ser «basta la pieza A».
- [x] `decisiones.md`:
  - **la entradilla** («qué codifica cada eslabón del código encadenado»);
  - **«Formato y orden de los eslabones»** pasa a ser «Formato del código», con las reglas del registro;
  - **regla 1 (Verdad):** se lee de la posición 1;
  - **regla 2:** los hechos del registro que ya están en la afinidad o la cordura no las vuelven a mover;
  - **regla 4:** «manda el último eslabón» pasa a ser «la PALABRA no transmite estado; manda el registro». «No hay suma de control» pasa a ser el carácter de control, que cubre el registro, C y A;
  - **regla 5:** `desconocido` dentro del registro (su carácter propio) y en las posiciones que faltan a un código antiguo; «se arrastra por toda la cadena» pasa a ser «se copia en su posición»;
  - **«Eslabón del cap. 3»** pasa a ser «PALABRA y registro del cap. 3»:
    - la tabla de las 14 palabras, o las que elija el autor en T-157, sin valor de lectura;
    - la tabla de posiciones de arriba;
    - el porqué de «nunca» sin citar la regla 4;
  - **«No entran en el eslabón del cap. 3»** pasa a ser «Lo que el cap. 3 no guarda» (la lista de arriba); la salida y el deportista ya entran;
  - **«Eslabones de estado»** pasa a ser «Piezas de estado (C y A)», sin cambio de contenido;
  - **«Eslabón del cap. 2»:** se queda como entrada al cap. 3 (título y tabla), y su columna «dónde se usa» añade «registro del cap. 3, posiciones 4-7»;
  - **«Estado dentro de un capítulo (no es un eslabón)»:** el título pasa a «(no viaja en el código)»;
  - **la fila `verdad`** de «Estado dentro de un capítulo»: «cruza en la posición 1 del registro».
- [x] `mujer-planta3.md` MUJ-07: «la cadena entera del código de salida» pasa a ser «el código de salida entero», y su porqué: los arañazos «parecen formar una palabra» porque el código entero es una tira sin espacios; el registro, sin vocales, no se lee como mensaje. El texto del `Epílogo` no cambia.
- [x] `hilos.md`, `contexto-minimo.md`, `cheshire.md` (CHE-08): nada (solo dicen «código»).

*Nota de la A3:* el título «Eslabón del cap. 2» se queda (es la entrada al cap. 3). Ningún pasaje escrito cambia por el canon. Los cambios del cap. 3 (`Epílogo`, salidas, `Consulta Escritorio`) son T-157, T-158 y T-159.

*Nota posterior (T-160, 2026-12-16):* en T-157 el autor mantuvo las 14 palabras del cap. 3 como PALABRA y añadió al registro las posiciones 13 (`cheshire_hall`) y 14 (`habitacion_207`). Están en `decisiones.md`.
