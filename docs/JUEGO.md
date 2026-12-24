# HUD, cordura y Game Over comunes (T-022)

Piezas de juego comunes a todos los capítulos desde el 3. Las decide **arquitectura** a partir de:
- `diseno/cap3/diseno.md`, D-04 y D-05: el Game Over es común a todo el juego; en el pasaje donde la cordura baja de 1 el texto se ve entero, pero cualquier enlace lleva al Game Over.
- El canon de `bible/mundo.md`:
  - M-05: niveles de cordura y tope 4.
  - M-08: la afinidad no sale en el HUD.
  - M-10: el Game Over es un final, no continúa ni da palabra clave, y su rótulo es «GAME OVER».
  - M-12: el inventario se ve en el HUD.

*Decidido por el autor (2026-11-17):* tras el Game Over se vuelve a jugar **desde el principio del capítulo, pidiendo la clave**. El texto común a varios capítulos que no es de la Verdad vive en `shared/comun/`, con sus fichas en `diseno/comun/`.

## 1. Dónde vive cada cosa

| qué | dónde | quién lo escribe |
|---|---|---|
| HUD, cambio de cordura y de afinidad, desvío al Game Over, enlace de reinicio y CSS del HUD | `shared/juego/` (`juego.twee`, `hud.css`) | **arquitectura** |
| Pasaje `Comprobación del código` (reacción de Cheshire al código de entrada; reacciones comunes en `shared/comun/`) | `shared/juego/codigo_reaccion.twee` | **arquitectura** (contrato en `docs/CODIGO-ENCADENADO.md` §5 bis) |
| Pasaje `Game Over`: escena de M-10, rótulo y `(display:"_frag/juego/reiniciar")` al final | `shared/comun/game_over.twee` | **implementacion**, desde su ficha aprobada |
| Ficha del Game Over | `diseno/comun/game-over.md` (`capitulo: comun`) | diseno-capitulos (esqueleto), preparacion-pasaje, generacion-pasaje, implementacion |
| Qué decisiones mueven la cordura | el diseño de cada capítulo (en el cap. 3, D-03 y M-05) | diseno-capitulos |

`tools/build.sh N` incluye `shared/juego/`, `shared/comun/` y `shared/verdad/` (las que existan) **solo desde el cap. 3**. Los HTML de los caps. 1 y 2 no cambian.

## 2. Contrato

**Estado** (en `$estado`, regla 5):
- `cordura`: número de **0 a 4**. 4 Tranquila, 3 Incómoda, 2 Nerviosa, 1 Pánico (M-05). El **0** es el Game Over pendiente: no tiene nombre ni se muestra.
- `afinidad`: número de **0 a 100** con Cheshire (M-08). Es **oculta** (D-27): ninguna pieza la pinta. La crea `_frag/codigo/aplicar` al empezar el capítulo (`docs/CODIGO-ENCADENADO.md`).
- `inventario`: lista de **nombres** de objeto tal como se ven en el HUD (por ejemplo `(a:"Cuchillo")`), en el orden en que se recogen. No son enlaces (regla 6). Si no existe, el inventario sale vacío.

| pieza | cómo se usa | qué hace |
|---|---|---|
| `HUD` (`[footer]`) | nada: sale sola | Si `$estado` tiene `cordura` y el pasaje **no** lleva la etiqueta `no-hud`, pinta la barra fija `#hud`: cordura con su nombre y color (verde, amarillo, naranja, rojo) e inventario. **Nunca** la afinidad (M-08). Los caps. 1 y 2 no tienen `cordura` y no la ven. Es un pie y no una cabecera (T-121): se pinta después del pasaje, así que enseña lo que el pasaje acaba de cambiar con guarda (el inventario inicial de `Inicio`, el +1 de los aseos); como la barra es fija, se ve arriba igual. Su HTML va entre `{}` para que los saltos de línea no le den altura, y el inventario va en una línea, separado por « · ». El script `HUD JS` guarda la altura real de la barra en la variable CSS `--alto-hud` (0px sin HUD); `shared/juego/hud.css` la usa para dejarle hueco arriba (`padding-top: calc(var(--alto-hud, 4.5rem) + 1rem)` en los pasajes sin `no-hud`; hasta T-191 estaba en el CSS de cada capítulo), así no tapa el texto aunque ocupe dos filas en un móvil |
| `_frag/cordura/cambiar` | `(set:_delta to -1)` y `(display:"_frag/cordura/cambiar")`, **dentro de un `(link:)` o con guarda de primera vez** (regla 4). Es la **única** forma de cambiar la cordura: si se cambia a mano, el desvío no se entera hasta el siguiente pasaje | suma `_delta` y acota de 0 a 4. Si la deja en 0, pinta ahí mismo el enlace oculto del desvío (`_frag/juego/desvio`) |
| `_frag/afinidad/cambiar` (T-057) | `(set:_delta to 5)` y `(display:"_frag/afinidad/cambiar")`, **dentro de un `(link:)` o con guarda de primera vez** (regla 4), con los pasos de M-08 (±5, ±10; cuáles, en el diseño de cada capítulo: cap. 3, D-26). Es la **única** forma de cambiar la afinidad. En el cap. 3 lo muestran los once pasajes de D-36: menú del hall, `Escalera`, `207 Cama`, `207 Escritorio`, `207 Baño`, `207 Cheshire`, opciones de Marta, `Expediente`, `Patio`, `Salida Puerta` y `Salida Patio` | suma `_delta` y acota de 0 a 100. **No pinta nada**: ni texto ni HUD (D-27) |
| `Desvio Game Over` (`[footer]`) y `Desvio Game Over JS` (`[script]`) | nada: actúan solos | Con cordura 0, el pasaje se ve entero (D-05) y **cualquier** enlace (`[[ ]]`, `(link-goto:)`, `(link:)`) lleva a `Game Over`. Lo que hiciera el enlace (por ejemplo un `(set:)`) **no** se ejecuta. No actúa en el propio `Game Over`. *Decidido por el autor (2026-12-05, T-086):* si un `(link:)` baja la cordura a 0 **sin cambiar de pasaje**, el desvío actúa ya en el **siguiente clic dentro del mismo pasaje** |
| `_frag/juego/reiniciar` | al final del pasaje `Game Over` | enlace «Volver a empezar el capítulo»: `(restart:)` recarga la página y vuelve al pasaje de arranque del capítulo (`"start"` de su `_historia.twee`). Con el aviso enganchado (§6) es `Aviso de contenido`, y su «Continuar» lleva a la pantalla que pide la clave (`inicio-capitulo`); sin aviso, directamente a esa pantalla. No queda estado |

El pasaje `Game Over` lleva las etiquetas `no-hud` y `escena-sin-titulo` (T-071). La segunda hace falta porque su rótulo `<span class="titulo">GAME OVER</span>` tiene el formato de «FIN CAPÍTULO N» solo dentro de un pasaje `escena-sin-titulo` o `escena-principal` (`shared/style/base.css`); además le da el margen y el `padding-top`. El espacio que deja la barra fija en los demás pasajes lo da `shared/juego/hud.css` (T-191).

## 3. Por qué un script para D-05

Harlowe 3.3.9 no tiene una forma de cambiar el destino de todos los enlaces de un pasaje. Las alternativas probadas o estudiadas:
- `(click: ?Link)[(goto:)]`: se probó y el enlace original gana.
- `(enchant:)`: solo cambia el aspecto, no el destino.
- Escribir cada enlace del capítulo como `(link-goto:"…", (cond: cordura < 1, "Game Over", "Destino"))`: el lint y `comprobar_grafo.py` dejarían de ver los enlaces, y todos los pasajes en los que puede bajar la cordura lo tendrían que repetir.

El pie pinta un enlace oculto de Harlowe a `Game Over` (`_frag/juego/desvio`) solo cuando hace falta; si la cordura baja a 0 dentro del pasaje, lo pinta `_frag/cordura/cambiar` en ese momento (T-086). El script, en fase de captura, cambia cualquier otro clic por un clic en ese enlace. La navegación la sigue haciendo Harlowe y los enlaces del capítulo quedan como `[[ ]]` normales. El icono de deshacer (`tw-icon`) no es un enlace y sigue funcionando: deshace la última decisión, la que bajó la cordura.

## 4. Prueba

`python3 tools/test_juego.py` compila `shared/juego` + `tests/juego/` (arnés con un `Game Over` de prueba) y lo juega en Chromium. Comprueba:
- los cuatro niveles con su nombre y su color, y que el HUD no enseña la afinidad;
- la etiqueta `no-hud`;
- el tope de 4;
- con cordura 0, el texto completo, que los tres tipos de enlace llevan a `Game Over` y que el HUD no enseña nivel;
- que si un `(link:)` baja la cordura a 0 sin cambiar de pasaje, el siguiente clic de cualquiera de los tres tipos ya lleva a `Game Over` (T-086);
- el reinicio;
- `_frag/afinidad/cambiar` (T-057, pasaje `Afinidad` del arnés): valores en el medio, que se quedan en los bordes 0 y 100 y que se salen por arriba y por abajo; el HUD sigue sin enseñarla.

Va en el trabajo `codigo` de la CI.

## 5. Lo que sigue

- **diseno-capitulos:** esqueleto de `diseno/comun/game-over.md` (M-10).
- **implementacion:** el pasaje `Game Over` en `shared/comun/game_over.twee`, con su ficha aprobada.
- **T-005:** el cap. 3 usa estas piezas. Sus `$cordura`, `$cordura_maxima`, `$mostrar_hud`, `$inventario` y el pasaje `HUD` del `deployment` pasan a `$estado's cordura`, `$estado's inventario` y la etiqueta `no-hud`. La afinidad se cambia siempre con `_frag/afinidad/cambiar` (D-36).

## 6. Aviso de contenido (T-039)

*Decidido por el autor (2026-11-27):*
- El aviso sale **al empezar cada capítulo**, porque se puede entrar en cualquiera con su clave.
- Es un mismo texto para todos.
- Da un recurso de ayuda **genérico**, sin números concretos.
- El texto va por el flujo de fichas y lo aprueba el autor. No debe adelantar la Verdad (C5): ni nombrar a Justin ni decir cómo muere.

| qué | dónde | quién lo escribe |
|---|---|---|
| Pasaje `Aviso de contenido` (etiquetas `no-hud` y `escena-sin-titulo`), que termina con `(display:"_frag/aviso/continuar")` | `shared/aviso/aviso.twee` | **implementacion**, desde su ficha aprobada |
| Ficha | `diseno/comun/aviso-contenido.md`, con `capitulo: aviso` (así `comprobar_pasaje.py` busca el pasaje en `shared/aviso/`) | diseno-capitulos (esqueleto), preparacion-pasaje, generacion-pasaje, implementacion |
| `_frag/aviso/continuar`: enlace «Continuar» al único pasaje del capítulo con la etiqueta `inicio-capitulo` | `shared/logic/aviso.twee` | **arquitectura** |

*Etiquetas (decidido por el autor, T-052, DUDA-2 a; T-073):* `no-hud` para que no salga el HUD y `escena-sin-titulo` porque, sin ella, el texto ocupa todo el ancho sin margen y el título `<span class="titulo">Aviso</span>` no tiene formato (`shared/style/base.css`). `no-hud` no tiene regla de CSS propia. Igual que el `Game Over` (§2, T-071) y `Comprobación del código` (T-136).

**Enganche en cada capítulo** (lo hace implementacion cuando el texto esté aprobado, porque cambia lo que se ve):
1. En `_historia.twee`, `"start": "Aviso de contenido"`.
2. La primera pantalla del capítulo lleva la etiqueta `inicio-capitulo`. En los caps. 1 y 2 es `Inicio`. En el cap. 3, la pantalla de la clave (T-005).
3. Regrabar el dorado del capítulo con `--actualizar` en el mismo commit: todos los caminos empiezan ahora por el aviso.

Si un capítulo no tiene exactamente un pasaje `inicio-capitulo`, el aviso muestra «ERROR DE MONTAJE» en vez de «Continuar».

**No volver a mostrar el aviso** (T-074; lo decidió el autor en la ficha, DUDA-4 c). `_frag/aviso/continuar` pinta dos enlaces al mismo destino: «Continuar» y «Continuar y no volver a mostrar este aviso». El segundo lo vigila el script `Aviso de contenido JS` (`shared/logic/aviso.twee`):
- Al pulsarlo, guarda `project-silent-hill/aviso-oculto = VERSION` (hoy, 2) en `localStorage`. La clave es la misma en todos los capítulos: son HTML distintos, pero del mismo sitio, y sobrevive a `(restart:)`, que recarga la página (Game Over, §2).
- **`VERSION` es el número del texto del aviso** (T-212). Quien añada un tema a `shared/aviso/` pide a arquitectura que lo suba en `shared/logic/aviso.twee`: a quien ocultó un texto anterior le vuelve a salir hasta que lo oculte otra vez. Una corrección que no cambia los temas no lo sube.
- Al arrancar, con la preferencia de esta versión guardada, el script oculta el pasaje que tiene el «Continuar» del aviso y lo pulsa en cuanto aparece. El `start` sigue siendo `Aviso de contenido`, porque Harlowe 3.3.9 elige el pasaje de arranque **antes** de ejecutar los scripts y no hay forma de cambiarlo desde ellos. El aviso queda en el historial: con el icono de deshacer desde la primera pantalla, el jugador lo vuelve a ver.
- Sin `localStorage` (bloqueado por el navegador), el aviso sale siempre. Con un error de montaje, el error se sigue viendo.
- No hay opción para que el aviso vuelva a salir: solo borrando los datos del sitio en el navegador. *Decidido por el autor (2026-12-13), igual que el texto del enlace.*
- Solo funciona con el HTML de Tweego: el lector de `web/` tiene su propio aviso (`web/game.json`).

El contrato del pasaje `Aviso de contenido` no cambia: la ficha no tiene que añadir nada.

`tools/build.sh` incluye `shared/aviso/` en **todos** los capítulos migrados (los otros textos comunes solo entran desde el cap. 3). Prueba: `python3 tools/test_aviso.py`, que va en el trabajo `codigo` de la CI. Compila el aviso con dos capítulos de prueba y uno sin `inicio-capitulo`. Prueba también la preferencia de T-074: «Continuar» a secas no guarda nada y, tras «no volver a mostrar», el otro capítulo, una carga nueva y un `(restart:)` empiezan en la primera pantalla. Cuando exista `shared/aviso/`, comprueba además que su pasaje termina con el enlace común.

