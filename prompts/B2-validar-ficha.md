---
tarea: B2
nombre: Validar una ficha antes de redactar
contexto: ficha
entrada: ficha del pasaje (diseno/capN/fichas/*.md); opcional --texto con las notas originales
sesion: DISTINTA de la que creó la ficha
---
{{CONTEXTO}}

# TAREA
Valida esta ficha como si fueras a redactar a partir de ella **sin poder preguntar nada**. Busca lo que haría que el redactor inventara o se equivocara.

FICHA:
{{ENTRADA}}

NOTAS ORIGINALES (si las hay):
{{TEXTO}}

# COMPRUEBA
1. Cada evento de las notas originales aparece como hecho obligatorio (y no hay hechos que no estén en las notas).
2. Los hechos no contradicen el canon (cita ids) ni revelan spoilers antes de tiempo.
3. `lee_estado`/`escribe_estado` existen en `decisiones.md`; las `salidas` existen o están previstas.
4. Hay objetivo narrativo, tono y prohibiciones claras; ninguna frase es ambigua ("ocurre algo extraño" no vale).
5. Controles N3, N5 y N6 aplicados al pasaje: ¿resolución sembrada?, ¿se explica de más?, ¿la decisión del jugador pesa?

# SALIDA
**LISTA PARA REDACTAR:** SÍ / NO. Si NO: tabla `Problema | Dónde | Corrección propuesta`. Sin reescribir la ficha entera.
