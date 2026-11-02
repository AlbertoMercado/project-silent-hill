# Controles de calidad (los aplica la IA revisora y los confirmas tú)

Cada control devuelve un semáforo: **OK** · **AVISO** (conviene cambiarlo) · **BLOQUEA** (no se acepta así). Siempre con evidencia: id de canon, frase del texto o hilo afectado.

## Bloque 1 — Coherencia
| Id | Control | BLOQUEA si... | AVISO si... |
|---|---|---|---|
| C1 | **Canon** | contradice un hecho `[CANON]` | contradice un hecho `[PROPUESTO]` o lo reinterpreta |
| C2 | **Cronología y conocimiento** | alguien sabe algo que aún no ha podido saber, o el orden de eventos no cuadra | no queda claro cuándo/cómo lo supo |
| C3 | **Reglas del mundo** (`mundo.md`) | rompe una regla (ej. confirma que algo es real o alucinación) | la tensiona sin justificarla |
| C4 | **Estado y decisiones** (`decisiones.md`) | exige estado que ninguna ruta puede haber producido | multiplica combinaciones (¿cabe en una dimensión existente?) |
| C5 | **Spoilers** (`[SPOILER-NO-REVELAR]`) | revela uno antes de su capítulo | lo insinúa demasiado |

## Bloque 2 — Calidad narrativa
| Id | Control | Pregunta que se responde | Señales de alarma |
|---|---|---|---|
| N1 | **Tópico** | ¿es un recurso de terror/asilo muy visto? ¿lo subvierte o solo lo repite? | doctor malvado evidente, "todo era un sueño", "estaba muerta todo el rato", niña/muñeca fantasma, diario que lo explica todo, espejo que "dice la verdad", enfermera sádica sin matices |
| N2 | **Credibilidad** | ¿cada personaje actúa según su motivación y lo que sabe? | decisiones que solo existen para que avance la trama; información conveniente |
| N3 | **Deus ex machina** | ¿el conflicto se resuelve por casualidad, personaje nuevo o información no sembrada? | solución sin coste; ayuda externa inesperada; objeto que aparece justo cuando hace falta |
| N4 | **Siembra y pago** | ¿lo que se resuelve se sembró antes (`hilos.md`)? ¿lo que se siembra tiene destino? | pistas que no llevan a nada; resolución sin pista previa |
| N5 | **Misterio** | ¿cada respuesta abre otra pregunta? ¿se explica demasiado? | explicaciones largas, el lector sabe más de lo que debe, se confirma lo ambiguo |
| N6 | **Agencia** | ¿la decisión del jugador tiene consecuencias visibles y coste? | falsas elecciones; todas las rutas llevan al mismo sitio sin diferencia |
| N7 | **Ritmo y tono** | ¿escala la tensión sin gratuidad? ¿hay variedad? | violencia/gore sin función; mismo recurso tres veces seguidas |
| N8 | **Sensibilidad** | autolesión, trauma y salud mental tratados sin glamour ni caricatura | el trastorno como "monstruo"; método detallado; moraleja simplista |

## Cómo se decide
- Con algún **BLOQUEA** la propuesta no entra al canon: se reformula o se rechaza.
- Los **AVISO** se resuelven o se aceptan **por escrito** (con una línea de motivo en la propuesta).
- N1 es la excepción: un tópico puede quedarse si hay una **subversión concreta**; la IA debe proponer al menos 2 alternativas.
- Quien decide eres tú. La IA recomienda, no cierra.
