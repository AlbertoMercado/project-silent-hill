# La Verdad: dónde vive el texto y cómo se lee (T-043)

Decisión de **arquitectura**, aprobada por el autor el 2026-11-17 (opción A). Parte del canon de `bible/mundo.md`, M-11:
- 6 fragmentos, en **orden fijo**: el soporte de verdad de cualquier capítulo muestra **el siguiente que no se ha leído**.
- **Forma fija:** cada fragmento se escribe **una sola vez**. Si un capítulo posterior vuelve a mostrar el fragmento 1, es el mismo texto.
- Un fragmento cuenta solo si se lee **completo**.

Y de `diseno/cap3/diseno.md`, «Verdad en el cap. 3» (V-1 a V-6).

## 1. Dónde vive cada cosa

| qué | dónde | quién lo escribe |
|---|---|---|
| Texto de cada página de un fragmento | `shared/verdad/fragmento-N.twee`, pasajes `_frag/verdad/N/pagina/1`, `/2`… | **implementacion**, desde la ficha aprobada |
| Reacción que va **con** un fragmento (por ejemplo, V-4 con el fragmento 1: los brazos y las cicatrices) | el mismo fichero, pasaje `_frag/verdad/N/reaccion` (opcional; con sus variantes `(if:)` según `$estado`) | **implementacion** |
| Fichas de esas páginas y reacciones | `diseno/verdad/fragmento-N-pagina-P.md` y `diseno/verdad/fragmento-N-reaccion.md`, con `capitulo: verdad` e `id: verdad/N/pagina/P` | diseno-capitulos (esqueleto), preparacion-pasaje, generacion-pasaje, implementacion; como cualquier ficha |
| Lector común (abrir, paginar, «completo», sumar la Verdad, mostrar la reacción) | `shared/logic/verdad.twee` | **arquitectura** |
| El **soporte** de cada capítulo (dónde está el documento, qué se ve antes y después, lo que cuelga de leerlo completo: V-3) | `Capitulo N/fuente/` | **implementacion** |

*Porqué:* un fragmento no pertenece a ningún capítulo. Si viviera en el capítulo donde aparece por primera vez, el cap. 4 dependería de la carpeta del cap. 3 (opción B, descartada). Una copia por capítulo va contra la regla 7 y M-11 (opción C, descartada).

**Build:** `tools/build.sh N` incluye `shared/verdad/` solo desde el cap. 3. Así el texto de los fragmentos no está en el HTML de los capítulos 1 y 2, que cualquiera puede leer con «ver código fuente». En el HTML del cap. 3 y siguientes están **todos** los fragmentos escritos, aunque el capítulo solo muestre el siguiente. Es un spoiler para quien lea el HTML, como ya pasa con las tablas del código encadenado.

## 2. Contrato del lector (`shared/logic/verdad.twee`)

Estado: `$estado's verdad` (fragmentos leídos completos, 0-6; no existe hasta que el código de entrada o la primera lectura la escriben) y `$lectura`, la lectura en curso:

| clave | qué es |
|---|---|
| `fragmento` | el que se está leyendo: `$estado's verdad + 1` al abrir |
| `pagina`, `paginas` | página actual y total. El total se cuenta con los pasajes `_frag/verdad/N/pagina/…` que existan; no hay tabla aparte |
| `completo` | se ha llegado a la última página **en esta lectura** (V-2). Retroceder no lo quita; cerrar y volver a abrir empieza otra lectura desde la página 1 |
| `contado` | la Verdad ya se ha sumado por esta lectura |

| fragmento | dónde se muestra | qué hace |
|---|---|---|
| `_frag/verdad/enlace_abrir` | en el soporte | Con `_texto`, `_destino` y `_sin_fragmento` definidos antes: si existe el siguiente fragmento, pinta el enlace `_texto`. El enlace abre la lectura y va a `_destino`, que se escribe **literal**, `(set:_destino to "Pasaje")`: así el lint y `comprobar_grafo.py` ven el enlace del soporte al pasaje de lectura (T-059). Si no queda fragmento (los 6 leídos o el siguiente sin escribir), pinta `_sin_fragmento`, que puede ser `""` |
| `_frag/verdad/pagina` | en el pasaje de lectura del capítulo | la página actual |
| `_frag/verdad/navegacion` | en el pasaje de lectura | «← Anterior» y «Siguiente →», que vuelven al mismo pasaje. El envoltorio (por ejemplo `<div class="nav-libro">`) y el enlace de cerrar son del capítulo |
| `_frag/verdad/completar` | al cerrar (en el enlace o al principio del pasaje de cierre) | si la lectura fue completa, `$estado's verdad` + 1, acotado a 6, **una vez por lectura**. Se puede mostrar sin `(link:)` porque lleva la guarda `contado` (regla 4) |
| `_frag/verdad/reaccion` | en el pasaje de cierre, si el capítulo quiere | la reacción del fragmento leído, si existe y la lectura fue completa. Antes hay que definir las temporales que pida esa reacción (tabla de abajo) |

**Temporales que pide cada reacción** (T-069, decidido por el autor: opción a). La reacción de un fragmento no lee claves de ningún capítulo: lo que dependa del capítulo se lo pasa quien la muestra en una temporal, igual que `_texto`/`_destino` a `enlace_abrir`. Solo la piden las reacciones que la usan:

| fragmento | temporal | valores | quién la define |
|---|---|---|---|
| 1 | `_brazos` | `"marcados"` o `"limpios"` (V-4; ficha `diseno/verdad/fragmento-1-reaccion.md`) | en el cap. 3, «Expediente Completo», según D-15 |
| 2 | `_cheshire` | `"presente"` o `"ausente"` (ficha `diseno/verdad/fragmento-2-reaccion.md`, T-170) | el cierre de cada soporte de la grabadora (desde el cap. 4), según si Cheshire acompaña a Samantha en ese momento (T-038) |
| 3 | `_cheshire` y `_charlas_dibujo` | `_cheshire`, como en el 2. `_charlas_dibujo`: `"completas"` si tuvieron las tres charlas del cap. 4, `"incompletas"` si no (ficha `diseno/verdad/fragmento-3-reaccion.md`, T-217). Las dos siempre, aunque Cheshire no esté | el cierre de cada soporte del diario (desde el cap. 5): `(set:_charlas_dibujo to (cond:$estado's registro's charlas_cap4 is "3", "completas", "incompletas"))`; con `desconocido` sale «incompletas» |

Regla para el capítulo: **el pasaje de cierre define, antes de `(display:"_frag/verdad/reaccion")`, las temporales de todo fragmento que se pueda leer en ese capítulo.** Si falta una, Harlowe pinta un error en pantalla (§3). Un fragmento nuevo cuya reacción pida otra temporal se añade a esta tabla, y los capítulos donde se pueda leer la definen.

Lo que cuelga de leer completo **en cada capítulo** (en el cap. 3: cerrar la consulta, que aparezca Marta, afinidad −5; V-3) lo decide el capítulo con `$lectura's completo`, no el lector.

Ejemplo de soporte en un capítulo:

```
{
(set:_texto to "Abrir el expediente")
(set:_destino to "Expediente")
(set:_sin_fragmento to "")
}(display:"_frag/verdad/enlace_abrir")

:: Expediente
(display:"_frag/verdad/pagina")
<div class="nav-libro">(display:"_frag/verdad/navegacion")</div>
[[Cerrar expediente|Cerrar]]

:: Cerrar
(display:"_frag/verdad/completar")
(if:$lectura's completo)[ …Expediente Completo… (display:"_frag/verdad/reaccion") ]
(else:)[ …Expediente Incompleto… ]
```

## 3. Comprobado en Harlowe 3.3.9

- `(passages: where its name contains _prefijo)` cuenta las páginas. `starts with` **no existe** en 3.3.9. `contains` sobre el prefijo completo (`_frag/verdad/1/pagina/`) no se confunde con el fragmento 11, que no hay.
- `(goto:(passage:)'s name)` dentro de un enlace de un pasaje mostrado con `(display:)` vuelve al pasaje **visitado**, no al mostrado.
- Las variables temporales que crea un pasaje mostrado **no** vuelven al que lo muestra. Por eso las salidas del lector van en `$lectura` y los parámetros de entrada en temporales de quien lo muestra, como en el código encadenado. Leer una temporal no definida es un error: `_sin_fragmento` es obligatoria.
- Un pasaje mostrado con `(display:)` dentro de otro (cierre → `_frag/verdad/reaccion` → `_frag/verdad/N/reaccion`) **sí lee** las temporales del pasaje visitado. Si no están definidas, el error sale en pantalla («There isn't a temp variable named _brazos in this place.») y un `(if:)`/`(else:)` que la lea se rompe y pinta las dos ramas (comprobado para T-069).

## 4. Prueba

`python3 tools/test_verdad.py` compila `shared/logic` + `tests/verdad/` (arnés y fragmentos de prueba) y lo juega en Chromium. Comprueba:
- el siguiente fragmento sin leer;
- la paginación;
- que leer a medias no cuenta;
- que llegar a la última página y retroceder sí cuenta;
- que la Verdad suma una sola vez;
- la reacción;
- qué pasa cuando no queda fragmento.

Después compila el mismo arnés con los **fragmentos reales** de `shared/verdad/` (en lugar de los de prueba) y los lee enteros, en orden (T-177):
- cada página, sin `tw-error`;
- las acotaciones entre corchetes de la fuente (`//\`[clic]\`//`), visibles con sus corchetes; una sin escapar hace fallar la prueba;
- cada reacción con los dos valores de su temporal: `_brazos` «marcados» y «limpios» (fragmento 1) `_cheshire` «presente» y «ausente» (fragmento 2), y las tres versiones del fragmento 3 (`_cheshire` y `_charlas_dibujo`).

Un fragmento nuevo se lee solo; si su reacción usa una temporal, hay que añadir sus casos a `REACCIONES` en `tools/test_verdad.py` y su enlace al arnés (`tests/verdad/arnes.twee`).

Va en el trabajo `codigo` de la CI.

## 5. Estado y lo que sigue

- **Hechos:** el fragmento 1 (`shared/verdad/fragmento-1.twee`: tres páginas del expediente y la reacción V-4, T-005/T-029), el fragmento 2 (`shared/verdad/fragmento-2.twee`: dos hojas de la cinta de Hartmann y la reacción con `_cheshire`, T-175) y el fragmento 3 (`shared/verdad/fragmento-3.twee`: tres hojas del diario de Justin y la reacción con `_cheshire` y `_charlas_dibujo`, T-221; aún sin soporte, llega con el cap. 5). Las acotaciones de la cinta escapan los corchetes con verbatim (`docs/HARLOWE-TRAMPAS.md`, T-176).
- **Sigue:** el soporte del cap. 4 está diseñado (`diseno/cap4/diseno.md`, D4-17 a D4-19: `Papeles`, con `_brazos` y `_cheshire`); los de los caps. 5-7, con T-038. El soporte de la grabadora narra que Samantha pulsa play y su cierre define `_cheshire`; no narra que la cinta se para, porque ya lo hace la reacción.
