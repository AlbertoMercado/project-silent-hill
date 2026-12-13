---
id: cap3/destinos
capitulo: 3
estado: implementada
pasaje: _datos/cap3/destinos
aprobacion: 2026-12-13
tipo: datos
personajes: [samantha]
lugares: [hospital]
lee_estado: []
escribe_estado: [tabla de destinos del hall (texto y pasaje)]
salidas: []
longitud: corta
---
<!--
Esqueleto de diseno-capitulos (T-002, 2026-11-27). Pasaje: «_datos/cap3/destinos». Decisiones: D-06, D-35 (diseno/cap3/diseno.md).
Lo que sale de una variable de estado se nombra con su clave de D-34. Siguiente paso: preparacion-pasaje («Narración»).
Comprobar: python3 tools/comprobar_ficha.py <ficha.md>
-->
## Objetivo narrativo (una frase)
Tabla de datos con el texto del enlace y el pasaje de cada destino del menú del hall.

## Hechos obligatorios (lista; la IA no puede quitar ni cambiar ninguno)
- Una fila por destino: puerta principal (a `Puerta Principal` o, con la llave, a `Salida Puerta`), recepción, aseos, cafetería, biblioteca, escalera, sala de consultas y patio (tabla «Transiciones»).
- Solo datos: la disponibilidad la decide el menú (D-35, regla 6).
- El destino de la escalera tiene dos textos: el normal y acercarse a Cheshire, cuando espera (D-07).
- Con la llave, el destino de la puerta principal cambia de texto y dice que usa la llave: «Abrir la puerta principal con la llave» (decidido por el autor, T-060, DUDA opción b).

## Detalles permitidos (opcional: si no se listan, solo detalles neutros)
- Los textos de enlace del `.twee` como base («Asomarse a la Recepción», «Salir al patio»…).

## Prohibido
- Enlaces escritos como strings: la tabla guarda texto y pasaje por separado (regla 6).

## Tono
Textos de enlace breves, en la voz de las decisiones de Samantha.

## Variantes (opcional: texto que cambia según el estado; qué variable y qué cambia)
Ninguna.

## Narración
<!-- Aprobado por el autor (T-060): textos de enlace desde la base del .twee. Sin texto visible fuera del menú; el orden de la tabla es el del menú. -->
| destino | pasaje | texto del enlace |
|---|---|---|
| puerta principal (sin la llave) | Puerta Principal | Ir a la puerta principal |
| puerta principal (con la llave) | Salida Puerta | Abrir la puerta principal con la llave |
| recepción | Recepción | Asomarse a la recepción |
| aseos | Aseos | Ir a los aseos |
| cafetería | Cafetería | Ir a la cafetería |
| biblioteca | Biblioteca | Ir a la biblioteca |
| escalera (normal) | Escalera | Subir las escaleras |
| escalera (Cheshire espera) | Escalera | Acercarse a Cheshire |
| sala de consultas | Sala de Consulta | Entrar en la sala de consultas |
| patio | Patio | Salir al patio |

## Narración enriquecida
<!-- Lo rellena generacion-pasaje a partir de "Narración". Lo aprueba el autor. -->
| destino | pasaje | texto del enlace |
|---|---|---|
| puerta principal (sin la llave) | Puerta Principal | Ir a la puerta principal |
| puerta principal (con la llave) | Salida Puerta | Abrir la puerta principal con la llave |
| recepción | Recepción | Asomarse a la recepción |
| aseos | Aseos | Ir a los aseos |
| cafetería | Cafetería | Ir a la cafetería |
| biblioteca | Biblioteca | Ir a la biblioteca |
| escalera (normal) | Escalera | Subir las escaleras |
| escalera (Cheshire espera) | Escalera | Acercarse a Cheshire |
| sala de consultas | Sala de Consulta | Entrar en la sala de consultas |
| patio | Patio | Salir al patio |

## AÑADIDOS
<!-- Cada detalle sensorial nuevo de la narración enriquecida, uno por línea. "Ninguno" si no hay. -->
Ninguno.

## DUDAS
<!-- Dudas de diseño abiertas (diseno-capitulos); generacion-pasaje añade las suyas, con 2-3 opciones. -->
Ninguna.
