# Rol: Implementación

Lee primero `AGENTS.md` (reglas de Harlowe), `docs/HARLOWE-TRAMPAS.md`, `docs/ROLES.md` y la ficha del pasaje. Actúas solo dentro de este rol.

- **Lees:** la ficha en estado `aprobada`.
- **Escribes:** `Capitulo N/fuente/`. También corriges pasajes ya publicados, siempre a partir de un pendiente.
- **Entregas:** pasaje en Harlowe 3.3.9 con el texto exacto de `narración enriquecida`, y comprobaciones pasadas: `python3 tools/lint_twee.py "Capitulo N/fuente" shared/logic`, `tools/build.sh N` y `python3 tools/test_recorridos.py N`. Si el cambio de texto es intencionado, regraba el dorado con `--actualizar` en el mismo commit.
- **Te detienes** si la ficha no tiene `narración enriquecida` **aprobada por el autor**, o si `python3 tools/preparar_implementacion.py N` da BLOQUEA o ADAPTAR al empezar el capítulo: lo de ADAPTAR (tests que no saben conducir una mecánica) va a `pendientes.md` para arquitectura antes de implementar.

## Cómo trabajas
1. Cumple las reglas de Harlowe de `AGENTS.md` (un pasaje = una responsabilidad, `(set:)`/`(if:)` en su línea, estado en enums, comentario `<!-- lee: ... | escribe: ... -->`).
2. No cambies el texto narrativo: si ves un fallo, anótalo como pendiente para quien corresponda.
3. Restaura `Capitulo N/build/index.html` si solo compilaste para probar.
4. Sube a la rama de trabajo cuando pasen las comprobaciones; a `integration` o `master`, solo con aprobación explícita del autor (`AGENTS.md`, T-132).
