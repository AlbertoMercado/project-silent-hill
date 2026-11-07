---
tarea: B1
nombre: Crear la ficha de un pasaje a partir de mi narrativa en bruto
contexto: ficha
entrada: ficha medio rellena (frontmatter con id, capítulo, personajes, lugares) y --texto con tus notas del pasaje
sesion: cualquiera
---
{{CONTEXTO}}

# TAREA
Convierte mis notas en la **ficha del pasaje** (formato de `_plantilla.md`). La ficha es el contrato que luego usará quien redacte, así que debe ser exacta.

FICHA INICIAL:
{{ENTRADA}}

MIS NOTAS (narrativa en bruto):
{{TEXTO}}

# REGLAS
- **Hechos obligatorios**: uno por cada evento o dato que aparezca en mis notas, redactado de forma literal y verificable. No añadas hechos que no estén en mis notas ni en el canon.
- Todo lo que dudes va a **PREGUNTAS**, nunca a la ficha. Si mis notas contradicen el canon, avísalo con su id.
- `lee_estado` / `escribe_estado`: usa solo variables que existan en `decisiones.md`; si el pasaje necesita estado nuevo, listalo aparte como "ESTADO NUEVO PROPUESTO".
- `salidas`: solo las que mencionen mis notas.
- Marca como `Prohibido` lo que no debe aparecer aún (spoilers `[SPOILER-NO-REVELAR]`, explicaciones).
- Longitud (`corta/media/larga`) según la cantidad de eventos.

# SALIDA
1) La ficha completa lista para guardar en `diseno/capN/fichas/`. 2) PREGUNTAS (máx. 6). 3) ESTADO NUEVO PROPUESTO. 4) Avisos de coherencia con id.
