---
tarea: C3
nombre: Variantes de un pasaje según el estado del jugador
contexto: harlowe
entrada: ficha del pasaje base y --texto con el texto base
sesion: la que prefieras
---
{{CONTEXTO}}

# FICHA DEL PASAJE (contrato: no se puede cambiar ni ampliar)
{{ENTRADA}}

# TAREA
Escribe las variantes del pasaje para los estados que indico en la ficha. Solo cambia lo que el estado justifica (ej. cuchillo = usado → sangre seca en la hoja).

TEXTO BASE:
{{TEXTO}}

# REGLAS
- Cada variante es un fragmento `_frag/...`; un único pasaje las incluye con `(if:)`/`(else-if:)`. Nunca copies el pasaje entero.
- Usa solo variables del contrato de estado; si necesitas una nueva, propónla aparte.
- Las variantes comparten voz, tiempo verbal y hechos del texto base.
# SALIDA
1) Pasaje + fragmentos en bloque Twee. 2) Tabla `Estado | Fragmento | Qué cambia`. 3) Combinaciones de estado que NO están cubiertas.
