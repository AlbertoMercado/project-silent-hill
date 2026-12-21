---
id: cap4/pullitas
capitulo: 4
estado: implementada
pasaje: _datos/cap4/pullitas
aprobacion: 2026-12-21
tipo: datos
personajes: [cheshire]
lugares: [exterior]
lee_estado: []
escribe_estado: []
salidas: []
longitud: corta
---
<!--
Esqueleto de diseno-capitulos (T-168, 2026-12-17). Pasaje: «_datos/cap4/pullitas». Decisiones: D4-15 (diseno/cap4/diseno.md).
Lo que sale de una variable de estado se nombra con su clave de D4-29 (c4 = $estado's cap4). Lugar: exterior (bible/lugares/exterior.md, T-178).
Siguiente paso: preparacion-pasaje («Narración», con texto del autor). Comprobar: python3 tools/comprobar_ficha.py <ficha.md>
-->
## Objetivo narrativo (una frase)
Las frases de Cheshire al repetir una ubicación con ella.

## Hechos obligatorios (lista; la IA no puede quitar ni cambiar ninguno)
- Etiquetas `biblioteca datos`. Solo datos: una lista de frases (regla 6).
- Frases sencillas, del tipo «¿Otra vez?» o «¿Qué se supone que esperas encontrar?» (autor, mensaje 3).

## Detalles permitidos (opcional: si no se listan, solo detalles neutros)
- Las dos frases del autor y las que añada en preparación.

## Prohibido
- Explicar por qué se impacienta.

## Tono
Cheshire impaciente, burlona (CHE-06).

## Variantes (opcional: texto que cambia según el estado; qué variable y qué cambia)
Ninguna.

## Narración
<!-- Las dos primeras, del autor (mensaje 3 del esquema); las otras cuatro, Borrador de la IA a petición del autor (regla «Huecos», T-182), aceptado por él (2026-12-20). Una frase por fila de la tabla (regla 6); el fragmento `_frag/cap4/pullita` las pone en boca de Cheshire.
Texto plano: la implementación lo traduce a Harlowe. -->
¿Otra vez?
¿Qué se supone que esperas encontrar?
¿Vamos a dar vueltas toda la noche?
Esto ya lo hemos visto, por si no te acuerdas.
Qué emocionante. Igual que hace un rato.
Si buscas la salida, te aviso: no está aquí.

## Narración enriquecida
<!-- Lo rellena generacion-pasaje a partir de "Narración". Lo aprueba el autor. Mismas frases, en una tabla para que comprobar_pasaje.py las compare (T-193; forma aprobada por el autor el 2026-12-21). -->
| orden | frase |
|---|---|
| 1 | ¿Otra vez? |
| 2 | ¿Qué se supone que esperas encontrar? |
| 3 | ¿Vamos a dar vueltas toda la noche? |
| 4 | Esto ya lo hemos visto, por si no te acuerdas. |
| 5 | Qué emocionante. Igual que hace un rato. |
| 6 | Si buscas la salida, te aviso: no está aquí. |

## AÑADIDOS
<!-- Lo rellena generacion-pasaje. -->
Ninguno.

## DUDAS
<!-- Lo rellena generacion-pasaje. -->
Ninguna.
