---
name: cierre-sesion
description: Cierre de una sesión de trabajo en Project Silent Hill. Revisa y pone al día la documentación que la sesión dejó desactualizada, guarda y documenta en tools/ los scripts útiles que se prepararon, actualiza pendientes.md con lo siguiente que toca (y su proceso), hace el commit local y deja la sesión lista para /clear. Úsala cuando el autor diga «cierre», «cerrar sesión», «terminamos» o escriba /cierre-sesion.
---

# Cierre de sesión

Objetivo: que la próxima sesión pueda empezar **sin la conversación de esta**. La conversación no es la memoria; los ficheros sí (`docs/ROLES.md`, regla común 6).

Antes de empezar, recuerda el rol de la sesión (primer mensaje `Rol: X. Tarea: Y`). Si no hubo rol, trata la sesión como `arquitectura` solo si el autor pidió trabajo de repo; si no, pregunta. Todo lo que se salga del rol **no se arregla**: se anota en `pendientes.md` (paso 3).

## 1. Revisión de la documentación

1. Mira qué ha cambiado en la sesión:
   ```bash
   git status --short
   git diff --stat <rama base>...HEAD   # y el diff sin commitear
   ```
2. Para cada fichero tocado, busca la documentación que lo describe y compruébala contra el código real (no contra tu memoria):
   - `tools/*` → `tools/README.md`, `docs/TESTS.md`, la lista «Antes de dar nada por terminado» de `AGENTS.md`, el docstring del script.
   - `shared/logic/codigo*.twee` → `docs/CODIGO-ENCADENADO.md`; `shared/logic/verdad.twee` → `docs/VERDAD.md`; `shared/juego/`, `shared/aviso/` → `docs/JUEGO.md`.
   - Carpetas o roles nuevos → `AGENTS.md` (Estructura), `docs/ROLES.md` (Mapa de carpetas) **y** `docs/roles.json` (son espejo: si cambia uno, cambia el otro).
   - Fichas y diseño → `diseno/capN/diseno.md`. Canon → `bible/` (solo rol `diseno-narrativo`).
   - Flujo → `docs/FLUJO-DE-TRABAJO.md`, `README.md`.
3. Corrige lo desactualizado **si está en las rutas de tu rol** (`python3 tools/comprobar_rol.py <rol> --contra <rama base>`). Si no, va a pendientes con el rol que lo hace.
4. No reescribas documentación que ya es correcta ni cambies hechos narrativos (regla 2 de narrativa).

## 2. Scripts útiles de la sesión

1. Busca scripts que se escribieron durante la sesión y no están en el repo: el directorio scratchpad, `/tmp`, comandos largos repetidos en la conversación.
2. Decide con el autor cuáles sirven para el futuro (una pregunta, con la lista). Lo que solo sirvió una vez se descarta.
3. Los que se quedan:
   - Van a `tools/` con nombre en `snake_case` español (`tools/<verbo>_<objeto>.py`), docstring en la cabecera con qué hace y **Uso:**, como el resto de `tools/`.
   - Se añade una línea en la tabla de `tools/README.md` (script · qué hace · cuándo usarlo).
   - Si es una comprobación que debe pasar siempre: se añade a `tools/comprobar_flujo.sh` y a la lista «Antes de dar nada por terminado» de `AGENTS.md`; si tiene prueba, `tools/test_<nombre>.py`.
   - Se ejecuta una vez para ver que funciona desde la raíz del repo.
4. `tools/` es de `arquitectura`. Con otro rol: propone el script al autor; si lo autoriza de forma explícita, añádelo; si no, crea un pendiente para `arquitectura` con el contenido o la ruta del script.

## 3. Actualizar `pendientes.md`

Si no existe, créalo con esta cabecera (es la que lee `tools/pendientes.py`):

```markdown
# Pendientes entre roles

Tareas que pasan de un rol a otro. Reglas en `docs/ROLES.md`. Las dudas de canon (P-xx) viven en `bible/pendientes.md`.

Estados: `abierta` · `en curso` · `bloqueada` · `hecha`. Quien detecta algo fuera de su rol **lo añade aquí**; cada rol solo cierra las suyas. Cada tarea en una o dos frases; el detalle, en el diseño, la ficha o `docs/informes/`. Las tareas hechas están en `pendientes-archivo.md` (`python3 tools/pendientes.py --archivar` al cerrar la sesión).

## Siguiente sesión

(lo rellena el cierre de sesión)

## Tareas

| id | rol responsable | tarea | bloquea a | estado |
|---|---|---|---|---|
```

Luego:

1. **Tareas de la sesión:** pon al día el estado de las que se tocaron (`hecha` con **Hecho (AAAA-MM-DD):** y un resumen de lo decidido; `en curso` con lo que falta). Cada rol solo cierra las suyas.
2. **Lo detectado fuera del rol:** una fila nueva por cada cosa, con el siguiente id libre `T-xxx` (lo dice `python3 tools/pendientes.py --comprobar`; cuenta también el archivo), el rol que la hace, qué hay que hacer (con rutas y referencias concretas: D-xx, P-xx, fichero y pasaje), a quién bloquea y estado.
3. **Decisiones del autor** dichas en la conversación y no escritas aún: al fichero que corresponda (dentro del rol) o a la tarea como texto.
4. Archiva las tareas hechas, valida el formato y saca la recomendación:
   ```bash
   python3 tools/pendientes.py --archivar   # las `hecha` pasan a pendientes-archivo.md
   python3 tools/pendientes.py
   ```
   Si avisa de una descripción larga, déjala en una o dos frases y lleva el detalle al diseño, la ficha o un informe.
5. **Sección `## Siguiente sesión`** (encima de la tabla; sustituye la anterior, no se acumula). Debe poder leerse sola:
   ```markdown
   ## Siguiente sesión

   _Actualizado: AAAA-MM-DD, al cerrar la sesión de <rol> sobre <T-xxx>._

   **Abre con:** `Rol: <rol>. Tarea: <T-xxx>` (recomendación de `tools/pendientes.py`; si el autor eligió otra, esa y por qué)

   **Qué es:** una o dos frases.

   **Proceso:**
   1. Leer `docs/ROLES.md`, `prompts/roles/<rol>.md` y … (fichas, diseño, canon que hagan falta).
   2. Pasos concretos, con el prompt de `prompts/` que toque (`python3 tools/prompt.py …`) y las puertas del autor.
   3. Comprobaciones al terminar (las de `AGENTS.md` que apliquen).

   **Dónde se quedó:** lo hecho a medias, ramas, ficheros sin terminar, dudas abiertas al autor.
   ```

## 4. Comprobaciones y commit

1. Pasa las comprobaciones de «Antes de dar nada por terminado» de `AGENTS.md` que afecten a lo tocado; como mínimo:
   ```bash
   tools/comprobar_flujo.sh
   python3 tools/comprobar_rol.py <rol> --contra <rama base>
   ```
   Si algo falla y no se puede arreglar dentro del rol: pendiente con «TEST ROTO» o «BUILD ROTO» en la descripción.
2. Commit con lo de la sesión (`T-xxx: …` o `cierre: …`) y **push a la rama de trabajo** si las comprobaciones pasan (T-132). Si la sesión trabajó directamente en `integration` o `master`, no subas: pregunta al final.

## 5. Limpiar la sesión (`/clear`)

La IA no puede ejecutar `/clear` (es un comando del propio Claude Code, no una herramienta). Termina con un resumen breve para el autor:

- qué documentación se actualizó, qué scripts se añadieron, qué pendientes se crearon o cerraron;
- el resultado de las comprobaciones;
- la línea de la siguiente sesión (`Rol: X. Tarea: Y`);
- si la rama de trabajo se subió, y si quiere mergearla en `integration` (pregunta aparte: eso necesita su aprobación);
- y la indicación final: **escribe `/clear` para limpiar el contexto** (o abre una sesión nueva) y empieza con la línea de arriba.
