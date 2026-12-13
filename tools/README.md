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
| `comprobar_flujo.sh` | todas las comprobaciones del flujo por roles; es lo que ejecuta la CI (trabajo `flujo`) |
| `lint_twee.py "Capitulo N/fuente" shared/logic` | enlaces rotos, pasajes vacíos y reglas de Harlowe; ve también `(set:_destino to "X")` y la clave `"pasaje"` de las tablas `datos` (T-059) |
| `test_recorridos.py N` | juega el capítulo y compara con el dorado (`--actualizar` para regrabar); ver `docs/TESTS.md` |
| `jugar_capitulo.py N CÓDIGO [enlaces…]` | juega el capítulo en Chromium a mano (también como módulo: `Partida`, con `empezar`, `pulsar`, `texto`, `enlaces`, `hud`, `variable` y `errores`). Para probar una fase o un pasaje nuevo antes de pasar su ficha a «implementada»; acepta carpetas de pasajes de prueba temporales. No es un test con dorado |
| `comprobar_rol.py <rol> --contra <rama>` | la sesión solo tocó rutas de su rol (`docs/roles.json`) |
| `comprobar_grafo.py N` | el grafo de `diseno/capN/diseno.md` coincide con los enlaces del código (`--parcial`: capítulo a medio migrar, solo lo ya migrado) |
| `comprobar_ficha.py <ficha\|carpeta>` | campos obligatorios y puertas de estado de las fichas |
| `comprobar_pasaje.py <carpeta>` | el pasaje implementado coincide con la «narración enriquecida» de su ficha (exacto o por líneas) |
| `revisar_texto.py <ficha>` | revisión mecánica de texto narrativo (OK / AVISO / BLOQUEA); `--ortografia` (Hunspell es_ES con `spylls` y `diccionario-proyecto.txt`) y `--tiempo-verbal` (spaCy, EST-01) son opcionales: instalación en su docstring; no ven las erratas que forman otra palabra («mi» por «mí») |
| `diccionario-proyecto.txt` | palabras propias del proyecto para `--ortografia`; lo decide el autor |
| `comprobar_contenido.py` | demuestra que mover ficheros de texto no cambió su contenido |
| `capitulos_afectados.sh [base]` | capítulos cuyo test hay que ejecutar según lo cambiado |

## Pruebas de piezas comunes
| script | qué prueba |
|---|---|
| `test_codigo.py` | código encadenado entre capítulos (`docs/CODIGO-ENCADENADO.md`) |
| `test_codigo_reaccion.py` | reacción de Cheshire al código de entrada |
| `test_juego.py` | HUD, cordura y Game Over (`docs/JUEGO.md`) |
| `test_verdad.py` | lector de la Verdad (`docs/VERDAD.md`) |
| `test_aviso.py` | aviso de contenido |
| `test_comprobar_*.py`, `test_pendientes.py`, `test_revisar_texto.py`, `test_rellenar_ficha.py` | pruebas de las propias herramientas |

## Flujo con la IA
| script | qué hace |
|---|---|
| `pendientes.py` | triaje de `pendientes.md`: lista priorizada y línea para abrir la siguiente sesión (`--comprobar` valida el formato) |
| `prompt.py` | genera el prompt completo de una tarea, listo para pegar |
| `contexto.py` | paquete de contexto de la Biblia para una IA |
| `contar_combinaciones.py` | combinaciones de decisiones que alcanza un capítulo al terminar |
| `rellenar_ficha.py <ficha> <carpeta>` | escribe «Narración enriquecida», AÑADIDOS y DUDAS desde `<carpeta>/<ficha>.txt`, `.add` y `.dud`; con `--salida` monta el borrador en una copia (para `revisar_texto.py`) y con `--estado enriquecida` lo aplica a la ficha aprobada (generacion-pasaje) |
