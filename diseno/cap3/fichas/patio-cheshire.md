---
id: cap3/patio/cheshire
capitulo: 3
estado: esqueleto
pasaje:
aprobacion:
tipo: escena
personajes: [samantha, cheshire]
lugares: [hospital]
lee_estado: [$estado's cap3's deportista]
escribe_estado: []
salidas: [cap3/salida-patio]
longitud: media
---
<!--
Esqueleto de diseno-capitulos (T-002, 2026-11-27). Pasaje: «Patio Cheshire». Decisiones: D-26, D-43; HOS-04 (diseno/cap3/diseno.md).
Lo que sale de una variable de estado se nombra con su clave de D-34. Siguiente paso: preparacion-pasaje («Narración»).
Comprobar: python3 tools/comprobar_ficha.py <ficha.md>
-->
## Objetivo narrativo (una frase)
Cheshire, en los arbustos, le muestra a Samantha una valla rota por la que escapar.

## Hechos obligatorios (lista; la IA no puede quitar ni cambiar ninguno)
- Samantha llega junto a Cheshire, escondida en los arbustos (esquema).
- Al final, Cheshire le muestra un hueco entre los arbustos con un tramo de valla rota por el que puede escapar (esquema, HOS-04).
- El enlace es salir por la valla (`Salida Patio`).

## Detalles permitidos (opcional: si no se listan, solo detalles neutros)
- CHE-06.

## Prohibido
- Mostrar o insinuar un marcador de afinidad: es oculta (D-27, M-08); solo se nota en el trato de Cheshire (CHE-11)

## Tono
Complicidad, con crueldad si hubo deportista.

## Variantes (opcional: texto que cambia según el estado; qué variable y qué cambia)
- `deportista` levantado o sandwich: Cheshire le pregunta por qué se molesta en ayudar a los demás (esquema).
- `deportista` sandwich (reaccionó con violencia): además se burla: eso es lo que la espera si ayuda a otros, que la traten con violencia (esquema).
- `deportista` sin_ayudar: va directa a la valla.

## Narración
<!-- Texto del autor. La IA no lo inventa. Lo rellena preparacion-pasaje. -->

## Narración enriquecida
<!-- Lo rellena generacion-pasaje a partir de "Narración". Lo aprueba el autor. -->

## AÑADIDOS
<!-- Cada detalle sensorial nuevo de la narración enriquecida, uno por línea. "Ninguno" si no hay. -->

## DUDAS
<!-- Dudas de diseño abiertas (diseno-capitulos); generacion-pasaje añade las suyas, con 2-3 opciones. -->

