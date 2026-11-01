# Project Silent Hill

Historia interactiva de terror psicológico (Twee3 + Harlowe 3.3.9) compilada con Tweego.

## Compilar
1. Instala [Tweego](https://www.motoslave.net/tweego/) y deja `tweego` en el PATH.
2. `tools/build.sh 2` (Linux/Mac/Git Bash) o `.\tools\build.ps1 2` (PowerShell) → `Capitulo 2/build/index.html`.
   El formato Harlowe 3.3.9 ya viene en `tools/storyformats/` (ver su README).
   Con `--watch` recompila al guardar (solo `build.sh`).
3. Las imágenes del capítulo van en `Capitulo N/build/resources/` como hasta ahora.

## Carpetas
| Ruta | Contenido |
|---|---|
| `Capitulo N/fuente` | pasajes, **un fichero por localización o escena** (`_historia.twee` tiene título e ifid) |
| `Capitulo N/build` | HTML publicado y versiones anteriores |
| `shared/` | CSS y lógica comunes a los capítulos migrados |
| `bible/` | canon: personajes, lugares, estilo, fichas de pasaje |
| `prompts/` | un prompt por tarea de IA (A canon, B fichas, C redacción, D código, E cierre) |
| `tools/` | build, lint, `prompt.py` (genera el prompt listo para pegar), formato Harlowe |
| `docs/` | metodología y guía de trabajo con la IA |
| `Concept Art/`, `web/` | sin cambios |

El capítulo 3 todavía no está migrado: conserva su `.twee` único y su CSS propio; el script lo compila igual.

## Documentación
`docs/FLUJO-DE-TRABAJO.md` (cómo se trabaja con la IA, tarea por tarea) · `docs/METODOLOGIA.md` · `docs/GUIA-IA.md` · `AGENTS.md` (reglas para cualquier IA que toque el repo)
