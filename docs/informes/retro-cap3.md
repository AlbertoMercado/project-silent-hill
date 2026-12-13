# Retrospectiva del capítulo 3 (2026-12-13)

Qué funcionó y qué cambiar para que los próximos capítulos vayan más rápido. Las mejoras son tareas en `pendientes.md` (T-128 a T-133).

## Los números

- 322 commits; 283 en noviembre y diciembre de 2026, con el sistema actual (fichas, roles y tests).
- 125 tareas en `pendientes.md`. Por rol: arquitectura 33, diseno-capitulos 31, autor 17, implementacion 17, diseno-narrativo 13, preparacion-pasaje 11, generacion-pasaje 3.
- Cap. 3 por etapas:

| Etapa | Fechas | Peso |
|---|---|---|
| Diseño (T-002) | 3 nov → 27 nov | unos 24 días |
| Texto del autor en las fichas (T-060) | 27 nov → 9 dic | 52 commits |
| Narración enriquecida (T-095) | ~10 dic → 12 dic | 12 commits |
| Implementación de los 51 pasajes (T-121 a T-126) | 13 dic | un día |

**Conclusión:** programar ya no es el cuello de botella. Con fichas aprobadas, implementar es casi mecánico. El tiempo está en el diseño y en el texto.

## Qué funcionó

1. **Ficha aprobada antes que código.** El texto llega cerrado y el diseño trae la tabla de transiciones. `comprobar_pasaje.py` compara cada pasaje con su ficha, así que lo aprobado y lo publicado no se separan.
2. **Los tests como red.** Con el dorado de recorridos, `comprobar_grafo.py` y los tests de `shared/` (código, juego, Verdad, aviso) se pudo trabajar por fases y confirmar al final las 14 combinaciones del código jugando de verdad.
3. **Lo común en `shared/`.** HUD, cordura, Game Over, código encadenado, lector de la Verdad y aviso de contenido ya están hechos y probados. El cap. 4 los hereda.
4. **Continuidad entre sesiones.** «Siguiente sesión», `pendientes.py` y `/cierre-sesion` permiten retomar sin la conversación anterior.
5. **Migración por fases (T-121 a T-126).** Cada fase cerraba con comprobaciones y un commit, y lo aprendido pasaba a la siguiente.

## Qué mejorar

| # | Problema | Qué se hace | Tarea |
|---|---|---|---|
| 1 | Las herramientas se adaptaron a mitad de la implementación: `comprobar_pasaje.py`, dos veces, por formatos de ficha nuevos; los tests no escribían en campos de texto, y eso bloqueó el dorado al final | Antes de implementar un capítulo, pasar las herramientas en vacío sobre sus fichas y su diseño, y avisar de las mecánicas que los tests no soportan | T-131 |
| 2 | El formato de la «Narración enriquecida» varía de ficha a ficha (notas entre paréntesis, condiciones en línea, listas numeradas, citas sangradas) | Cerrar el formato en `diseno/_plantilla.md` y que `comprobar_ficha.py` lo exija al preparar la ficha | T-130 |
| 3 | Lo aprendido de Harlowe 3.3.9 vive en las filas de `pendientes.md` | `docs/HARLOWE-TRAMPAS.md`, enlazado desde `AGENTS.md` | T-128 |
| 4 | `pendientes.md` pesa 141 KB, con filas de hasta 6.700 caracteres, y todo eso se lee en cada sesión | Archivar las tareas hechas y acortar las filas | T-129 |
| 5 | Cada subida pide una aprobación aparte, y el hook del entorno insiste en lo contrario en cada turno: cinco rondas en la última sesión | Regla de subida por rama en `AGENTS.md`, decidida por el autor | T-132 |
| 6 | Jorge recibe los nombres de pasaje y `series.json` con el capítulo ya terminado, y `master` se separa de `integration` (10 commits de `web/`) | Avisarle cuando se apruebe el grafo; mergear `master` en `integration` con regularidad | T-133 |
| 7 | Mientras existió `Capitulo 3/deployment/` hicieron falta `--parcial`, excepciones en la CI y en el despliegue, y avisar a Jorge | Lección: si un capítulo tiene un `.twee` previo, se guarda como referencia en `diseno/` y nunca se compila | — |
| 8 | El texto es la etapa más lenta | Es el tiempo del autor para escribir la idea y dar las referencias de cada pasaje, primero para la narración y luego para la enriquecida. No es un problema del proceso. Lo que sí ayuda: que todo lo demás (herramientas, plantilla, avisos) esté listo antes, para no sumar esperas al texto | — |

## Para el cap. 4, en orden

1. T-078: el esquema del autor.
2. T-128 a T-132, mientras el autor escribe.
3. T-133: aviso a Jorge al aprobar el grafo.
4. T-131 sobre el diseño del cap. 4, antes de implementar.
