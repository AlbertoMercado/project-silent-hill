# La Biblia — documento único de verdad

Todo lo que es canon vive aquí, en Markdown, versionado con git. Se edita con **Obsidian** (abre la carpeta `bible/` como "vault") o con VS Code.

## Cómo está organizada (pensada para que una IA la lea sin desgaste)

| Fichero | Para qué | Tamaño objetivo |
|---|---|---|
| `contexto-minimo.md` | Lo esencial de la obra. Va **siempre** en el contexto de la IA | < 600 palabras |
| `estilo.md` | Voz, reglas de redacción, qué evitar | < 500 palabras |
| `mundo.md` | Reglas del hospital, qué es real y qué no, qué sabe el lector y cuándo | corto |
| `cronologia.md` | Eventos en orden | corto |
| `personajes/*.md`, `lugares/*.md` | Una ficha por entidad, con **canon verificable numerado** | 150-300 palabras cada una |
| `decisiones.md` | Variables de estado y su significado (espejo de `shared/logic`) | tabla |
| `capitulos/capN-resumen.md` | Resumen de cada capítulo (la IA lee esto, no el capítulo entero) | < 300 palabras |

## Reglas
1. **Cada hecho con id** (`SAM-03`, `CHE-02`...): así la IA puede citarlo y tú revisar contra él.
2. Estados de un hecho: `[CANON]` confirmado · `[PROPUESTO]` extraído del texto, pendiente de tu confirmación · `[DUDA]` contradicción detectada.
3. Si el texto publicado y la Biblia chocan, no se decide en silencio: se anota en `pendientes.md`.
4. Un cambio de canon se hace en un commit propio con mensaje `canon: ...`.
5. La IA **nunca** edita la Biblia directamente: propone cambios y tú los aceptas.

## Primera pasada
Los ficheros se extrajeron de los capítulos 1 y 2 (y del 3 solo en lo imprescindible) y se revisaron con el autor en T-001 (2026-11-03): cada hecho lleva su estado. Lo que sigue en `[PROPUESTO]` lleva escrito el motivo. Los hechos `[SPOILER HASTA EL FRAGMENTO 1]` se revelan al lector solo dentro del fragmento 1 de la Verdad (M-11). Los hechos `[SPOILER-NO-REVELAR]` son canon para quien escribe, nunca texto para el lector, y no se copian a `contexto-minimo.md`.
