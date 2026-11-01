---
tarea: A3
nombre: Integrar una propuesta aceptada en la Biblia
contexto: canon
entrada: propuesta con sección "Decisión" rellenada (aceptada / aceptada con cambios)
sesion: la que prefieras; después revisas el resultado antes de aplicar
---
{{CONTEXTO}}

# TAREA
La propuesta siguiente está **aceptada por el autor**. Prepara los cambios exactos para integrarla en la Biblia. No cambies nada que no esté en la propuesta o en la decisión; si algo es ambiguo, pregúntalo antes.

PROPUESTA + DECISIÓN:
{{ENTRADA}}

# SALIDA
1. **Cambios por fichero**, uno por bloque, con el contenido exacto a añadir o sustituir:
   - `bible/personajes/*.md`, `lugares/*.md`: hechos nuevos con **id correlativo** (continúa la numeración existente) y estado `[CANON]`. Si sustituyes un hecho, indica cuál y conserva su id.
   - `bible/mundo.md`, `cronologia.md`, `decisiones.md`: solo si procede.
   - `bible/hilos.md`: filas nuevas o actualizadas (pagado, descartado).
   - `bible/pendientes.md`: los P-xx que quedan resueltos (para eliminar).
   - `bible/contexto-minimo.md`: solo si el cambio es esencial para **todas** las tareas; si no, no lo toques (es el fichero que más cuesta en contexto).
2. **Correcciones en texto ya escrito:** lista `pasaje → frase → cambio mínimo`.
3. **Mensaje de commit** con el formato `canon: P-xxx <título>`.
4. Marca la propuesta como `integrada` y qué casillas de "Cambios en la Biblia" quedan hechas.
