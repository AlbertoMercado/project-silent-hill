---
id: P-003
titulo: Código entre capítulos con registro posicional (sustituye la cadena de M-04)
estado: en-revision   # A1 hecha (T-156, 2026-12-16); A2 hecha (2026-12-16); falta la decisión del autor
tipo: idea
personajes: [cheshire, mujer]
lugares: []
afecta: [cap3 Epílogo, cap3 Salida Puerta, cap3 Salida Patio, cap3 Consulta Escritorio]
---
<!-- T-156. Recoge lo que el autor decidió el 2026-12-16 en el brainstorming de los caps. 4-7 (detalle y recorrido de la decisión en `diseno/_borrador-estructura-caps4-7.md`, «Código entre capítulos»). La idea de partida es de Jorge (resumen del estado en vez de cadena). Las lecturas del editor van marcadas como tales. -->

## Propuesta (qué se añade o decide)

**Desde la salida del cap. 3, el código deja de encadenar una palabra por capítulo** (M-04). Pasa a ser un resumen del estado que **se reemplaza** en cada capítulo:

```
PALABRA_REGISTRO_C_A          (ejemplo orientativo: MARKS_KQBTAH_2_WIND)
```

| Pieza | Qué es | Cambia respecto a hoy |
|---|---|---|
| PALABRA | la palabra del capítulo que **acaba de terminar**. Se «lee» como resumen de ese capítulo, y la eligen el autor y el capítulo, como ahora | ya no se acumulan las de los capítulos anteriores |
| REGISTRO | una cadena en la que **cada posición es siempre el mismo dato**, de cualquier capítulo | nueva |
| C | cordura al terminar el capítulo, del 1 al 4 (M-05) | igual |
| A | palabra del tramo de afinidad: RAIN, FOG, WIND, SNOW (M-08) | igual |

**Reglas del registro:**
1. **Solo crece.** Un dato nuevo es una posición nueva al final. Las posiciones nunca se reordenan ni se reutilizan, aunque un dato deje de leerse.
2. **Dos clases de posición:**
   - **hecho**, que nace en un capítulo y no cambia (por ejemplo, si vio a Valerie en el cap. 3);
   - **estado**, que cualquier capítulo posterior puede actualizar (la Verdad, el cuchillo, el dibujo).

   Cada posición se declara de una de las dos clases.
3. **Códigos más cortos:** las posiciones que le faltan a un código antiguo valen `desconocido`, y el capítulo que las lee les da un valor neutro (regla 5 de `decisiones.md`, que se mantiene).
4. **Registrar de más.** Al publicar un capítulo, su registro guarda todo lo que pueda importar después, aunque hoy no lo lea nadie. *Porqué (autor):* los caps. 4-7 son borradores, y un dato que no se guardó en un capítulo publicado no se recupera nunca.
5. **Dónde va cada decisión** (cada `diseno.md` la clasifica):
   - si solo la usa su propio capítulo, no viaja;
   - si la puede leer un capítulo posterior, va al registro;
   - si ya está dentro de la afinidad o la cordura, no hace falta guardarla aparte, salvo que se quiera conocer el hecho concreto.
6. **Lo que el registro no puede dejar ver:**
   - la Verdad es totalmente oculta (M-11), así que su posición no puede ser un número legible;
   - la afinidad sigue viajando solo en A (D-27).
7. **Forma de cada carácter:** la fija arquitectura, con estas condiciones:
   - mayúsculas, sin espacios ni «_», y un solo carácter por posición;
   - que se copie bien a mano;
   - que el código siga cumpliendo el apartado de M-04 sobre cómo aparece dentro de la ficción.

**Del cap. 2 al 3 no cambia nada:** el código para empezar el cap. 3 sigue siendo la palabra del cap. 2 (sus 20 palabras y UNKNOWN).

**Registro que escribe el cap. 3** (lista aceptada por el autor, 2026-12-16; posiciones en este orden):

| Pos. | Dato | Clase | Valores | De dónde sale (diseño del cap. 3) |
|---|---|---|---|---|
| 1 | Verdad (fragmentos leídos en total) | estado | 0-6 (en el cap. 3, 0 o 1) | `$estado's verdad` |
| 2 | Cuchillo | estado | nunca, guardado, usado, perdido | `cuchillo` (D-34), como hoy P3 |
| 3 | Dibujo felino | estado | no, sí (desde el cap. 4: también dado, negado…, lo fija ese diseño) | inventario, como hoy P3 |
| 4 | Salida del cap. 3 | hecho | puerta, patio | **clave nueva** (`Salida Puerta`, `Salida Patio`) |
| 5 | Valerie | hecho | no la vio, la vio | `biblioteca` (la ve en la primera visita) |
| 6 | Derek | hecho | no llegó al patio, le ayudó a levantarse, le ofreció el sándwich, fue directa con Cheshire | `deportista` y la salida |
| 7 | Justin | hecho | no lo vio, lo vio, le pagó el sándwich | `cafeteria` y `cola` (que cogiera el dibujo ya está en la 3) |
| 8 | Expedientes del escritorio | hecho | no los leyó, los leyó | **clave nueva** (`Consulta Escritorio`) |

*Lectura del editor:* la posición 1 es la suma de la Verdad, no los fragmentos de un capítulo. Al ser un estado, el capítulo que la lee no tiene que sumar nada, y desaparece la regla 1 de `decisiones.md` (sumar `fragmentos` de cada palabra).

## Por qué (qué problema resuelve)

- **Crecimiento:** con la cadena, el código para empezar el cap. 4 ya admitía 782 combinaciones, y cada capítulo las multiplicaba por las suyas. Cada capítulo tenía que aceptar y probar todo el pasado.
- **Lo que se lee y lo que viaja:** desde el cap. 4 nadie lee el eslabón del cap. 2, pero viajaba hasta el final. Con el registro solo viaja lo que se ha decidido guardar.
- **Flexibilidad:** añadir un dato es añadir una posición. No hay que inventar una palabra por combinación ni rehacer tablas.
- **Longitud fija para el jugador:** cuatro piezas desde el cap. 4 hasta el final. El registro sí se alarga poco a poco (unas 8 posiciones al salir del cap. 3).
- **Momento:** el cap. 3 no está en producción, así que su código de salida cambia sin códigos de jugadores que mantener (autor, 2026-12-16).
- *Descartado (autor, en la misma sesión):*
  - **la cadena actual;**
  - **una sola palabra de resumen,** que exigiría miles de palabras para entrar en el cap. 7;
  - **ranuras de palabras por tema** (Verdad, Objetos, Personas), porque cada dato nuevo obliga a rehacer una tabla de palabras.

## Qué abre y qué cierra (hilos)

- No abre ni cierra hilos narrativos (H-xx): es una regla del juego, no de la historia.
- **Lectura del editor, a revisar en A2 (C5 y MUJ-07):** en el epílogo del cap. 3, los arañazos de la mujer «parecen formar una palabra». Con un registro de **dígitos**, el código se parecería más a una contraseña que a una palabra. Con **letras**, se sigue leyendo como un conjunto de palabras. Recomiendo pedir a arquitectura letras (condición 7).
- **Lectura del editor (M-04):** se pierde la idea de que el código entero es un pequeño diario del recorrido (KNIFE_MARKS…). Queda en parte con la PALABRA del último capítulo. El autor lo aceptó al adoptar la propuesta.

## Dependencias

**Canon que da por supuesto:**
- M-04: el código aparece una sola vez, completo, al final del epílogo y dentro de la ficción;
- M-05 y M-08: C y A, sin cambios;
- M-11: la Verdad en orden fijo y oculta;
- D-27: la afinidad, oculta;
- reglas 2, 3 y 5 de `decisiones.md`.

**Pasajes ya escritos que cambian** (cap. 3, no publicado en producción):
- `Epílogo`: genera el formato nuevo;
- `Salida Puerta` y `Salida Patio`: guardan la salida;
- `Consulta Escritorio`: marca los expedientes.

Son T-157 (diseño), T-158 (arquitectura) y T-159 (implementación).

**Fuera del canon:**
- `docs/CODIGO-ENCADENADO.md` y `shared/logic/codigo*.twee`: arquitectura;
- `diseno/cap3/diseno.md` (D-25, D-34): diseno-capitulos;
- `web/` (el lector de Jorge lleva el código de un capítulo a otro): aviso a Jorge en T-158.

## Informe de revisión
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

## Decisión
<!-- autor -->

## Cambios en la Biblia (A3, al integrar)
- [ ] `mundo.md` M-04: el código en cuatro piezas desde la salida del cap. 3, con las reglas del registro; ejemplo nuevo; *Historia:* la cadena (2026-11-09 a 2026-12-16) y por qué se dejó.
- [ ] `decisiones.md`:
  - «Formato y orden de los eslabones» pasa a ser «Formato del código».
  - La regla 1 (Verdad), en la posición 1 del registro.
  - La regla 4 (manda el último eslabón) desaparece: cada dato está una sola vez.
  - «Eslabón del cap. 3» pasa a ser «PALABRA del cap. 3» (si se queda con las 14 de ahora, lo decide el autor en T-157) más la tabla de posiciones de arriba.
  - «Eslabones de estado» se queda (C y A).
- [ ] `mujer-planta3.md` MUJ-07: «la cadena entera del código de salida» pasa a ser «el código de salida entero» (sin cambio de sentido).
- [ ] `hilos.md`: nada.
