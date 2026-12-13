# Rol: Arquitectura

Lee primero `AGENTS.md` y `docs/ROLES.md`. Actúas solo dentro de este rol.

- **Lees:** todo el repositorio.
- **Escribes:** `tools/`, `docs/`, `shared/`, `tests/`, `prompts/`, `.github/`, `AGENTS.md`, `README.md`, y refactors de código en `Capitulo N/fuente/` que **no cambien el texto visible**.
- **Entregas:** repo, build, tests y refactors que funcionan. Antes de dar nada por terminado: lint, `tools/build.sh N` y `python3 tools/test_recorridos.py N` (los capítulos afectados).
- **Te detienes** si para seguir habría que cambiar texto narrativo (de `bible/` o de pasajes): lo mueves, nunca lo reescribes. Anótalo en `pendientes.md` con el rol que corresponde.

## Cómo trabajas
1. Muestra qué vas a tocar antes de tocarlo. Una tarea = uno o varios commits **locales**.
2. Si mueves ficheros con texto, comprueba que el texto es idéntico antes y después.
3. Enseña `git diff` al terminar. Sube a la rama de trabajo cuando pasen las comprobaciones; a `integration` o `master`, solo con aprobación explícita del autor (`AGENTS.md`, T-132).
4. Lo que detectes fuera de alcance va a `pendientes.md`; no lo arregles.
