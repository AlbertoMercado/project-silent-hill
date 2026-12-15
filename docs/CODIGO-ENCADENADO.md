# Código encadenado entre capítulos (T-026)

Propuesta de **arquitectura**, con prototipo en `shared/logic/` y prueba en `tools/test_codigo.py`. Parte del canon de `bible/mundo.md`:
- M-04: una palabra por capítulo, unidas por «_».
- M-05: cordura de 1 a 4.
- M-08: afinidad con Cheshire; entre capítulos viaja el tramo.
- M-11: la Verdad son fragmentos que se leen en orden.

Las decisiones del autor de este documento son del 2026-11-10. Lo que dice cada eslabón (sus dimensiones) lo fija diseno-narrativo en `bible/decisiones.md` (T-033). Las palabras las elige el autor (T-032).

## 1. Formato

```
Código para empezar el cap. 3:   P2                    KNIFE
Código para empezar el cap. 4:   P2_P3_C_A             KNIFE_MARKS_2_WIND
Código para empezar el cap. 5:   P2_P3_P4_C_A
```

- **Pn**: palabra del capítulo n. Resume solo las decisiones de ese capítulo y se busca en la tabla de ese capítulo. **No cambia nunca**: cada capítulo añade la suya.
- **C**: cordura al terminar el capítulo anterior, en número (`1` a `4`, M-05). La cordura ya se ve en el HUD, así que el número no revela nada.
- **A**: palabra del **tramo** de afinidad (hostil, recelosa, cómplice o aliada; M-08). Son 4 palabras para todo el juego. Es una palabra y no un número para que la afinidad siga siendo oculta (D-27).
- **C y A se sustituyen en cada capítulo**: el capítulo N quita las dos del final y pone las suyas. Así, la cadena para empezar el capítulo N tiene N − 2 palabras de capítulo, más C y A desde el cap. 4.
- Del cap. 2 al 3 **no viaja estado** (M-08: la afinidad se calcula desde 50 y la cordura sale de la herida, D-03). Por eso el código del cap. 3 es una sola palabra.

- **Si dos eslabones se contradicen, manda el último que transmite el dato** (`bible/decisiones.md`, regla 4). Puede pasar con un código escrito a mano, porque no hay suma de control (§9). Ejemplo: el cap. 2 dice `cuchillo` = `rechazado` y el cap. 3 dice `cuchillo` = `usado` (no se puede usar un cuchillo que no se tiene). Lo que se lea del cuchillo desde el cap. 4 sale del eslabón del cap. 3; el del cap. 2 solo lo lee el cap. 3, que no tiene otro. Quien lea una dimensión que esté en varios eslabones la busca **del último hacia atrás** en `$estado's heredado` y se queda con el primero que no sea `desconocido`. Hoy ningún pasaje lo necesita: el cap. 3 solo lee el cap. 2 y nadie lee todavía el cap. 3.

*Decidido por el autor (2026-11-10):* dos eslabones de estado, uno de cordura (1-4) y otro de afinidad (palabra por tramo).

## 2. Normalización y validación

Lo hace `_frag/codigo/comprobar`:
1. **Normalizar.** Se quitan **todos** los espacios (`(str-replaced: whitespace, "", …)`) y se pasa a mayúsculas (`(uppercase:)`). Así, ` knife _ Marks ` vale. Una palabra escrita con un espacio dentro (`MY WAY`) queda como `MYWAY`, que es otra palabra, y sale como error.
2. **Partir.** Se usa `(split: "_", texto + "_")`. El «_» extra es necesario porque `(split:)` descarta el último trozo vacío: sin él, `KNIFE_` daría solo `KNIFE`. Con el truco, `KNIFE_` da dos eslabones (el segundo vacío), `_` da dos vacíos y `A__B` da tres.
3. **Orden esperado.** Para el capítulo N es `cap2 … cap(N−1)`, y además `cordura` y `afinidad` si N ≥ 4.
4. **Comprobar cada eslabón.** Cada uno se busca en su tabla, por posición: `$codigo_tablas's (tabla) contains eslabón`.
5. **Resultado**, por orden de prioridad:

| `$codigo's resultado` | cuándo | ejemplo (empezando el cap. 4) |
|---|---|---|
| `vacio` | no se ha escrito nada (o solo espacios) | `""` |
| `incompleto` | faltan eslabones | `KNIFE` (código antiguo), `KNIFE_MARKS_2` |
| `sobrante` | sobran eslabones | `KNIFE_MARKS_2_WIND_X`; en el cap. 3, el código del cap. 4 |
| `erroneo` | el número cuadra, pero algún eslabón no está en su tabla | `KNIFE_MARKS_5_WIND` (posición 3) |
| `valido` | todo está bien | `KNIFE_MARKS_2_WIND` |

Si el número de eslabones no cuadra, se responde `incompleto` o `sobrante` antes de mirar las palabras: las posiciones están desalineadas y señalar «el eslabón 3 está mal» engañaría.

*Decidido por el autor (2026-11-10):* un código con eslabones de más **es un error**, aunque su principio sea válido.

## 3. Tablas (datos, separados de la lógica)

Todas están en `shared/logic/codigo_datos.twee` y se cargan bajo demanda en `$codigo_tablas` con `_frag/codigo/cargar_tablas`. No llevan `[startup]`, para no añadir variables a los capítulos que no las usan.

| pasaje | contenido |
|---|---|
| `_datos/codigo/comun` | `cordura` (`"1"`…`"4"` → 1…4); `afinidad` (palabra → tramo: RAIN hostil, FOG recelosa, WIND cómplice, SNOW aliada; T-032); `tramo_inicio` (tramo → 25/40/60/75, M-08); `limites` (afinidad inicial 50, cortes de los tramos, Verdad máxima 6) |
| `_datos/codigo/cap2` | primer eslabón: 20 palabras → datamap con `encuentro`, `herida`, `cuchillo`, `cheshire` y `fragmentos` (T-023): las 19 que escribe el Final del cap. 2 cubren una a una las combinaciones alcanzables (§6); UNKNOWN no la escribe ningún Final (solo se teclea como código antiguo, D-02) y no transmite nada. También `afinidad_cap2` (lo que suma o resta cada valor, M-08) y `cordura_cap2` (herida → cordura inicial, D-03) |
| `_datos/codigo/cap3` | segundo eslabón, con las dimensiones de `bible/decisiones.md` (T-033): `fragmentos` 0-1, `cuchillo` al terminar (nunca, guardado, usado, perdido) y `dibujo` (sí, no). Una palabra por cada una de las **14 combinaciones alcanzables** de D-25 (`tests/combinaciones/capitulo-3.json`; «perdido» exige `fragmentos` 1). Palabras elegidas por el autor (T-032, 2026-12-02): UNARMED, SKETCH, RESTRAINT, KEEPSAKE, RED-HANDED, STAINED, PAST, PORTRAIT, SILENCE, SOUVENIRS, DEFENSE, MARKS, DISARMED, TRADE |
| `_datos/codigo/capN` | uno por capítulo; `cargar_tablas` los encuentra por su nombre |

**Reglas de una tabla de capítulo:**
- Las palabras van en mayúsculas, sin «_» ni espacios y sin ser solo un número. El guion vale (MY-WAY).
- Cada fila es un datamap con las **mismas claves**.
- Ninguna palabra se repite entre tablas (cap. 2, cap. 3… y afinidad).
- Cada combinación de decisiones tiene **una sola palabra**. Si tuviera dos, `generar` no sabría cuál elegir y dejaría el código vacío.
- Cada fila lleva `fragmentos`: cuántos fragmentos de la Verdad completos se leyeron en ese capítulo.

`tools/test_codigo.py --estatico` comprueba todo esto (también que ninguna palabra se repite entre tablas) y además que las palabras del Final del cap. 2 estén en la tabla. Esas palabras las saca de `tests/combinaciones/capitulo-2.json` (lo genera `tools/contar_combinaciones.py` jugando el Final), porque desde T-035 el Final ya no tiene un `(cond:)` con las palabras: las genera con `_frag/codigo/generar`.

## 4. Acumulados

| dato | de dónde sale | dónde queda tras `_frag/codigo/aplicar` |
|---|---|---|
| decisiones de cada capítulo anterior | la fila de cada palabra | `$estado's heredado's capN` (datamap) |
| **Verdad** (M-11) | suma de `fragmentos` de todos los eslabones, acotada a 0-6 | `$estado's verdad` |
| **Afinidad** al empezar el cap. 3 | 50 + lo que suman el cuchillo y la actitud de Cheshire en la planta 1 (M-08), acotada a 0-100: entre 35 y 65 | `$estado's afinidad` |
| Afinidad al empezar el cap. 4 o siguientes | eslabón A → tramo → 25, 40, 60 o 75 | `$estado's afinidad` |
| **Cordura** al empezar el cap. 3 | herida en el cap. 2 → 3; si no, 4 (D-03) | `$estado's cordura` |
| Cordura al empezar el cap. 4 o siguientes | eslabón C | `$estado's cordura` |

Al terminar un capítulo, `_frag/codigo/generar` hace el camino inverso:
- Busca la palabra cuyas decisiones coinciden con las del capítulo. Harlowe compara datamaps por su contenido con `is`, sin importar el orden de las claves.
- Calcula el tramo con los cortes de M-08: hostil ≤ 25 < recelosa ≤ 50 < cómplice < 75 ≤ aliada.
- Monta la cadena: eslabones recibidos + palabra nueva + cordura + palabra del tramo.

### Comparación de alternativas para afinidad y cordura

| opción | palabras | código | problema |
|---|---|---|---|
| **A. Dos eslabones: cordura en número y palabra de tramo** (elegida) | 4 de tramo (la cordura son números) | P2_P3_2_WIND | un eslabón más que B. Ninguno más |
| B. Un eslabón de estado (16 palabras: tramo × cordura) | 16 | P2_P3_LUNA | 16 palabras que inventar y que «se lean»; la cordura no se reconoce a simple vista |
| C. Afinidad en número exacto (0-100) | 0 | P2_P3_2_63 | contradice M-08 (viaja el tramo) y D-27 (la afinidad es oculta) |
| D. Meterlas en la palabra de cada capítulo | ×16 cada tabla | P2_P3 | cientos de palabras: justo lo que M-04 quería evitar |
| E. Deducirlas de las decisiones de cada eslabón | 0 | P2_P3 | no se puede. La cordura y la afinidad dependen del **orden** en que pasan las cosas (se acotan en cada paso, y el baño de la 207 suma en cada visita), y la afinidad se reinicia al tramo en cada frontera. Haría falta guardar todo el recorrido |

## 5. Cómo lo usa un capítulo (contrato)

Todo cambio de estado va dentro de un `(link:)` (regla 4 de `AGENTS.md`). Los fragmentos leen las variables temporales del pasaje que los muestra (un `(display:)` puede leerlas, pero **no escribirlas**), y devuelven el resultado en variables globales.

```
:: Recapitulación [inicio-capitulo pedir-codigo no-hud]   <- pide el código (el texto de Cheshire es del capítulo)
<!-- lee: $codigo_capitulo_anterior | escribe: $codigo (en el enlace, con _frag/codigo/comprobar) -->
(input: bind $codigo_capitulo_anterior)
(link:"Entregar la clave")[
(set:_capitulo to 3)
(set:_entrada to $codigo_capitulo_anterior)
(display:"_frag/codigo/comprobar")
(go-to:"Comprobación del código")
]

:: Comprobación del código [no-hud escena-sin-titulo]   <- común (shared/juego/codigo_reaccion.twee): el capítulo NO lo escribe
<!-- muestra _frag/codigo/reaccion/<r> (shared/comun/), el añadido _frag/capN/codigo/<r> si existe, y la salida:
     válido -> «Comenzar capítulo N» (aplica el código y va a primera-escena);
     no válido -> «Introducir código de nuevo» (vuelve a pedir-codigo). Ver §5 bis. -->

:: Final                              <- al terminar el capítulo N (N >= 3)
(set:_capitulo to 3)
(set:_decisiones to (dm:"fragmentos", 1, "cuchillo", "inventario", "dibujo", "si"))
(display:"_frag/codigo/generar")
<h3>(verbatim-print:$codigo_final)</h3>
```

- **Enseñar el código con `(verbatim-print:)`, nunca con `(print:)` ni con `$codigo_final` suelto en el texto.** Harlowe toma `_MARKS` por una variable temporal y rompe la pantalla. Lo he comprobado en el navegador.
- **Un código no válido no cambia `$estado`.** Solo cambia `$codigo`:
  - `resultado`;
  - `erroneos`: posiciones (1 = cap. 2) de los eslabones que no están en su tabla, solo cuando el resultado es `erroneo`;
  - `orden`: qué tabla tocaba en cada posición (`cap3`, `cordura`, `afinidad`…);
  - `intentos`: cuántos códigos no válidos se han introducido (también el vacío). Se acumula durante la partida y Cheshire puede reaccionar distinto la segunda vez. **Se queda en 3** con `(min:)` (T-080, regla 5): las reacciones solo distinguen 1, 2 y 3 o más (D-32), así que no cambia nada visible, el jugador puede seguir reintentando sin límite y el lector de `web/` puede recorrer todos los estados;
  - `sin_estado`: si el código empieza por UNKNOWN.
- *Decidido por el autor (2026-11-10):* con un código erróneo, incompleto o sobrante **solo se puede reintentar**. No hay forma de empezar sin código ni de aprovechar la parte válida.
- **Lo que dice Cheshire no es de arquitectura.** Hacen falta pasajes de reacción para `vacio`, `incompleto`, `sobrante` y `erroneo` (que puede usar `erroneos` y `orden` para señalar qué capítulo falla), y para UNKNOWN (`desconocido`). Sus fichas están en `diseno/comun/codigo-reaccion-<r>.md` (T-054); el texto lo escribe implementacion en T-055. Dónde viven y cómo se eligen: §5 bis.

### 5 bis. Reacciones de Cheshire: comunes, con un añadido por capítulo (T-044)

*Decidido por el autor (2026-11-27), opción C:* cada reacción se escribe **una vez** y vale para todos los capítulos (regla 7). Un capítulo puede añadir una línea propia sin tocar la común.

| qué | dónde | quién lo escribe |
|---|---|---|
| Pasaje `Comprobación del código` (`no-hud` y `escena-sin-titulo`, como el `Game Over` y el aviso: sin la segunda el texto sale sin márgenes, T-136), que elige la reacción y la salida | `shared/juego/codigo_reaccion.twee` | **arquitectura** |
| Reacción común de cada resultado: `_frag/codigo/reaccion/vacio`, `/incompleto`, `/sobrante`, `/erroneo`, `/valido` y `/desconocido` (UNKNOWN: válido sin estado, D-02). Los tres niveles según `$codigo's intentos` (D-32) van dentro, con `(if:)` | `shared/comun/codigo_reacciones.twee` | **implementacion**, desde fichas en `diseno/comun/` (`capitulo: comun`) |
| Añadido opcional de un capítulo: `_frag/capN/codigo/<r>` (por ejemplo, el cap. 4 diciendo qué eslabón falla con `$codigo's erroneos`) | `Capitulo N/fuente/` | **implementacion** |

**Qué pone el capítulo:**
- El pasaje que pide el código, con la etiqueta `pedir-codigo`. Su enlace de enviar hace `(set:_capitulo to N)`, `(set:_entrada to …)` y `(display:"_frag/codigo/comprobar")`, y lleva a `Comprobación del código`.
- La primera escena, con la etiqueta `primera-escena`.

**Qué hace `Comprobación del código`:**
1. Muestra la reacción común.
2. Muestra el añadido del capítulo, si existe.
3. Muestra la salida:
   - **código válido:** «Comenzar capítulo N», que ejecuta `_frag/codigo/aplicar` dentro del enlace (regla 4) y va a `primera-escena`;
   - **código no válido:** solo «Introducir código de nuevo», que vuelve a `pedir-codigo` (D-32).

Si falta una reacción común o una de las dos etiquetas, se ve «ERROR DE MONTAJE» en pantalla.

Los `(display:)` de las reacciones van **fuera** de las llaves `{}`, que colapsan los espacios: así el texto conserva sus saltos de línea. Entre ellos, la continuación de línea de Harlowe (`\` al final de la línea) evita los huecos de las líneas que no muestran nada: el añadido del capítulo va justo debajo de la reacción (T-120) y la salida, tras una línea vacía, como las opciones de cualquier pasaje (`bible/estilo.md`, «Maquetación»; T-142). Por lo mismo, en una reacción con niveles, cada `]` que va antes de un `(else-if:)` o un `(else:)` termina en `\`: sin ella, el salto de línea de la rama que no se muestra sale en pantalla. Prueba: `python3 tools/test_codigo_reaccion.py` (CI, trabajo `codigo`). Juega reacciones de prueba (`tests/codigo_reaccion/`) y, en cuanto `shared/comun/` tenga alguna `_frag/codigo/reaccion/<r>`, comprueba que están todas las que puede producir un capítulo: `vacio`, `sobrante`, `erroneo`, `valido` y `desconocido`, y además `incompleto` si hay un capítulo 4 o posterior (en el cap. 3 el código tiene un solo eslabón, así que no puede faltar ninguno sin estar vacío) (T-077).

## 6. Compatibilidad con los códigos antiguos

- El código antiguo del cap. 2 (una palabra) **es** el código completo para el cap. 3 en el formato nuevo. No hace falta tratarlo aparte.
- **Combinaciones alcanzables (T-023, 2026-11-17).** El cap. 2 alcanza 19 combinaciones de `encuentro` × `herida` × `cuchillo` × `cheshire`, y el Final escribe una palabra distinta para cada una. No hacen falta palabras nuevas: las 19 palabras que se pueden generar **ya son** una por combinación completa. Se contó con 3100 paseos aleatorios (`tools/contar_combinaciones.py 2`) y se confirmó en el grafo de `fuente/`:
  - Tras ver a la mujer, Samantha huye y en la planta 1 solo puede ir a la consulta: no se encuentra con Cheshire (`cheshire` = `sin_encuentro`).
  - «utilizado», «entregado» y la herida solo pueden darse tras ver a la mujer; con el cuchillo lo usa y sin él la hiere (excluyentes).
  - Pasar por la puerta de la consulta obliga a elegir: ignorar a Cheshire o aceptar su plan (y arrepentirse = `enfadada`). No existe «sin elección».
  - La lista está en `tests/combinaciones/capitulo-2.json`, y `tools/test_codigo.py --estatico` comprueba que la tabla coincide con ella y que solo UNKNOWN lleva `desconocido`.
- Por eso la tabla lleva los **valores reales**, no los supuestos de la primera versión de `diseno/cap3/diseno.md`, «Estado que llega del cap. 2» (que marcaba con `?` la actitud de Cheshire tras ver a la mujer y el encuentro de HOPE, y «sin elección» en NOTHING y GRATEFUL). En la afinidad y la cordura de entrada al cap. 3 no cambia nada (`desconocido` y `sin_encuentro` cuentan 0 los dos); sí cambia que HOPE vio a la mujer.
- **UNKNOWN** es un código antiguo válido sin estado (D-02): todo `desconocido`, afinidad 50, cordura 4 y `sin_estado` true. Es la única palabra con `desconocido`, y ningún recorrido la genera.
- En el cap. 4, una palabra antigua sola da `incompleto`.

## 7. Comprobado en Harlowe 3.3.9

Verificado en `tools/storyformats/harlowe-3.3.9/format.js` y en el navegador: `(split:)`, `(str-replaced:)` con `whitespace`, `(uppercase:)`, `(joined:)`, `(subarray:)`, `(find:)` con `where`, `(folded:)`, `(dm-names:)`, `(dm-values:)`, `contains` en un datamap, `is` entre datamaps, `(min:)`, `(max:)`, `(range:)`, `(verbatim-print:)`, y `'s last` y `'s 2ndlast` en arrays.

Comportamientos que obligan a hacer las cosas de cierta manera:
- `(split:)` descarta el último trozo vacío (punto 2).
- `(print:)` interpreta el «_» del texto como una variable temporal (punto 5).
- Las variables temporales de un pasaje mostrado con `(display:)` no vuelven al pasaje que lo muestra (punto 5).
- `(range: 1, 0)` devuelve `(0, 1)`, no una lista vacía: los bucles no la usan con un límite que pueda ser 0.
- `'s 1stto2ndlast` falla con cadenas de un carácter.
- Con muchos casos en un mismo pasaje, Harlowe tarda de forma cuadrática. No afecta al juego, porque cada capítulo llama una sola vez, pero el test va por lotes.

## 8. Prueba

`python3 tools/test_codigo.py` compila `shared/logic` + `tests/codigo/` + los casos con Tweego y los ejecuta en Chromium. Comprueba:
- Las 20 palabras antiguas en el cap. 3, con la afinidad y la cordura esperadas.
- La normalización (minúsculas, espacios).
- Códigos vacíos, incompletos, con eslabones de más y erróneos en cada posición (cap. 2, cap. 3, cordura, afinidad, eslabón vacío, orden cambiado).
- Cadenas de dos capítulos (cap. 5, con la tabla de relleno `tests/codigo/cap4_relleno.twee`).
- El contador de intentos, con el tope de 3 (T-080).
- La ida y vuelta: generar el código del cap. 3 con cada palabra, cada borde de tramo y las 4 corduras, y volver a leerlo en el cap. 4 con el mismo estado.
- Que unas decisiones que no están en la tabla dan un código vacío.
- La generación en el cap. 2.

Va en el trabajo `codigo` de la CI. La parte sin navegador (`--estatico`) va en `tools/comprobar_flujo.sh`.

## 9. Descartado

- **Opciones B, C, D y E** del punto 4.
- **Aceptar el principio válido de un código con eslabones de más:** el autor prefiere tratarlo como error.
- **Empezar sin código o con la parte válida** tras un error: el autor prefiere solo reintentar.
- **Guardar el estado en el navegador** entre capítulos: no funciona al cambiar de dispositivo (ya descartado en D-01).
- **Una suma de control** contra códigos inventados: un jugador puede escribir a mano una palabra de tramo distinta. Se acepta, como hoy con las palabras del cap. 2. Una suma de control haría ilegible el código, que tiene que «leerse» (M-04).
- **Separar con «-»:** las palabras antiguas ya lo usan (MY-WAY, NO-ESCAPE).

## 10. Pendientes que salen de aquí

En `pendientes.md`:
- **T-023:** cambia de alcance. Hecha (2026-11-17): no hacen falta palabras nuevas del cap. 2 (§6).
- **T-032 (autor):** las palabras. Hecha (2026-12-02): afinidad RAIN, FOG, WIND y SNOW; las 14 del cap. 3 en §3.
- **T-033 (diseno-narrativo):** qué codifica cada eslabón y las DUDAS.
- **T-034 (diseno-capitulos):** las reacciones de Cheshire y los supuestos `desconocido`. Dónde vive su texto: §5 bis (T-044).
- **T-035 (implementacion):** el Final del cap. 2 con `_frag/codigo/generar` (las palabras no cambian). Hecha (2026-12-11).
- **T-005:** cómo enganchar el código al migrar el cap. 3.
