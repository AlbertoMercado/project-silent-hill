# Código entre capítulos (T-026; registro posicional, P-003 y T-158)

Mecanismo de **arquitectura** en `shared/logic/codigo.twee` (lógica) y `shared/logic/codigo_datos.twee` (datos), con prueba en `tools/test_codigo.py`. Parte del canon:
- M-04 y `bible/decisiones.md`, «Formato del código» y «Reglas del registro»: qué piezas lleva el código y qué guarda cada una (diseno-narrativo, P-003);
- M-05: cordura de 1 a 4;
- M-08: afinidad con Cheshire; entre capítulos viaja el tramo;
- M-11: la Verdad son fragmentos que se leen en orden.

Las decisiones del autor de la primera versión son del 2026-11-10; las del registro, del 2026-12-16 (P-003, a partir de una propuesta de Jorge). Las palabras las elige el autor (T-032). El nombre del fichero se queda por los enlaces que lo citan, aunque el código ya no es una cadena de palabras.

## 1. Formato

```
Código para empezar el cap. 3:            P2                       KNIFE
Código para empezar el cap. 4 y siguientes: PALABRA_REGISTRO_C_A   MARKS_JXXRCKVMDHDMRRKD_2_SNOW
```

- **P2**: la palabra del cap. 2 (20 palabras, UNKNOWN incluida). Del cap. 2 al 3 no viaja otro estado (M-08, D-03).
- **PALABRA**: la del capítulo que acaba de terminar, de su tabla (`_datos/codigo/capN`). **No transmite estado**: el capítulo siguiente solo comprueba que es de la tabla del capítulo anterior.
- **REGISTRO**: un carácter por posición (`_datos/codigo/comun`, `registro`), en orden, y al final el **carácter de control**. Cada posición es siempre el mismo dato (`bible/decisiones.md`, «PALABRA y registro del cap. 3»).
- **C**: cordura al terminar el capítulo anterior, en número (`1` a `4`, M-05).
- **A**: palabra del **tramo** de afinidad (RAIN, FOG, WIND, SNOW; M-08, D-27).
- Cada capítulo **sustituye el código entero**: escribe su PALABRA, el registro actualizado, su C y su A.

## 2. Normalización y validación

Lo hace `_frag/codigo/comprobar`:
1. **Normalizar.** Se quitan **todos** los espacios (`(str-replaced: whitespace, "", …)`) y se pasa a mayúsculas (`(uppercase:)`). Así, ` marks _ jxx… ` vale. Una palabra escrita con un espacio dentro (`MY WAY`) queda como `MYWAY`, que es otra palabra, y sale como error.
2. **Partir.** Se usa `(split: "_", texto + "_")`. El «_» extra es necesario porque `(split:)` descarta el último trozo vacío: sin él, `KNIFE_` daría solo `KNIFE`. Con el truco, `KNIFE_` da dos piezas (la segunda vacía), `_` da dos vacías y `A__B` da tres.
3. **Para empezar el cap. 3** (aquí mismo, sin variables globales nuevas, para que los dorados del cap. 3 no cambien): una sola pieza, de la tabla `cap2`.
4. **Desde el cap. 4** (`_frag/codigo/comprobar_registro` y `_frag/codigo/comprobar_piezas`), por este orden:
   - **piezas:** menos de 4, `incompleto`; más, `sobrante`;
   - **longitud del registro:** tiene que ser una de las de `longitudes's cap(N−1)` (las publicadas por cada versión del capítulo anterior, control incluido). Si no, `incompleto` si es más corto que la más larga y `sobrante` si es más largo;
   - **cada pieza** (posiciones de `$codigo's erroneos`): 1 = la PALABRA no está en la tabla del capítulo anterior; 2 = un carácter no vale en su posición (`_frag/codigo/leer_registro`) o el control no cuadra; 3 = cordura; 4 = afinidad. El control solo se comprueba con C y A válidas: si no, ya están señaladas.
5. **Resultado**, por orden de prioridad:

| `$codigo's resultado` | cuándo | ejemplo (empezando el cap. 4) |
|---|---|---|
| `vacio` | no se ha escrito nada (o solo espacios) | `""` |
| `incompleto` | faltan piezas, o el registro es más corto que el de cualquier versión publicada | `KNIFE`; `KNIFE_SOUVENIRS_2_SNOW` (la cadena antigua: su «registro» SOUVENIRS no tiene la longitud de ninguna versión) |
| `sobrante` | sobran piezas, o el registro es más largo | `MARKS_…_2_SNOW_X`; en el cap. 3, cualquier código del cap. 4 |
| `erroneo` | la longitud cuadra, pero alguna pieza está mal | `FOO_…_2_SNOW` (1); una letra cambiada (2); `…_5_SNOW` (3); `…_2_ALIADA` (4) |
| `valido` | todo está bien | `MARKS_JXXRCKVMDHDMRRKD_2_SNOW` |

Si el número de piezas o la longitud del registro no cuadran, se responde `incompleto` o `sobrante` antes de mirar las letras: las posiciones están desalineadas y señalar «el carácter 3 está mal» engañaría. Con el control que no cuadra no se sabe qué letra falla: Cheshire solo puede decir que el registro no cuadra (reacción común `erroneo`).

*Decidido por el autor (2026-11-10):* un código con piezas de más **es un error**, aunque su principio sea válido.

## 3. Tablas (datos, separados de la lógica)

Todas están en `shared/logic/codigo_datos.twee` y se cargan bajo demanda en `$codigo_tablas` con `_frag/codigo/cargar_tablas` (comunes y capítulos 2.._hasta). No llevan `[startup]`, para no añadir variables a los capítulos que no las usan. **Las cuatro primeras claves** (`cordura`, `afinidad`, `tramo_inicio`, `limites`) van primero: los dorados de los recorridos solo guardan ese resumen de `$codigo_tablas`.

| pasaje | contenido |
|---|---|
| `_datos/codigo/comun` | `cordura` (`"1"`…`"4"` → 1…4); `afinidad` (RAIN hostil, FOG recelosa, WIND cómplice, SNOW aliada; T-032); `tramo_inicio` (25/40/60/75, M-08); `limites`; `longitudes` (se llena en cada capítulo); `alfabeto` y `alfabeto_indice`; `control_afinidad` (RAIN 1 … SNOW 4); **`registro`**: una fila por posición, en orden, con `clave`, `clase` (hecho o estado), `desde` (capítulo que la escribe por primera vez) y `valores` (valor → carácter) |
| `_datos/codigo/cap2` | la palabra del cap. 2 → decisiones del cap. 2 (T-023): las 19 que escribe el Final del cap. 2 y UNKNOWN (D-02). También `afinidad_cap2` y `cordura_cap2` |
| `_datos/codigo/cap3` | `longitudes's cap3` (hoy `(a:15, 16)`: la versión de 14 posiciones, generada en `master` antes de T-163, y la actual, de 15 posiciones con la escalera; las dos con el control) y la tabla de la PALABRA del cap. 3: las 14 palabras de T-032, una por combinación de fragmentos, cuchillo y dibujo |
| `_datos/codigo/cap4` | `longitudes's cap4` (hoy `(a:21)`: las 15 posiciones del cap. 3, las 16-20 del cap. 4 y el control) y la tabla de la PALABRA del cap. 4: 8 palabras, dibujo al salir × si hubo ataque (`diseno/cap4/diseno.md` D4-32 y D4-33; T-180) |
| `_datos/codigo/capN` | uno por capítulo: su `longitudes's capN` y su tabla de PALABRA |

**Reglas de las tablas** (las comprueba `tools/test_codigo.py --estatico`):
- **Palabras:** en mayúsculas, sin «_» ni espacios y sin ser solo un número; el guion vale (MY-WAY). Ninguna se repite entre tablas. Cada combinación de decisiones tiene **una sola palabra**: si tuviera dos, `generar` no sabría cuál elegir y dejaría el código vacío.
- **Alfabeto del registro:** sin vocales ni Y (para que no forme palabras), sin caracteres que se confundan al copiar (B, G, I, L, O, Q, S, Z, dígitos) y sin F (con C y K formaba «FCK»). Hoy, 13 letras: `CDHJKMNPRTVWX`. Una lista de secuencias prohibidas (`PROHIBIDAS` en el test) comprueba que no se pueden formar.
- **Posiciones:** cada una con letras del alfabeto, una distinta por valor; claves únicas; `desde` no decrece (solo se añade al final, regla del registro 1). La Verdad (posición 1) usa letras **sin orden** (M-11).
- **Longitudes:** de la más antigua a la actual, sin repetir; la actual del cap. 3 es el número de posiciones con `desde` <= 3, más el control.
- **Congelación** (regla del registro 1): en cuanto se publica el capítulo N+1, no se añaden posiciones con `desde` <= N.

## 4. Acumulados

| dato | de dónde sale | dónde queda tras `_frag/codigo/aplicar` |
|---|---|---|
| decisiones del cap. 2 (al empezar el cap. 3) | la fila de la palabra del cap. 2 | `$estado's heredado's cap2` |
| PALABRA del capítulo anterior (desde el cap. 4) | la primera pieza; no se lee | `$estado's heredado's cap(N−1)'s palabra` |
| **registro** (desde el cap. 4) | `_frag/codigo/leer_registro`: clave → valor; `desconocido` en las posiciones que un código de una versión antigua no trae | `$estado's registro` |
| **Verdad** (M-11) | cap. 3: 0; desde el cap. 4, la posición `verdad` del registro (0 si es desconocida), acotada a 0-6 | `$estado's verdad` |
| **Afinidad** al empezar el cap. 3 | 50 + lo que suman el cuchillo y la actitud de Cheshire en la planta 1 (M-08), acotada a 0-100: entre 35 y 65 | `$estado's afinidad` |
| Afinidad desde el cap. 4 | A → tramo → 25, 40, 60 o 75 | `$estado's afinidad` |
| **Cordura** al empezar el cap. 3 | herida en el cap. 2 → 3; si no, 4 (D-03) | `$estado's cordura` |
| Cordura desde el cap. 4 | C | `$estado's cordura` |

Al terminar un capítulo, `_frag/codigo/generar` hace el camino inverso (§5):
- Busca la PALABRA cuyas decisiones coinciden con las del capítulo. Harlowe compara datamaps por su contenido con `is`, sin importar el orden de las claves.
- Escribe el registro con las posiciones de `desde` <= N (`_frag/codigo/generar_registro`), cada una con el valor que le pasa el capítulo. Si falta una posición o su valor no está en su tabla, el código queda vacío.
- Calcula el tramo con los cortes de M-08 (hostil ≤ 25 < recelosa ≤ 50 < cómplice < 75 ≤ aliada) y el carácter de control (`_frag/codigo/control`): suma de (índice del carácter en el alfabeto × (posición + 1)), más C × 31 y A (RAIN 1 … SNOW 4) × 37, módulo el tamaño del alfabeto. `tools/test_codigo.py` lo replica.

### Comparación de alternativas para afinidad y cordura (2026-11-10)

| opción | palabras | código | problema |
|---|---|---|---|
| **A. Dos piezas: cordura en número y palabra de tramo** (elegida; sigue con el registro) | 4 de tramo (la cordura son números) | …_2_WIND | ninguno |
| B. Una pieza de estado (16 palabras: tramo × cordura) | 16 | …_LUNA | 16 palabras que inventar y que «se lean»; la cordura no se reconoce a simple vista |
| C. Afinidad en número exacto (0-100) | 0 | …_2_63 | contradice M-08 (viaja el tramo) y D-27 (la afinidad es oculta) |
| D. Meterlas en la palabra de cada capítulo | ×16 cada tabla | — | cientos de palabras |
| E. Deducirlas de las decisiones | 0 | — | no se puede: dependen del **orden** en que pasan las cosas y se acotan en cada paso |

### Historia: la cadena (2026-11-10 a 2026-12-16)

El código fue `P2_P3_…_P(N−1)_C_A`: una palabra por capítulo con sus decisiones, y la Verdad era la suma de sus `fragmentos`. Se dejó (P-003) porque cada capítulo tenía que aceptar y leer todas las palabras del pasado (782 códigos al entrar en el cap. 4), un mismo dato podía estar en varias palabras («manda el último eslabón») y añadir un dato obligaba a inventar palabras. Ningún capítulo la acepta como entrada: una cadena antigua da `incompleto` en el cap. 4. Durante la transición, `_frag/codigo/generar` sin `"registro"` daba todavía la cadena; se quitó en T-161, cuando el `Epílogo` del cap. 3 ya pasaba el registro (T-159).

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
(set:_decisiones to (dm:
"palabra", (dm:"fragmentos", 1, "cuchillo", "usado", "dibujo", "si"),
"registro", (dm:"verdad", 1, "cuchillo", "usado", "dibujo", "si", "encuentro_cap2", "si", …)))   <- todas las posiciones con «desde» <= N
(display:"_frag/codigo/generar")
<h3>(verbatim-print:$codigo_final)</h3>
```

- **Enseñar el código con `(verbatim-print:)`, nunca con `(print:)` ni con `$codigo_final` suelto en el texto.** Harlowe toma `_MARKS` por una variable temporal y rompe la pantalla. Lo he comprobado en el navegador.
- **Un código no válido no cambia `$estado`.** Solo cambia `$codigo`:
  - `resultado`;
  - `erroneos`: posiciones de las piezas mal, solo cuando el resultado es `erroneo` (cap. 3: 1 = la palabra del cap. 2; desde el cap. 4: 1 PALABRA, 2 registro, 3 cordura, 4 afinidad);
  - `orden`: qué tocaba en cada posición (`cap2`; desde el cap. 4, `palabra`, `registro`, `cordura`, `afinidad`);
  - `intentos`: cuántos códigos no válidos se han introducido (también el vacío). Se acumula durante la partida y Cheshire puede reaccionar distinto la segunda vez. **Se queda en 3** con `(min:)` (T-080, regla 5): las reacciones solo distinguen 1, 2 y 3 o más (D-32), así que no cambia nada visible, el jugador puede seguir reintentando sin límite y el lector de `web/` puede recorrer todos los estados;
  - `sin_estado`: si el código empieza por UNKNOWN.
- *Decidido por el autor (2026-11-10):* con un código erróneo, incompleto o sobrante **solo se puede reintentar**. No hay forma de empezar sin código ni de aprovechar la parte válida.
- **Lo que dice Cheshire no es de arquitectura.** Hacen falta pasajes de reacción para `vacio`, `incompleto`, `sobrante` y `erroneo` (que puede usar `erroneos` y `orden` para señalar qué pieza falla), y para UNKNOWN (`desconocido`). Sus fichas están en `diseno/comun/codigo-reaccion-<r>.md` (T-054); el texto lo escribe implementacion en T-055. Dónde viven y cómo se eligen: §5 bis.

### 5 bis. Reacciones de Cheshire: comunes, con un añadido por capítulo (T-044)

*Decidido por el autor (2026-11-27), opción C:* cada reacción se escribe **una vez** y vale para todos los capítulos (regla 7). Un capítulo puede añadir una línea propia sin tocar la común.

| qué | dónde | quién lo escribe |
|---|---|---|
| Pasaje `Comprobación del código` (`no-hud` y `escena-sin-titulo`, como el `Game Over` y el aviso: sin la segunda el texto sale sin márgenes, T-136), que elige la reacción y la salida | `shared/juego/codigo_reaccion.twee` | **arquitectura** |
| Reacción común de cada resultado: `_frag/codigo/reaccion/vacio`, `/incompleto`, `/sobrante`, `/erroneo`, `/valido` y `/desconocido` (UNKNOWN: válido sin estado, D-02). Los tres niveles según `$codigo's intentos` (D-32) van dentro, con `(if:)` | `shared/comun/codigo_reacciones.twee` | **implementacion**, desde fichas en `diseno/comun/` (`capitulo: comun`) |
| Añadido opcional de un capítulo: `_frag/capN/codigo/<r>` (por ejemplo, el cap. 4 diciendo qué pieza falla con `$codigo's erroneos`) | `Capitulo N/fuente/` | **implementacion** |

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

Los `(display:)` de las reacciones van **fuera** de las llaves `{}`, que colapsan los espacios: así el texto conserva sus saltos de línea. Entre ellos, la continuación de línea de Harlowe (`\` al final de la línea) evita los huecos de las líneas que no muestran nada: el añadido del capítulo va justo debajo de la reacción (T-120) y la salida, tras una línea vacía, como las opciones de cualquier pasaje (`bible/estilo.md`, «Maquetación»; T-142). Por lo mismo, en una reacción con niveles, cada `]` que va antes de un `(else-if:)` o un `(else:)` termina en `\`: sin ella, el salto de línea de la rama que no se muestra sale en pantalla. Prueba: `python3 tools/test_codigo_reaccion.py` (CI, trabajo `codigo`). Juega reacciones de prueba (`tests/codigo_reaccion/`) y, en cuanto `shared/comun/` tenga alguna `_frag/codigo/reaccion/<r>`, comprueba que están todas las que puede producir un capítulo: `vacio`, `sobrante`, `erroneo`, `valido` y `desconocido`, y además `incompleto` si hay un capítulo 4 o posterior (en el cap. 3 el código tiene una sola pieza, así que no puede faltar ninguna sin estar vacío) (T-077).

## 6. Compatibilidad con los códigos antiguos

- El código antiguo del cap. 2 (una palabra) **es** el código completo para el cap. 3. No hace falta tratarlo aparte.
- **Combinaciones alcanzables (T-023, 2026-11-17).** El cap. 2 alcanza 19 combinaciones de `encuentro` × `herida` × `cuchillo` × `cheshire`, y el Final escribe una palabra distinta para cada una. No hacen falta palabras nuevas: las 19 palabras que se pueden generar **ya son** una por combinación completa. Se contó con 3100 paseos aleatorios (`tools/contar_combinaciones.py 2`) y se confirmó en el grafo de `fuente/`:
  - Tras ver a la mujer, Samantha huye y en la planta 1 solo puede ir a la consulta: no se encuentra con Cheshire (`cheshire` = `sin_encuentro`).
  - «utilizado», «entregado» y la herida solo pueden darse tras ver a la mujer; con el cuchillo lo usa y sin él la hiere (excluyentes).
  - Pasar por la puerta de la consulta obliga a elegir: ignorar a Cheshire o aceptar su plan (y arrepentirse = `enfadada`). No existe «sin elección».
  - La lista está en `tests/combinaciones/capitulo-2.json`, y `tools/test_codigo.py --estatico` comprueba que la tabla coincide con ella y que solo UNKNOWN lleva `desconocido`.
- Por eso la tabla lleva los **valores reales**, no los supuestos de la primera versión de `diseno/cap3/diseno.md`, «Estado que llega del cap. 2» (que marcaba con `?` la actitud de Cheshire tras ver a la mujer y el encuentro de HOPE, y «sin elección» en NOTHING y GRATEFUL). En la afinidad y la cordura de entrada al cap. 3 no cambia nada (`desconocido` y `sin_encuentro` cuentan 0 los dos); sí cambia que HOPE vio a la mujer.
- **UNKNOWN** es un código antiguo válido sin estado (D-02): todo `desconocido`, afinidad 50, cordura 4 y `sin_estado` true. Es la única palabra con `desconocido`, y ningún recorrido la genera.
- En el cap. 4, una palabra antigua sola da `incompleto`, y también la cadena antigua del cap. 3 (`KNIFE_SOUVENIRS_2_SNOW`): sus «registros» no tienen la longitud de ninguna versión. Las vistas previas que la enseñaron nunca fueron producción (regla del registro 10).
- **Versiones de un capítulo con registro** (regla del registro 5): si un capítulo publica una versión con más posiciones (solo antes de que se publique el siguiente, por la congelación), su `longitudes` gana la longitud nueva al final y conserva las anteriores. Un código de una versión anterior es válido, y sus posiciones que faltan valen `desconocido`; quien las lea les da un valor neutro (`bible/decisiones.md`, lectura 5). Lo prueba `cap5-version-antigua` en `tools/test_codigo.py`.

## 7. Comprobado en Harlowe 3.3.9

Verificado en `tools/storyformats/harlowe-3.3.9/format.js` y en el navegador: `(split:)`, `(str-replaced:)` con `whitespace`, `(uppercase:)`, `(joined:)`, `(subarray:)`, `(find:)` con `where`, `(folded:)`, `(dm-names:)`, `(dm-values:)`, `contains` en un datamap, `is` entre datamaps, `(min:)`, `(max:)`, `(range:)`, `(verbatim-print:)`, `'s last` y `'s 2ndlast` en arrays, `'s 1stto2ndlast` y `'s (N)` en cadenas, `(num:)`, el operador `%` (módulo) y `(altered:)`.

Comportamientos que obligan a hacer las cosas de cierta manera:
- `(split:)` descarta el último trozo vacío (punto 2).
- `(print:)` interpreta el «_» del texto como una variable temporal (punto 5).
- Las variables temporales de un pasaje mostrado con `(display:)` no vuelven al pasaje que lo muestra (punto 5).
- `(range: 1, 0)` devuelve `(0, 1)`, no una lista vacía: los bucles no la usan con un límite que pueda ser 0.
- `'s 1stto2ndlast` falla con cadenas de un carácter: solo se usa con un registro cuya longitud ya se comprobó.
- **Leer una variable temporal que no existe es un error** («There isn't a temp variable named _x»), también dentro de `(if: _x is …)`. Por eso el registro va dentro de `_decisiones` (`"registro"`) y no en una temporal aparte (T-158): mientras convivió con la ruta antigua, así se distinguían sin error.
- Con muchos casos en un mismo pasaje, Harlowe tarda de forma cuadrática. No afecta al juego, porque cada capítulo llama una sola vez, pero el test va por lotes.

## 8. Prueba

`python3 tools/test_codigo.py` compila `shared/logic` + `tests/codigo/` + los casos con Tweego y los ejecuta en Chromium. Comprueba:
- Las 20 palabras antiguas en el cap. 3, con la afinidad y la cordura esperadas; la normalización; vacíos, sobrantes y erróneos del cap. 3; el contador de intentos, con el tope de 3 (T-080).
- Desde el cap. 4: piezas de menos y de más, registro corto, vacío y largo, PALABRA mala o de otro capítulo, control cambiado, letra que no vale en su posición, vocal, cordura o afinidad cambiadas (las detecta el control), cordura y afinidad imposibles, orden cambiado, la cadena antigua, y un registro con `desconocido` del cap. 2.
- La versión del cap. 3 de 14 posiciones (antes de T-163) en el cap. 4: válida, con la escalera en `desconocido`.
- La entrada al cap. 5 con la tabla real del cap. 4 (T-180): un código válido de 20 posiciones, un registro con la longitud del cap. 3 (`incompleto`: el cap. 4 solo tiene una versión) y una longitud que no es de ninguna versión, y una PALABRA del cap. 3.
- La ida y vuelta: generar el código del cap. 3 con cada palabra, registros de ejemplo, cada borde de tramo y las 4 corduras, compararlo con el que calcula el propio test (`codificar()` y `control()`) y volver a leerlo en el cap. 4 con el mismo estado y el mismo registro. Lo mismo con cada palabra del cap. 4 (entrando con un código válido del cap. 3) y su relectura en el cap. 5 (T-180).
- Que un registro sin una posición, con un valor que no está en su tabla o con decisiones de PALABRA que no existen dan un código vacío; la generación en el cap. 2.
- Sin navegador (`--estatico`): las tablas de palabras, el alfabeto, las posiciones, las secuencias prohibidas y las longitudes (§3).

Va en el trabajo `codigo` de la CI. La parte sin navegador (`--estatico`) va en `tools/comprobar_flujo.sh`.

## 9. Descartado

- **Opciones B, C, D y E** del punto 4.
- **Aceptar el principio válido de un código con eslabones de más:** el autor prefiere tratarlo como error.
- **Empezar sin código o con la parte válida** tras un error: el autor prefiere solo reintentar.
- **Guardar el estado en el navegador** entre capítulos: no funciona al cambiar de dispositivo (ya descartado en D-01).
- **Una suma de control contra códigos inventados:** sigue descartada (un jugador puede escribir a mano otro código válido y se acepta). El **carácter de control** del registro (P-003) no es eso: detecta las copias equivocadas, no las trampas. Antes se descartaba porque el código tenía que «leerse», y el registro ya no se lee.
- **La cadena de palabras** (2026-11-10 a 2026-12-16), **una sola palabra de resumen** y **ranuras de palabras por tema** (P-003).
- **Un registro por bloques de capítulo** (segunda A2 de P-003): más largo y sin ganancia frente a la congelación.
- **Separar con «-»:** las palabras antiguas ya lo usan (MY-WAY, NO-ESCAPE).

## 10. Pendientes que salen de aquí

En `pendientes.md`:
- **T-023:** cambia de alcance. Hecha (2026-11-17): no hacen falta palabras nuevas del cap. 2 (§6).
- **T-032 (autor):** las palabras. Hecha (2026-12-02): afinidad RAIN, FOG, WIND y SNOW; las 14 del cap. 3 en §3.
- **T-033 (diseno-narrativo):** qué codifica cada eslabón y las DUDAS.
- **T-034 (diseno-capitulos):** las reacciones de Cheshire y los supuestos `desconocido`. Dónde vive su texto: §5 bis (T-044).
- **T-035 (implementacion):** el Final del cap. 2 con `_frag/codigo/generar` (las palabras no cambian). Hecha (2026-12-11).
- **T-005:** cómo enganchar el código al migrar el cap. 3.
- **T-158 (arquitectura):** el registro posicional (P-003). Hecha (2026-12-16).
- **T-159 y T-161:** hechas (2026-12-16): el cap. 3 genera el código con registro y ya no queda la ruta antigua.
