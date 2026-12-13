# Flujo de trabajo con la IA

> **Roles.** Las sesiones se organizan ahora por roles (`docs/ROLES.md`, `prompts/roles/`): cada sesión abre con "Rol: X. Tarea: Y" y las tareas entre roles se registran en `pendientes.md`. Las fases A–E de abajo y sus prompts siguen siendo las **herramientas** de cada rol (A y E → diseño narrativo, B → preparación, C → generación, D → implementación).

Reglas del juego: **la IA propone y revisa; tú decides.** Cada fase termina en una *puerta* donde pasas tú. Nada llega al canon, a un pasaje o al juego sin pasar por su puerta.

```
 A. CANON            B. FICHA             C. REDACCIÓN          D. CÓDIGO            E. CIERRE
 idea ─A1→ propuesta  notas ─B1→ ficha     ficha+notas ─C1→      texto ─D1→ pasaje    pasaje escrito
        ─A2→ revisión        ─B2→ validar  texto ─C2→ revisión          ─lint/build    ─E1→ canon nuevo
 [PUERTA 1: tú]        [PUERTA 2: tú]      [PUERTA 3: tú]        [PUERTA 4: tú]            │
        ─A3→ cambios en bible                                                              ▼
 pendientes ─A4→ opciones                                                          vuelve a la fase A
```

## Cómo se lanza cualquier tarea
```
python3 tools/prompt.py <TAREA> [fichero_principal] [--texto fichero_o_texto]
```
Imprime el prompt completo (contexto de la Biblia + instrucciones + tus entradas). Lo pegas en la IA. `python3 tools/prompt.py --lista` muestra todas las tareas, su entrada y qué sesión conviene.

Regla de sesiones: **quien crea no revisa.** Las tareas marcadas "DISTINTA" (A2, B2, C2, E1) se lanzan en otra conversación, o con otra IA, para que no se dé la razón a sí misma.

## A. Canon
Para ideas nuevas, resolver pendientes o integrar información.

| Paso | Qué haces | Tarea |
|---|---|---|
| 1 | Copia `bible/propuestas/_plantilla.md` a `P-00N-titulo.md` y escribe la idea (aunque sea una línea) | — |
| 2 | La IA te pregunta, completa los huecos que tú respondes y rellena la plantilla | **A1** |
| 3 | Revisión adversaria con los controles de `bible/control-calidad.md` (coherencia, tópico, creíble, *deus ex machina*, siembra, misterio, agencia, ritmo, sensibilidad) | **A2**, otra sesión |
| **Puerta 1** | Lees el informe y decides en la sección *Decisión*: aceptada · aceptada con cambios · rechazada. **Con un BLOQUEA no se acepta; los AVISO se aceptan por escrito.** | tú |
| 4 | La IA prepara los cambios exactos en la Biblia (ids nuevos, hilos, correcciones al texto publicado, mensaje de commit) | **A3** |
| 5 | Revisas el diff, lo aplicas y haces el commit `canon: P-00N ...` | tú |

Para los pendientes de `bible/pendientes.md`: **A4** te da 2-3 resoluciones por cada uno, con consecuencias y qué pasajes habría que corregir. Contestas "P-01: opción 2", y si es una decisión creativa grande se abre como propuesta (A1).

## B. Fichas
La ficha es el contrato que impide que la IA invente.

| Paso | Qué haces | Tarea |
|---|---|---|
| 1 | Copia `diseno/_plantilla.md`, rellena id, capítulo, personajes, lugares. Escribe tus notas del pasaje en un `.txt` | — |
| 2 | La IA genera la ficha completa y te lista sus **preguntas** (nunca rellena un hueco inventando) | **B1** |
| 3 | Validación: "¿podría redactar sin preguntar y sin inventar?" | **B2**, otra sesión |
| **Puerta 2** | Contestas las preguntas y apruebas la ficha. Sin "LISTA PARA REDACTAR: SÍ" no se pasa a C. | tú |

## C. Redacción
| Paso | Qué haces | Tarea |
|---|---|---|
| 1 | Redactar o enriquecer: salida en tres partes `TEXTO / AÑADIDOS / DUDAS` | **C1** |
| 2 | Revisión: fidelidad a la ficha, invenciones, continuidad, tópicos, erratas | **C2**, otra sesión |
| **Puerta 3** | Lees AÑADIDOS y el informe; quitas lo que no quieras. Pasa solo con veredicto APTO. | tú |
| (opc.) | Variantes según el estado del jugador | **C3** |

## D. Código
| Paso | Qué haces | Tarea |
|---|---|---|
| 0 | Antes de empezar un capítulo: `python3 tools/preparar_implementacion.py N`. BLOQUEA = fichas sin aprobar; ADAPTAR = mecánicas que los tests no saben conducir (campos de texto, macros de tiempo o de ratón), que arquitectura adapta antes (T-131) | — |
| 1 | Implementar en Harlowe 3.3.9 con las reglas del proyecto; la IA ejecuta lint y build | **D1** (Claude Code) |
| **Puerta 4** | Compilas, pasa `tools/test_recorridos.py` (si el cambio es intencionado, regrabas el dorado), **juegas el pasaje con los estados que la IA te indica** y apruebas | tú |
| Si falla | Depurar con el pasaje entero, el error exacto y el estado previo | **D2** |

## E. Cierre
Tras cada pasaje (o cada pocos), **E1** extrae hechos nuevos y contradicciones. No van directos al canon: entran como propuesta de tipo `extraccion` y pasan por A2 y la Puerta 1.

## F. Ramas, Jorge y publicación (T-133)
El lector web de Jorge (`web/README.md`) publica `master`. Para que prepare escenas e imágenes **mientras** se escribe el capítulo, y no después, se le avisa en tres momentos:

| Momento | Qué se le pasa | Quién |
|---|---|---|
| El autor aprueba el grafo del capítulo (diseno-capitulos) | La tabla «Pasajes» de `diseno/capN/diseno.md`: los pasajes navegables con su lugar. Los nombres ya no cambian salvo aviso | el autor, con un mensaje que prepara la sesión |
| El capítulo está entero en `integration` | Lo que cambia para el lector: `web/series.json` (carpetas de `source` y `draft`), mecánicas nuevas, nombres de pasaje que cambiaron y la URL de la vista previa de Netlify | ídem |
| Fecha del merge a `master` | El día previsto, con margen para que diga si necesita tiempo | ídem |

Ramas:
1. Un capítulo (o una mejora grande) se trabaja en su rama, creada desde `integration`: `capitulo-N`, `retrospectiva`…
2. Al terminar, se mergea en `integration` y se publica la vista previa desde ahí (`docs/DESPLIEGUE.md`). La rama se puede borrar cuando `integration` la contiene entera: `git rev-list --count origin/integration..origin/<rama>` da 0.
3. **`master` se mergea en `integration`** al abrir la rama de un capítulo y antes de cada merge a `master`. Así lo que Jorge sube a `web/` no se acumula (en el cap. 3 llegaron a ser 10 commits). En un conflicto dentro de `web/`, se queda la versión de Jorge.
4. A la rama de trabajo se sube sin preguntar si pasan las comprobaciones; cada merge o subida a `integration` o `master` lo aprueba el autor (`AGENTS.md`, T-132).

## Qué mira cada control
`bible/control-calidad.md` es la lista única, usada por A2 (propuestas), B2 (pasajes) y C2 (texto). Se mejora con el uso: cuando un fallo se te escape, se añade un control.

## Hilos
`bible/hilos.md` registra qué se ha sembrado y qué falta por pagar. Lo consultan A2 y B2 para detectar resoluciones sin siembra (*deus ex machina*) y pistas huérfanas. A3 lo actualiza.

## Registro de cambios
Todo cambio de canon es un commit propio (`canon: P-00N ...`) y la propuesta queda en `bible/propuestas/` con su informe y tu decisión: ahí queda el porqué de cada decisión.

## Reglas que no se saltan
1. Nada entra al canon sin Puerta 1.
2. La IA nunca edita `bible/` directamente: propone cambios y tú los aplicas.
3. La IA que revisa no es la que creó.
4. Todo hallazgo lleva evidencia (id de canon, hilo o frase).
5. Lo que la IA no sabe va a PREGUNTAS o DUDAS, no al texto.
