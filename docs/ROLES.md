# Roles de trabajo

Cada sesión de trabajo tiene **un rol**. Un rol escribe en sus carpetas y en ninguna más. Lo que se sale de su rol no se hace: se anota en `pendientes.md` con el rol que debe hacerlo.

## Cómo se abre una sesión
- **Sabes qué quieres:** un mensaje de una línea: `Rol: diseno-narrativo. Tarea: T-001` (o la tarea en texto libre). La sesión lee este documento y `prompts/roles/<rol>.md`, y empieza.
- **No lo sabes:** `Triaje`. La sesión lee `pendientes.md`, lista lo que bloquea avance por orden de prioridad, recomienda la primera tarea y, cuando el autor decide, prepara el mensaje de una línea para la sesión nueva.
- Sin rol indicado, la IA **pregunta** qué rol toca antes de hacer nada.
- **Al terminar:** `/cierre-sesion` (`.claude/skills/cierre-sesion/SKILL.md`) revisa la documentación, guarda en `tools/` los scripts útiles, deja en `pendientes.md` la sección «Siguiente sesión» con la línea para abrirla y su proceso, hace el commit local y pide `/clear`.

## Reglas comunes
1. Un rol escribe solo en sus carpetas (tabla de abajo). Todo lo demás es de solo lectura.
2. Si algo se sale del rol: no se modifica nada; se añade un pendiente (qué hay que hacer y qué rol lo hace).
3. **Subidas a git (T-132):** en la rama de trabajo de la sesión (la del capítulo o la tarea, p. ej. `capitulo-4`, `retrospectiva`) se sube sin preguntar cuando pasan las comprobaciones de «Antes de dar nada por terminado»; a `integration` y a `master` (merge o push), solo con aprobación explícita del autor. Nunca se fuerza un push ni se borra una rama sin que lo pida el autor. Los commits locales siempre están permitidos.
4. El canon manda: `bible/` > memoria de la IA. Lo que no está en el canon ni en la ficha **no se inventa**: se marca como DUDA con 2-3 opciones.
5. Quien crea no revisa lo suyo: las revisiones de un trabajo se hacen en otra sesión.
6. Las decisiones del autor dichas en la sesión se escriben en el fichero que corresponde en ese momento. La conversación no es la memoria; los ficheros sí.

## Mapa de carpetas
| Carpeta | Contenido | Único rol que escribe |
|---|---|---|
| `bible/` (menos lo indicado abajo) | canon: personajes, lugares, estilo, mundo, cronología, hilos, resúmenes de capítulo, `pendientes.md` de dudas de canon (P-xx), propuestas | **Diseño narrativo** |
| `diseno/_borrador-*.md`, `diseno/verdad/_borrador-*.md` | borradores de las sesiones de brainstorming con el autor: sus mensajes literales y cada punto marcado como ACORDADO, PROPUESTA o DUDA. **No son canon:** lo aceptado pasa a `bible/` (Diseño narrativo) y al diseño del capítulo (T-209) | **Diseño de capítulos** y **Diseño narrativo** |
| `diseno/capN/diseno.md` | estructura y grafo del capítulo | **Diseño de capítulos** |
| `diseno/capN/esquema-autor.md` | esquema literal del autor para el capítulo (no es una ficha) | **Diseño de capítulos** |
| `diseno/capN/fichas/` | una ficha por pasaje (esqueleto → completa) | Diseño de capítulos (esqueleto), Preparación (ficha y `narración`), Generación (`narración enriquecida`). Cada uno solo toca su campo |
| `diseno/verdad/` | fichas de los fragmentos de la Verdad, una por página o reacción (`capitulo: verdad`; no pertenecen a ningún capítulo, `docs/VERDAD.md`) | los mismos roles y pasos que `diseno/capN/fichas/` |
| `shared/verdad/` | texto de los fragmentos de la Verdad (`_frag/verdad/N/…`), desde fichas aprobadas | **Implementación** (Arquitectura mantiene el lector, `shared/logic/verdad.twee`) |
| `diseno/comun/` | fichas del texto narrativo común a varios capítulos que no es de la Verdad, por ejemplo el Game Over (`capitulo: comun`, `docs/JUEGO.md`) | los mismos roles y pasos que `diseno/capN/fichas/` |
| `shared/aviso/` | texto del aviso de contenido (pasaje `Aviso de contenido`, T-039), desde su ficha aprobada en `diseno/comun/` (`capitulo: aviso`); entra en **todos** los capítulos | **Implementación** (Arquitectura mantiene `_frag/aviso/continuar`) |
| `shared/comun/` | ese texto común (pasaje `Game Over`…), desde fichas aprobadas | **Implementación** (Arquitectura mantiene el HUD, la cordura y el desvío de `shared/juego/`) |
| `diseno/arte/` | guía de arte del estilo narrativo: método, bloques de estilo, fichas visuales de los personajes y registro de imágenes (`diseno/arte/README.md`) | **Arte** (los scripts que usa, `tools/prompt_arte.py`, `tools/imagen_arte.py` y `tools/titulo_poster.py`, son de **Arquitectura**) |
| `Concept Art/` | imágenes aprobadas: referencias y hojas de personajes, escenas y pósters, cada una con su versión y su fila en el registro | **Arte**: añade versiones nuevas; nunca sobrescribe ni borra sin que lo pida el autor (T-148) |
| `Capitulo N/fuente/` | código Harlowe | **Implementación** |
| `tools/`, `docs/`, `shared/`, `tests/`, `prompts/`, `.github/`, `.claude/` (skills), `AGENTS.md`, `README.md` | arquitectura | **Arquitectura** |
| `pendientes.md` (raíz) | tareas entre roles (T-xxx) | todos **añaden**; cada rol solo cierra las suyas |
| `pendientes-archivo.md` (raíz) | tareas `hecha`, sacadas de `pendientes.md` con `python3 tools/pendientes.py --archivar` (T-129) | todos, solo con `--archivar`; no se editan a mano |

`diseno/_plantilla.md` es la plantilla de ficha y `diseno/ejemplo-cap1-bano.md` un ejemplo (las mantiene Arquitectura).

## Contratos
| Rol | Lee | Entrega | Se detiene y anota pendiente cuando… |
|---|---|---|---|
| **arquitectura** | todo | repo, build, tests, refactor de código, reorganizar documentos | habría que cambiar **texto narrativo** (de `bible/` o de pasajes): lo mueve, nunca lo reescribe |
| **diseno-narrativo** | `bible/`, hilos, control de calidad | cambios de canon con su porqué y estado; hace de **editor**: dice si una idea es buena, mala o mejorable, y propone descartarla si hace falta | una idea choca con el canon sin un motivo escrito |
| **diseno-capitulos** | `bible/`, diseños previos, el `.twee` del capítulo si existe | `diseno.md` (grafo en Mermaid + tabla de transiciones, información que debe aparecer, decisiones importantes, pasajes necesarios) y un **esqueleto de ficha** por pasaje | falta canon: pendiente para diseno-narrativo |
| **preparacion-pasaje** | ficha, `bible/`, **el texto del autor** y lo hablado con él (esquema y borradores del capítulo) | ficha completa con el campo `narración` (texto del autor, pulido tras un brainstorming; los huecos que deja o lo que pide proponer, con lo hablado, aceptado por él y marcado en la ficha; T-182) | no hay texto del autor ni nada hablado sobre la escena, ni pide que se proponga: la ficha se queda en *esqueleto* y se anota pendiente para el autor |
| **generacion-pasaje** | ficha preparada, `bible/estilo.md` | `narración enriquecida`, más listas **AÑADIDOS** y **DUDAS** | la ficha no está preparada, o hace falta inventar algo |
| **arte** | `bible/`, el texto y las fichas de la escena, `diseno/arte/`, `Concept Art/` | prompts para Gemini con `tools/prompt_arte.py`, revisión de cada resultado contra fichas y canon, ediciones de una en una, imagen aprobada en `Concept Art/` y su entrada en `diseno/arte/registro.md` (proceso: skill `.claude/skills/arte/`) | la imagen necesita un rasgo que no está en el canon ni en la ficha visual (DUDA; si es canon, pendiente para diseno-narrativo), o una imagen pública enseñaría un `SPOILER-NO-REVELAR` |
| **implementacion** | ficha aprobada | pasaje en Harlowe 3.3.9 en `fuente/`; lint, build y test; corrección de pasajes ya publicados (siempre vía pendiente) | la ficha no tiene `narración enriquecida` **aprobada por el autor** |

`docs/roles.json` es la versión legible por máquina de esta tabla. Al terminar una sesión: `python3 tools/comprobar_rol.py <rol>` (cambios sin commitear) o `--contra <rama base>` (incluye los commits). Falla si se tocó una ruta de otro rol. Prueba del propio comprobador: `python3 tools/test_comprobar_rol.py`.

`python3 tools/comprobar_grafo.py N` compara `diseno/capN/diseno.md` (tablas «Pasajes» y «Transiciones» y el grafo Mermaid) con los enlaces reales de `Capitulo N/fuente/`; plantilla en `diseno/_plantilla-diseno.md`. Con `--generar` saca un borrador del diseño de un capítulo ya escrito. Además de los enlaces escritos, el lint y `comprobar_grafo.py` reconocen dos transiciones indirectas (T-059): `(set:_destino to "X")` es un enlace a X (la temporal `_destino` se reserva para «pasaje al que se va», como en `_frag/verdad/enlace_abrir`), y un pasaje que muestra con `(display:)` una tabla con la etiqueta `datos` enlaza con cada valor literal de su clave `"pasaje"` (el menú del hall del cap. 3 y `_datos/cap3/destinos`). Una tabla de destinos que use otro nombre de clave, o un destino que no sea texto literal, no se ve. Prueba: `python3 tools/test_comprobar_grafo.py`.

`python3 tools/revisar_texto.py <ficha.md | carpeta fuente | texto>` es la revisión mecánica previa a la aprobación del autor: semáforo OK / AVISO / BLOQUEA por pasaje (markup roto, puntuación, diálogo, nombres de canon, palabras comodín, longitud ±20 % y enlaces/macros frente a «Narración»). Solo BLOQUEA (markup roto o enlaces/macros distintos de la base) devuelve error; los avisos los decide el autor. Dos reglas opcionales, solo AVISO (T-056, `docs/informes/T-009-revision-texto.md`): `--ortografia` (Hunspell es_ES con `spylls` y `tools/diccionario-proyecto.txt`, que decide el autor) y `--tiempo-verbal` (spaCy: narración con 3 o más verbos en pasado y más del 60 %, EST-01; no se aplica a `_frag/verdad/…`, a pasajes con etiqueta `documento` o `recuerdo` ni a fichas con `capitulo: verdad`). La CI las instala en el trabajo `basico`; en local, si faltan, se omiten con aviso. No ven las erratas que forman otra palabra válida («mi» por «mí», «centro» por «centró»). Prueba: `python3 tools/test_revisar_texto.py`. Para montar el borrador de generacion-pasaje: `python3 tools/rellenar_ficha.py <ficha.md> <carpeta> --salida <copia.md>` (las tres secciones desde `.txt`, `.add` y `.dud`); se le pasa `revisar_texto.py` a la copia y, con la aprobación del autor, se aplica igual a la ficha con `--estado enriquecida`.

`python3 tools/comprobar_pasaje.py <ficha|diseno>` comprueba que el pasaje de `fuente/` (campo `pasaje:` de la ficha, obligatorio desde «implementada») tiene exactamente el texto y el markup de «Narración enriquecida» o, si no, el mismo texto (por líneas, T-005: fichas por bloques o con markup que añade el contrato; ver el docstring) (se ignoran los comentarios `<!-- -->` y los espacios finales). En un capítulo, un `(display:)` literal a un pasaje de `shared/comun/` cuenta como su texto (T-191): el texto común a varios capítulos vive una vez y cada uno lo compara con su ficha. **`tools/comprobar_flujo.sh` ejecuta todas las comprobaciones de este documento** y es lo que corre el trabajo `basico` de la CI (con `BASE=<rama base>` comprueba además que ninguna ficha salte de estado).

## Estados de ficha
`esqueleto → preparada → enriquecida → aprobada → implementada → verificada`

| Paso | Lo hace | Condición |
|---|---|---|
| esqueleto | diseno-capitulos | — |
| preparada | preparacion-pasaje | campo `narración` rellenado con texto del autor (con huecos completados a partir de lo hablado y aceptados por él, T-182) |
| enriquecida | generacion-pasaje | campo `narración enriquecida` + AÑADIDOS y DUDAS |
| aprobada | **autor** | revisión del autor (con informe de revisión mecánica cuando exista) |
| implementada | implementacion | pasaje en `fuente/`, lint y build correctos |
| verificada | implementacion | test de recorridos pasa, y el autor ha jugado el pasaje |

Un rol mueve la ficha **un solo paso**. `python3 tools/comprobar_ficha.py <ficha|carpeta>` comprueba las puertas (con `--contra-git HEAD` también que no se salten pasos; la CI lo comprueba en cada subida a una rama de trabajo, no en las fusiones a `integration` y `master`, y en local se ve antes de subir con `BASE=origin/<rama> tools/comprobar_flujo.sh`); `python3 tools/test_comprobar_ficha.py` prueba el propio comprobador. No se puede generar ni implementar un pasaje sin su `narración` previa.

## Prioridad en el triaje
1. Un test o una compilación rota (arquitectura / implementacion).
2. Tareas que bloquean a otras, por este orden de dependencia: canon → diseño de capítulo → ficha → redacción → implementación.
3. Entre iguales, la más antigua.

`python3 tools/pendientes.py` aplica estas reglas a `pendientes.md`, imprime la lista priorizada, las bloqueadas y la línea para abrir la sesión (`--comprobar` valida el formato y dice el siguiente id libre; `--archivar` lleva las tareas `hecha` a `pendientes-archivo.md`; prueba: `python3 tools/test_pendientes.py`). Una tarea urgente lleva «TEST ROTO» o «BUILD ROTO» en su descripción.

## Protocolo de pendientes
Formato en `pendientes.md`: `id · rol responsable · qué hay que hacer · bloquea a · estado (abierta / en curso / bloqueada / hecha)`. Quien detecta algo fuera de su rol lo **añade**, no lo arregla. Cada descripción, en una o dos frases con las rutas y referencias que hagan falta; el detalle largo va al diseño, a la ficha o a un informe en `docs/informes/` (`--comprobar` avisa de más de 1.500 caracteres en una tarea abierta). Las tareas hechas se archivan en `pendientes-archivo.md` al cerrar la sesión; los ids siguen sin repetirse entre los dos ficheros. Las dudas de canon (P-xx) siguen en `bible/pendientes.md`, que gestiona diseno-narrativo; un T-xxx puede enlazarlas.

## Relación con los prompts por tarea (`prompts/`, `tools/prompt.py`)
Los prompts A-E siguen siendo las herramientas de cada rol: A (canon) → diseno-narrativo; B (fichas) → preparacion-pasaje; C (redacción) → generacion-pasaje; D (código) → implementacion; E (extraer canon de lo escrito) → diseno-narrativo, a partir de un pendiente.
