---
id: P-003
titulo: Código entre capítulos con registro posicional (sustituye la cadena de M-04)
estado: borrador   # A1 hecha (T-156, 2026-12-16); falta A2 en otra sesión y la decisión del autor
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
<!-- A2, en otra sesión -->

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
