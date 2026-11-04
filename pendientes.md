# Pendientes entre roles

Tareas que pasan de un rol a otro. Reglas en `docs/ROLES.md`. Las dudas de canon (P-xx) viven en `bible/pendientes.md`.

Estados: `abierta` · `en curso` · `bloqueada` · `hecha`. Quien detecta algo fuera de su rol **lo añade aquí**; cada rol solo cierra las suyas.

| id | rol responsable | tarea | bloquea a | estado |
|---|---|---|---|---|
| T-001 | diseno-narrativo | Revisar el canon: cerrar P-01…P-06 (`bible/pendientes.md`) y los hechos marcados `[PROPUESTO]`, empezando por lo que afecta al capítulo 3 | T-002 | hecha |
| T-002 | diseno-capitulos | Diseño del capítulo 3 (grafo y esqueletos de ficha) a partir del `.twee` real de la rama `integration`. Decidir también qué ocurre con cordura 0 (M-05) y si existen cafetería y biblioteca (HOS-06); canon nuevo de spoilers en `bible/` (SAM-10, M-06, M-07) | T-005 | abierta |
| T-003 | arquitectura | Plan de roles: fases 2-8 de `docs/PLAN-ROLES.md` | — | abierta |
| T-004 | arquitectura | Estado del cuchillo como enum en vez de booleanos sueltos (con el test de recorridos como red de seguridad) | — | abierta |
| T-005 | arquitectura | Migrar el capítulo 3 a `fuente/` siguiendo el diseño | — | bloqueada (T-002) |
| T-006 | implementacion | Erratas de P-06 en el cap. 1: `Capitulo 1/fuente/bano.twee` "le recorría la espalda" → "le recorra la espalda"; `Capitulo 1/fuente/cheshire.twee` "sobre si mísma" → "sobre sí misma". ("presigues" del cap. 2 ya está corregido.) Regrabar recorridos con `--actualizar` | — | hecha |
| T-009 | arquitectura | Revisión de texto: prueba de viabilidad de un diccionario español (`pyspellchecker` u otro) también en CI, regla de ortografía con `tools/diccionario-proyecto.txt`, y regla de tiempo verbal (P-03 cerrado: `bible/estilo.md` EST-01 — aviso de pretérito en la narración salvo en pasajes de documento/flashback, p. ej. `Página 1-3` del cap. 3) (en la sesión de la fase 7 no había acceso a PyPI) | — | abierta |
| T-010 | implementacion | P-03 / EST-01: pasar a presente la narración de los pasajes del cap. 2 en pasado (`Capitulo 2/fuente/planta1_hall.twee`: `Correr Planta 1`; `planta3.twee`: `Enfrentamiento Mujer`, `Enfrentamiento Cuchillo`, `Enfrentamiento Sin Cuchillo`, `Enfrentamiento Habitación`). Solo tiempo verbal; diálogo intacto; regrabar recorridos con `--actualizar`. Con aprobación del autor se pasaron a presente también los incisos del narrador (incluido `Enfrentamiento Pasillo`) y se corrigieron las erratas "algunas mechones" → "algunos mechones", "la hice entrar" → "la hace entrar", "Tenia" → "Tiene", "Tu… o-otra vez tu" → "Tú… o-otra vez tú" y la etiqueta "Correr hacía" → "Correr hacia" | — | hecha |
| T-011 | implementacion | P-03 / EST-01: pasar a presente la narración de los pasajes del cap. 3 en pasado: `Aseos - Cuchillo`, `Aseos - Herida`, `Aseos - Sin Cuchillo`, `Aseos - Sin Incidentes`, `Cheshire Escaleras`, `Susto Escaleras`, `Susto Escaleras Version 2`, `Puerta Principal`, `Sala de Consulta`, `Salir`, y unificar `Archivador` (mezcla). No tocar `Página 1-3` (documento). Hacerlo sobre `fuente/`, no sobre `src/` generado. El cap. 3 está en desarrollo y se rehará casi por completo: si se reescribe, esta tarea queda absorbida (EST-01 aplica igual) | — | bloqueada (T-005) |
| T-012 | implementacion | P-01 / SAM-08: en `Capitulo 1/fuente/inicio.twee`, pasaje `Escritorio`, cambiar "a través de la planta de sus pies" por una formulación con zapatillas (p. ej. "a través de la fina suela de sus zapatillas"). Una frase; regrabar recorridos con `--actualizar` | — | hecha |
| T-007 | autor | Borrar la rama remota `restructure/tweego` (el entorno de la IA no puede) | — | abierta |
| T-008 | diseno-capitulos | Completar `diseno/cap1/diseno.md` y `diseno/cap2/diseno.md` (generados desde el código: faltan objetivo, información que debe aparecer, decisiones y condiciones de las transiciones) | — | abierta |
