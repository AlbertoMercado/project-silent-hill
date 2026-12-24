# Herramientas (`tools/`)

Índice de los scripts del proyecto. Cada uno explica su uso en la cabecera (docstring o comentario `# Uso:`). Se ejecutan desde la raíz del repo. Los mantiene el rol `arquitectura`.

**Al añadir un script:** nombre en `snake_case` español, cabecera con qué hace y `Uso:`, una fila en esta tabla y, si es una comprobación que debe pasar siempre, entrada en `tools/comprobar_flujo.sh` y en «Antes de dar nada por terminado» de `AGENTS.md`. Lo recuerda la skill de cierre de sesión (`.claude/skills/cierre-sesion/SKILL.md`).

## Compilar y publicar
| script | qué hace |
|---|---|
| `build.sh N` / `build.ps1 N` | compila `Capitulo N/fuente` + `shared/` a `Capitulo N/build/index.html` (`--watch` recompila al guardar) |
| `portada.py <carpeta>` | genera la portada (`index.html`) con la lista de capítulos |
| `storyformats/` | Harlowe 3.3.9 para Tweego (ver su README) |

## Comprobaciones
| script | qué hace |
|---|---|
| `comprobar_flujo.sh` | todas las comprobaciones del flujo por roles; es lo que ejecuta la CI (trabajo `basico`) |
| `lint_twee.py "Capitulo N/fuente" shared/logic` | enlaces rotos, pasajes vacíos y reglas de Harlowe; ve también `(set:_destino to "X")` y la clave `"pasaje"` de las tablas `datos` (T-059), y los saltos dobles: `<br>` al final de una línea fuera de `{ }` (T-147) |
| `test_recorridos.py N` | juega el capítulo y compara con el dorado (`--actualizar` para regrabar). Rellena los campos de texto con los valores de `entradas(N)` (la clave y el candado del cap. 3; en el cap. 4, claves del cap. 3 generadas con `test_codigo.py`); desde el cap. 3 el dorado son solo los paseos con semilla, sin el grafo entero; ver `docs/TESTS.md` |
| `comparar_dorado.py N [--contra <rev>]` | tras regrabar un dorado con `--actualizar`: empareja cada pantalla que cambia con la vieja más parecida y enseña qué líneas de texto, variables y enlaces cambian y en cuántas pantallas, para comprobar antes del commit que solo cambia lo buscado (T-143, T-203) |
| `jugar_capitulo.py N CÓDIGO [enlaces…]` | juega el capítulo en Chromium a mano (también como módulo: `Partida`, con `empezar`, `pulsar`, `texto`, `enlaces`, `hud`, `variable` y `errores`). Para probar una fase o un pasaje nuevo antes de pasar su ficha a «implementada»; acepta carpetas de pasajes de prueba temporales. No es un test con dorado |
| `comprobar_rol.py <rol> --contra <rama>` | la sesión solo tocó rutas de su rol (`docs/roles.json`) |
| `comprobar_grafo.py N` | el grafo de `diseno/capN/diseno.md` coincide con los enlaces del código (`--parcial`: capítulo a medio migrar, solo lo ya migrado) |
| `comprobar_ficha.py <ficha\|carpeta>` | campos obligatorios y puertas de estado de las fichas; desde `enriquecida`, avisa de líneas de la narración enriquecida con formas que `comprobar_pasaje.py` exigiría como texto (T-130) |
| `preparar_implementacion.py N` | antes de implementar un capítulo: fichas sin aprobar (BLOQUEA), mecánicas que los tests no saben conducir, como un campo de texto sin su enlace en `entradas()` de `test_recorridos.py` o macros de tiempo y ratón, o una pantalla `pedir-codigo` sin «Entregar la clave» en `entradas()` (ADAPTAR), y formas dudosas de las fichas (AVISO) (T-131) |
| `prompt_arte.py --estilo E --personajes a,b --escena "…"` | prompt de una imagen para Gemini desde la guía de arte (`diseno/arte/`): estilo fijo, descripción de cada personaje tal cual, escena y restricciones, y la lista de referencias que hay que adjuntar (`--lista`: estilos y fichas) |
| `imagen_arte.py info\|cuadricula\|recortar\|comparar\|guardar …` | para el rol `arte`: ver una imagen con cuadrícula o una zona ampliada (con `--aclarar N`, lo que esconde una silueta) antes de aprobarla, comparar dos versiones para ver que una edición solo cambió lo pedido (T-200), y guardarla en `Concept Art/` en PNG sin sobrescribir nunca |
| `titulo_poster.py <póster> <salida> --capitulo N --titulo "…"` · `--avance [--centro Y]` · `--franja "GRANDE" "PEQUEÑA" [--centro Y]` | pone «CAPÍTULO N» y el título a un póster generado sin texto, con la misma tipografía en todos los capítulos (Zilla Slab Bold, `fuentes/`, licencia OFL); con `--avance`, la franja «COMING SOON» en lugar del título (T-202); con `--franja`, la misma franja con las dos líneas que se le den, para anunciar un estreno sobre el póster con título (T-210) |
| `comprobar_pasaje.py <carpeta>` | el pasaje implementado coincide con la «narración enriquecida» de su ficha (exacto o por líneas; un `(display:)` a `shared/comun/` cuenta como su texto, T-191); `--formas <ficha>` dice cómo se tratará cada línea, sin necesitar el pasaje (formas admitidas en `diseno/_plantilla.md`) |
| `revisar_texto.py <ficha>` | revisión mecánica de texto narrativo (OK / AVISO / BLOQUEA); `--ortografia` (Hunspell es_ES con `spylls` y `diccionario-proyecto.txt`) y `--tiempo-verbal` (spaCy, EST-01) son opcionales: instalación en su docstring; no ven las erratas que forman otra palabra («mi» por «mí») |
| `etiquetar_dialogos.py --listar <carpetas>` · `etiquetar_dialogos.py <asignación> --fichas <carpeta>` | pone la etiqueta de hablante con su color (`bible/estilo.md`) a los diálogos sin ella, en pasajes y fichas; el hablante de cada línea lo asigna una persona en la plantilla que saca `--listar` (claves: `--claves`). Para un texto que llega sin etiquetas, como el cap. 3; si `--listar` no saca nada, no falta ninguna |
| `maquetar_texto.py <ficheros o carpetas>` · `--aplicar` | maquetación de `bible/estilo.md` («Maquetación», T-141): líneas vacías entre narración, diálogo y opciones, en pasajes `.twee` y en la «Narración» y «Narración enriquecida» de las fichas; con `--aplicar` las pone y quita sin tocar el texto. No ve las opciones que pinta otro fragmento. Prueba: `test_maquetar_texto.py` (T-142) |
| `diccionario-proyecto.txt` | palabras propias del proyecto para `--ortografia`; lo decide el autor |
| `comprobar_contenido.py` | demuestra que mover ficheros de texto no cambió su contenido |
| `pruebas_ci.py` · `--ficheros "recorridos 3"` | qué pruebas con navegador ejecuta la CI: solo las que no han pasado ya con el mismo contenido (`docs/TESTS.md`, «Qué se prueba en la CI»); en local, enseña la huella de cada una |

## Pruebas de piezas comunes
| script | qué prueba |
|---|---|
| `test_codigo.py` | código entre capítulos con registro posicional (`docs/CODIGO-ENCADENADO.md`; P-003): validación, control replicado en Python, versiones e ida y vuelta |
| `test_codigo_reaccion.py` | reacción de Cheshire al código de entrada |
| `test_juego.py` | HUD, cordura y Game Over (`docs/JUEGO.md`) |
| `test_verdad.py` | lector de la Verdad (`docs/VERDAD.md`) |
| `test_aviso.py` | aviso de contenido |
| `test_comprobar_*.py`, `test_pendientes.py`, `test_comparar_dorado.py`, `test_pruebas_ci.py`, `test_revisar_texto.py`, `test_etiquetar_dialogos.py`, `test_rellenar_ficha.py`, `test_preparar_implementacion.py`, `test_prompt_arte.py` | pruebas de las propias herramientas |

## Flujo con la IA
| script | qué hace |
|---|---|
| `pendientes.py` | triaje de `pendientes.md`: lista priorizada y línea para abrir la siguiente sesión (`--comprobar` valida el formato, contando `pendientes-archivo.md`, y dice el siguiente id libre; `--archivar` lleva allí las tareas `hecha`) |
| `prompt.py` | genera el prompt completo de una tarea, listo para pegar |
| `contexto.py` | paquete de contexto de la Biblia para una IA |
| `contar_combinaciones.py` | combinaciones de decisiones que alcanza un capítulo al terminar (caps. 2 y 3; la palabra es la primera pieza del código) |
| `confirmar_combinaciones.py` | juega el cap. 3 por una ruta para cada una de las 14 combinaciones de su PALABRA y comprueba la palabra con `tests/combinaciones/capitulo-3.json` (T-041; los paseos aleatorios casi nunca llegan a «perdido») |
| `rellenar_ficha.py <ficha> <carpeta>` | escribe «Narración enriquecida», AÑADIDOS y DUDAS desde `<carpeta>/<ficha>.txt`, `.add` y `.dud`; con `--salida` monta el borrador en una copia (para `revisar_texto.py`) y con `--estado enriquecida` lo aplica a la ficha aprobada (generacion-pasaje) |
