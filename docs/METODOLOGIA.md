# Metodología

## Tres capas
1. **Canon** (`bible/`): qué existe y qué ocurre. Markdown versionado, editable con Obsidian.
2. **Contrato de estado** (`bible/decisiones.md`, luego `shared/logic`): qué recuerda el juego y cómo viaja entre capítulos. Enums y datamaps, no booleanos sueltos.
3. **Presentación** (`Capitulo N/fuente`, `shared/`): texto y código Harlowe.

## Flujo por pasaje
ficha (`diseno/capN/fichas`) → paquete de contexto (`tools/contexto.py`) → IA (T1) → revisión (checklist) → `Capitulo N/fuente` → lint + build + test de recorridos → commit.

## Estado de la migración
| Fase | Estado |
|---|---|
| 0 Estructura Tweego, CSS común, caps 1 y 2 partidos por escena | ✅ hecho y verificado: compilar con Harlowe 3.3.9 reproduce los pasajes publicados (cap 1: 13, cap 2: 63) y el test de recorridos da el mismo juego salvo dos correcciones de texto intencionadas |
| 0b Lector `web/` sobre `fuente/` | ✅ la web lee `fuente/` y `shared/` directamente, sin copias intermedias. El cap. 3 se está migrando a `Capitulo 3/fuente/` por fases (T-005, de T-122 a T-126): ya compila y se juega hasta la consulta; `Capitulo 3/deployment/` queda como referencia, y mientras exista el cap. 3 no se publica ni tiene test de recorridos (`docs/TESTS.md`) |
| 0c Tests de recorridos (navegador, dorado y semillas) en la CI | ✅ ver `docs/TESTS.md`; solo se prueban los capítulos modificados |
| 0d Despliegue a Netlify (sitio único, vista previa automática, producción manual) | ✅ ver `docs/DESPLIEGUE.md` |
| 1 Estado agrupado (enums/datamap) en caps 1-2 | en curso: renombrado `rutas_diponiles_*` → `rutas_disponibles_*`; cuchillo del cap. 2 como enum en `$estado's cuchillo` (T-004; dorado regrabado y migración quitada en T-013); pendientes los menús con arrays de enlaces |
| 2 Códigos entre capítulos por serialización del estado | pendiente |
| 3 Biblia completa (primera pasada hecha, sin confirmar) | en curso |
| 4 CI en GitHub | ✅ ejecutada (build, lint, recorridos) |
| 5 Retomar cap3 sobre la nueva base | pendiente (el cap 3 real no está en el repo) |

Los cambios de la fase 1 se hacen con el test de recorridos como red: si el juego debe quedar igual, el test debe pasar sin tocar el dorado.

## Convenciones de nombres (a aplicar en la fase 1, sin renombrar antes)
Pasajes `capN/lugar/evento` · fragmentos con prefijo `_frag/` · variables `snake_case` en español.
