# Tests del juego

Objetivo: poder dar por bueno un HTML generado sin jugarlo entero a mano.

## Qué se comprueba
| Nivel | Qué | Dónde |
|---|---|---|
| Estático | Enlaces rotos, variables sin asignar, pasajes vacíos; también los destinos indirectos `_destino` y la clave `"pasaje"` de las tablas `datos` (T-059) | `tools/lint_twee.py` |
| Compilación | Tweego compila con Harlowe 3.3.9 | `tools/build.sh N` |
| Flujo por roles | Fichas, pendientes, diseño de capítulo vs. enlaces, pasaje vs. ficha, revisión mecánica de texto (markup roto) | `tools/comprobar_flujo.sh` (trabajo `basico` de la CI) |
| **Recorridos** | Se recorre el grafo de pantallas y paseos aleatorios con semilla, y se comparan con un dorado | `tools/test_recorridos.py` |
| Código entre capítulos | Lógica y tablas de `shared/logic/codigo*.twee`: la palabra del cap. 2 al empezar el cap. 3 (antiguas, normalización, el contador de intentos con su tope de 3, T-080) y, desde el cap. 4, `PALABRA_REGISTRO_C_A` (piezas, longitudes por versión, letras y carácter de control, versiones antiguas con `desconocido`) e ida y vuelta (ver `docs/CODIGO-ENCADENADO.md`; P-003) | `tools/test_codigo.py` (trabajo `codigo` de la CI; `--estatico`, sin navegador, va en `comprobar_flujo.sh`) |
| Lector de la Verdad | `shared/logic/verdad.twee`: siguiente fragmento, paginación, «completo», la Verdad suma una vez, reacción; y los fragmentos reales de `shared/verdad/` sin errores, con las acotaciones visibles y cada reacción con sus temporales (T-177; ver `docs/VERDAD.md`) | `tools/test_verdad.py` (trabajo `codigo` de la CI) |
| HUD, cordura y Game Over | `shared/juego/`: niveles y colores del HUD, sin afinidad, `no-hud`, cordura de 0 a 4, con cordura 0 todo enlace lleva a `Game Over` (D-05), reinicio, afinidad de 0 a 100 con `_frag/afinidad/cambiar` (T-057) (ver `docs/JUEGO.md`) | `tools/test_juego.py` (trabajo `codigo` de la CI) |
| Reacciones al código | `Comprobación del código`: reacción común por resultado (con saltos de línea y nivel por intentos), añadido del capítulo, reintentar o empezar el capítulo con el código aplicado, error si falta una reacción; cuando `shared/comun/` tenga reacciones, que estén todas las que puede producir un capítulo (`incompleto`, desde el cap. 4; T-077) (ver `docs/CODIGO-ENCADENADO.md` §5 bis) | `tools/test_codigo_reaccion.py` (trabajo `codigo` de la CI) |
| Aviso de contenido | `_frag/aviso/continuar`: cada capítulo empieza en el aviso común y «Continuar» lleva a su pasaje `inicio-capitulo`; error visible si falta; «no volver a mostrar este aviso» (T-074) lo salta en el otro capítulo, en una carga nueva y tras `(restart:)` (ver `docs/JUEGO.md` §6) | `tools/test_aviso.py` (trabajo `codigo` de la CI) |
| Combinaciones alcanzables | Qué combinaciones de decisiones alcanza un capítulo al terminar y qué palabra escribe para cada una; avisa si aparece una nueva (cota inferior: paseos aleatorios). Guarda la lista en `tests/combinaciones/`, que usa `test_codigo.py --estatico` | `tools/contar_combinaciones.py N [--paseos 3000] [--guardar]` (a mano; lento, fuera de la CI). En el cap. 3, `tools/confirmar_combinaciones.py` juega una ruta por cada una de las 14 (T-041) |

Un capítulo **a medio migrar** (con `Capitulo N/deployment/`, como el 3 hasta T-126) no se publica (`deploy.yml`, `tools/portada.py`), no tiene test de recorridos (`tools/pruebas_ci.py`) y `comprobar_flujo.sh` compara su grafo con `comprobar_grafo.py N --parcial` (solo lo ya migrado). Al borrar el `deployment` todo eso pasa a ser lo normal.

## Cómo funcionan los recorridos
1. Un navegador (Chromium con Playwright) abre el HTML y hace clic en cada opción hasta no encontrar pantallas nuevas (**grafo de pantallas**).
2. Una **pantalla** = texto visible (con sus saltos de línea) + opciones + valor de todas las variables de Harlowe (se leen con el modo debug de Harlowe, en una copia temporal). En esa copia se sube también el tope del panel de variables de Harlowe 3.3.9, que deja de añadir filas pasadas 500 contando las anidadas: con tablas grandes, como el registro del código del cap. 4 (T-180), las últimas variables creadas no salían y el test las daba por ausentes.
3. Como el estado oculto (cuchillo, enfermera, etc.) multiplica las combinaciones, además se hacen **paseos aleatorios con semilla** completos. Las semillas no son al azar: `--seleccionar N` prueba N y guarda en `tests/semillas/` las que cubren más pantallas y más códigos finales.
4. El resultado se compara, enlace a enlace y paso a paso, con el **dorado**: el último HTML aprobado, guardado en `tests/dorado/capitulo-N.json`.
5. En cada pantalla también se busca: errores de Harlowe, `undefined`/`NaN`, macros sin interpretar y pantallas sin salida.

**Campos de texto** (T-126). Una pantalla con un campo (`(input:)`) no se puede jugar solo pulsando enlaces. `entradas(N)` en `tools/test_recorridos.py` dice, por capítulo, qué valores se prueban en el enlace que envía el campo; cada valor es una opción distinta (se rellena el campo y se pulsa el enlace), y los demás enlaces siguen siendo una opción cada uno. En el cap. 3:
- «Entregar la clave» (`Recapitulación`): vacío, una palabra errónea y las 20 palabras de la tabla del cap. 2 (las lee de `shared/logic/codigo_datos.twee`, UNKNOWN incluida).
- «Probar la combinación» (`Candado`): `0812` (M-13) y una mala.

En el cap. 4 (T-187), «Entregar la clave» prueba el campo vacío, seis claves válidas del cap. 3, una con la PALABRA mala (Cheshire dice qué pieza falla) y una incompleta, `KNIFE`, una palabra del cap. 2 sola (reacción común `incompleto`, T-194). Las válidas se generan al vuelo (`_claves_cap3()`, con `codificar()` de `tools/test_codigo.py`), una por rama de entrada del diseño: por la puerta sin nada; por el patio con el dibujo; Cheshire en la valla (escalera visitada) con el encuentro del cap. 2; el dibujo desde el cap. 3 tras ver al chico; Verdad 1 (la grabadora) con los brazos marcados; y una de la versión de 14 posiciones (escalera desconocida). Cordura y afinidad van variadas (las cuatro palabras de tramo). La lista está en `_CLAVES_CAP4`.

`tools/preparar_implementacion.py` da ADAPTAR si un capítulo pide la clave (`pedir-codigo`) y «Entregar la clave» no está en `entradas(N)`: la ficha de `Recapitulación` no lleva el campo en el texto, así que la regla del campo no la ve.

Un capítulo sin campos (los caps. 1 y 2) tiene exactamente las mismas opciones que antes, así que sus dorados no cambian. `tools/contar_combinaciones.py` usa la misma tabla.

**Los caps. 3 y 4 no recorren el grafo entero** (`grafo_completo(N)`): cada clave multiplica el capítulo entero y cada pantalla se vuelve a jugar desde el principio, así que no acabaría. Su dorado es la pantalla inicial más los **paseos con semilla**, elegidos con `--seleccionar` por cobertura de pantallas y de códigos finales. Un paseo dura unos 15 s por proceso. Lo que los paseos no alcanzan (los encuentros con Marta tras leer el expediente, la 207) lo cubre el arnés de `tools/jugar_capitulo.py`, que se usa a mano al implementar.

Un párrafo pegado, una variable que cambia, una opción que desaparece o un código final distinto hacen fallar el test y muestran exactamente dónde.

## Uso
```
pip install playwright --break-system-packages && playwright install chromium   # una vez
# Si ya hay un Chromium de Playwright instalado (p. ej. en /opt/pw-browsers), sin «playwright install»: instalar el
# playwright de pip en la MISMA versión que ese navegador (p. ej. la del playwright de Node: pip install playwright==1.63.0)
python3 tools/test_recorridos.py 2                 # compara Capitulo 2/build/index.html con el dorado
python3 tools/test_recorridos.py 2 --html /ruta/otro.html
python3 tools/test_recorridos.py 2 --actualizar    # graba el dorado nuevo
python3 tools/test_recorridos.py 2 --seleccionar 200   # (rara vez) elegir de nuevo las semillas si cambia mucho el juego
```
Código de salida 0 = idéntico al dorado; 1 = diferencias.

## Qué se prueba en la CI
`.github/workflows/build.yml` está hecho para gastar pocos minutos: con el repo privado, GitHub da 2.000 al mes y cobra cada trabajo por minutos enteros. En diciembre de 2026 se gastaron unos 4.200, la mayoría en repetir pruebas idénticas (T-205).
- **`basico`**, en cada subida (alrededor de un minuto): lint y build de los caps. 1 y 2, `comprobar_flujo.sh` y qué pruebas con navegador hacen falta. El diccionario de ortografía sale de la caché de GitHub: una rama ve la suya y la de `master`, así que la primera subida de una rama nueva lo descarga si `master` no lo tiene. GitHub la borra tras 7 días sin uso.
- **`navegador`**, un trabajo por prueba pendiente: `codigo` (las cinco piezas comunes) y `recorridos N`. `tools/pruebas_ci.py` calcula la **huella** de cada una: el resumen de todos los ficheros que pueden cambiar su resultado. Cuando pasa, se guarda un artefacto `prueba-ok-…-<huella>` (90 días), que vale para todas las ramas:
  - **Lo que ya pasó con el mismo contenido no se repite.** Un capítulo probado en su rama no se vuelve a probar al llegar a `integration`; una subida de `bible/`, `diseno/`, `web/` o `pendientes.md` no prueba nada.
  - **Una prueba que falla se repite en cada subida** hasta que pase, aunque la subida no toque ese capítulo.
  - **Una subida nueva para la prueba en marcha** de la misma rama, salvo que esté probando el mismo contenido: entonces espera y, si pasa, no la repite.

`python3 tools/pruebas_ci.py` enseña las huellas en local, y `--ficheros "recorridos 3"`, qué entra en una. **Si un test empieza a leer otro fichero o `tools/build.sh` otra carpeta, tiene que entrar en `prefijos()`**; si no, la CI se saltaría cambios. `tools/test_pruebas_ci.py` lo comprueba para las carpetas de `build.sh` y los módulos importados, no para los demás ficheros.

**Repetirlo todo** (por ejemplo, si se sospecha del entorno): Actions → build → Run workflow → `todo`. La versión de Playwright está fijada en el workflow; cambiarla cambia todas las huellas.

En local, siempre puedes lanzar `python3 tools/test_recorridos.py N`.

## Cuándo se actualiza el dorado
Solo cuando el cambio es **intencionado** (texto reescrito, escena nueva). Flujo:
1. Compila y ejecuta el test: falla y lista las diferencias.
2. Compruebas que son exactamente las que querías.
3. `--actualizar`, y el cambio del dorado va **en el mismo commit** que el cambio de texto. Así el diff de `tests/dorado/` es el registro de qué ha cambiado en el juego.
4. `python3 tools/comparar_dorado.py N` enseña qué líneas de texto, variables y opciones cambian, y en cuántas pantallas (empareja cada una con la vieja más parecida; T-203): el diff de git del dorado es ilegible, porque una pantalla que cambia sale como borrada y otra nueva (T-143).

## Refactors de estado (sin cambiar el texto)
Un refactor que solo cambia **cómo se guarda** el estado no regraba el dorado: debe pasar tal cual. Para eso `tools/test_recorridos.py` normaliza el dorado y las pantallas nuevas antes de comparar:
- `ALIAS_VARIABLES`: renombres (nombre antiguo → nuevo).
- `MIGRACIONES_VARIABLES`: varias variables antiguas → una nueva, con una tabla que da el valor nuevo para **cada** combinación de valores antiguos. Si aparece una combinación que no está en la tabla, la variable vale `NO MIGRABLE: …` y el test falla.
- `DATAMAPS_ESTADO`: datamaps de estado agrupado (`$estado`) cuyas claves se leen como variables (`estado.cuchillo`) en lugar de su resumen.

Cuando el autor lo aprueba, se regraba el dorado con `--actualizar` y se quita la migración (hecho con el cuchillo del cap. 2 en T-013: antes de grabar se comprobó que el texto, los enlaces, el grafo y los paseos eran idénticos y que solo cambiaban las variables migradas).

## Qué no cubre
- Combinaciones de estado oculto que ni el grafo ni las semillas elegidas lleguen a recorrer (se cubre mucho, no todo: es muestreo). Si añades una rama nueva, vuelve a ejecutar `--seleccionar`.
- Audio e imágenes: solo se comprueba que el texto no se rompe.
- Calidad o coherencia del texto con el canon: eso es el control de calidad de la Biblia.
- Maquetación visual (colores, tipografía): se compara el texto, no capturas.
- Las líneas vacías: Harlowe las pinta como `<tw-consecutive-br>`, que `innerText` no cuenta, así que poner o quitar una línea vacía no cambia el dorado (T-143). Sí lo cambian un `<br>` y un bloque HTML (`<div>`). La maquetación la comprueba `tools/maquetar_texto.py`.
- Si se añade `(random:)` o temporizadores (`(live:)`), el test deja de ser determinista y habría que fijarlos.
