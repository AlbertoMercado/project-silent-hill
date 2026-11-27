---
id: capN/lugar/evento          # mismo nombre que el pasaje en Twee
capitulo: N                    # o «verdad» (fragmento de la Verdad, diseno/verdad/) o «comun» (texto común, diseno/comun/) o «aviso» (aviso de contenido)
estado: esqueleto              # esqueleto | preparada | enriquecida | aprobada | implementada | verificada
pasaje:                        # nombre exacto del pasaje en Capitulo N/fuente/, shared/verdad/, shared/comun/ o shared/aviso/ (obligatorio desde «implementada»)
aprobacion:                    # fecha AAAA-MM-DD en que el AUTOR aprobó la narración enriquecida (lo rellena el autor)
tipo: escena | fragmento | hub | datos
personajes: [samantha, cheshire]   # ids de bible/personajes/*.md
lugares: [hab207]                  # ids de bible/lugares/*.md
lee_estado: []                     # variables que lee, ej. [estado.cuchillo]
escribe_estado: []                 # variables que cambia
salidas: []                        # a qué pasajes lleva
longitud: media                    # corta (<150 palabras) | media (150-350) | larga
---
<!--
Estados (ver docs/ROLES.md). Cada rol mueve la ficha UN paso y solo toca su campo:
  esqueleto     diseno-capitulos      objetivo y hechos obligatorios
  preparada     preparacion-pasaje    + "Narración" (texto del autor)
  enriquecida   generacion-pasaje     + "Narración enriquecida", "AÑADIDOS" y "DUDAS"
  aprobada      el AUTOR              + campo "aprobacion" (fecha)
  implementada  implementacion        + campo "pasaje"; el texto del pasaje coincide con "Narración enriquecida" (tools/comprobar_pasaje.py)
  verificada    implementacion        test de recorridos pasado y pasaje jugado por el autor
Comprobar: python3 tools/comprobar_ficha.py <ficha.md>
-->
## Objetivo narrativo (una frase)

## Hechos obligatorios (lista; la IA no puede quitar ni cambiar ninguno)
-

## Detalles permitidos (opcional: si no se listan, solo detalles neutros)
-

## Prohibido
-

## Tono

## Variantes (opcional: texto que cambia según el estado; qué variable y qué cambia)

## Narración
<!-- Texto del autor. La IA no lo inventa. Lo rellena preparacion-pasaje. -->

## Narración enriquecida
<!-- Lo rellena generacion-pasaje a partir de "Narración". Lo aprueba el autor. -->

## AÑADIDOS
<!-- Cada detalle sensorial nuevo de la narración enriquecida, uno por línea. "Ninguno" si no hay. -->

## DUDAS
<!-- Lo que hubo que suponer, con 2-3 opciones. "Ninguna" si no hay. -->
