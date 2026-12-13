# Project Silent Hill

Historia interactiva de terror psicológico (Twee3 + Harlowe 3.3.9) compilada con Tweego.

## Compilar
1. Instala [Tweego](https://www.motoslave.net/tweego/) y deja `tweego` en el PATH.
2. `tools/build.sh 2` (Linux/Mac/Git Bash) o `.\tools\build.ps1 2` (PowerShell) → `Capitulo 2/build/index.html`.
   El formato Harlowe 3.3.9 ya viene en `tools/storyformats/` (ver su README).
   Con `--watch` recompila al guardar (solo `build.sh`).
3. El lector `web/` lee directamente `fuente/` y `shared/`, igual que `build.sh`: no hace falta ninguna copia.
4. Las imágenes del capítulo van en `Capitulo N/build/resources/`.
5. Ojo: compilar **sobrescribe** `Capitulo N/build/index.html` (el HTML publicado en git). Si solo quieres probar, usa `tweego -o /tmp/prueba.html ...` o descarta el cambio con `git checkout -- "Capitulo N/build/index.html"`.

## Antes de dar un cambio por terminado
```
python3 tools/lint_twee.py "Capitulo N/fuente" shared/logic   # sin enlaces rotos ni pasajes vacíos nuevos
tools/build.sh N                                              # compila
python3 tools/test_recorridos.py N                            # juega el capítulo y compara con el dorado
```
El test necesita Playwright (`pip install playwright && playwright install chromium`). Detalles en `docs/TESTS.md`. La CI de GitHub lo ejecuta solo para los capítulos que han cambiado.

## Carpetas
| Ruta | Contenido |
|---|---|
| `Capitulo N/fuente` | pasajes, **un fichero por localización o escena** (`_historia.twee` tiene título e ifid). Es la fuente de verdad |
| `Capitulo 3/deployment` | el capítulo 3 original, de referencia mientras se migra a `fuente/` por fases (T-005); se borra al terminar |
| `Capitulo N/build` | HTML publicado (las versiones anteriores están en el historial de git) |
| `shared/` | CSS y lógica comunes a los capítulos migrados |
| `bible/` | canon: personajes, lugares, estilo, fichas de pasaje |
| `prompts/` | un prompt por tarea de IA (A canon, B fichas, C redacción, D código, E cierre) |
| `tests/` | `dorado/` (pantallas aprobadas de cada capítulo) y `semillas/` (paseos de prueba) |
| `tools/` | build, lint, test de recorridos, portada del sitio, `prompt.py` (prompt listo para pegar), formato Harlowe; índice en `tools/README.md` |
| `docs/` | metodología, guía de trabajo con la IA, tests y despliegue |
| `Concept Art/` | bocetos de personajes; la web los usa como referencia para sus imágenes |
| `web/` | lo que necesita la web point & click además de los capítulos: escenas, sonido, biblia de arte e imágenes (ver `web/README.md`) |

Los capítulos 1 y 2 están migrados a `fuente/`. El capítulo 3 se está migrando a `Capitulo 3/fuente/` por fases (T-005, de T-122 a T-126): ya compila y se juega hasta la consulta; `Capitulo 3/deployment/` queda como referencia, y mientras exista el cap. 3 no se publica ni tiene test de recorridos (`docs/TESTS.md`).

## La web point & click

Además de Netlify, los capítulos se publican en <https://interactive-fiction.jorgelillo.workers.dev>, con imágenes clicables, sonido y logros. La web lee directamente `Capitulo N/fuente/` y `shared/` de `master`; lo suyo vive en `web/`. El flujo, en resumen: escribes en `fuente/` y mergeas a `master` → Jorge comprueba los capítulos (enlaces, variables, todos los caminos, y que cada página coincida con Harlowe) y te avisa si algo falla → los cambios de `web/` (imágenes, zonas clicables) te llegan como PR → Jorge despliega. Detalle de carpetas y pasos en `web/README.md`.

## Despliegue
Un único sitio de Netlify con una carpeta por capítulo (`/capitulo-1/`, `/capitulo-2/`...) y una portada con la lista. GitHub Actions lo compila y lo sube: vista previa automática en cada push a ramas `restructure/*`, producción solo a mano. Guía en `docs/DESPLIEGUE.md`.

## Documentación
`docs/ROLES.md` (roles de trabajo, abrir una sesión con "Rol: X. Tarea: Y") · `pendientes.md` (tareas entre roles) · `docs/FLUJO-DE-TRABAJO.md` (cómo se trabaja con la IA, tarea por tarea) · `docs/METODOLOGIA.md` · `docs/GUIA-IA.md` · `docs/TESTS.md` · `docs/DESPLIEGUE.md` · `AGENTS.md` (reglas para cualquier IA que toque el repo)
