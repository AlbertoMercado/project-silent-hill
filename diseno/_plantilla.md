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
<!-- Lo rellena generacion-pasaje a partir de "Narración". Lo aprueba el autor.
Formas admitidas (T-130). tools/comprobar_pasaje.py compara el pasaje con esto. Si la ficha no usa ninguna forma de
bloque, se compara LITERAL: texto, markup y saltos de párrafo, en el mismo orden. Si usa alguna, se compara POR BLOQUES:
cada línea de texto tiene que estar en el pasaje, y estas formas no se exigen como texto:
  **Bloque A. Primera visita**          etiqueta: cualquier línea que empieza por **
  *Si tiene el cuchillo:*               condición en cursiva, sola en su línea
  *Con la mujer:* —No te muevas.        condición en línea: solo se exige el texto de después
  1. Si Cheshire esperaba…              lista numerada: descripción
  Sin texto visible. / línea con `código`   descripción
  **Enlaces**                           los «…» de la línea se exigen como texto de enlace
  - «Hacer cola»: solo si `cola` es pendiente.   enlace: se exige «Hacer cola»; lo demás es descripción
    Puente (los dos casos): «—¡Espera!»   bajo un enlace, sangrada: se exige solo lo citado
  > *Porte elegante…*                   cita de documento (en el pasaje, <blockquote>)
  FIN CAPÍTULO 3 (con formato de título)   nota final entre paréntesis: basta con lo de antes
  | destino | pasaje | texto |         tabla: se exigen las celdas, menos la primera columna
  [[Volver->Hall]], (if: …)[…]          markup de Harlowe tal cual: vale, se compara como el pasaje
Cualquier otra forma se exige como TEXTO. comprobar_ficha.py avisa de las que lo parecen (viñetas «- » sin «…», títulos
###, flechas →, «Si …:» sin cursiva, [notas], líneas sangradas sin «…»). Para ver cómo se tratará cada línea:
  python3 tools/comprobar_pasaje.py --formas <ficha> -->


## AÑADIDOS
<!-- Cada detalle sensorial nuevo de la narración enriquecida, uno por línea. "Ninguno" si no hay. -->

## DUDAS
<!-- Lo que hubo que suponer, con 2-3 opciones. "Ninguna" si no hay. -->
