---
id: cap3/biblioteca
capitulo: 3
estado: esqueleto
pasaje:
aprobacion:
tipo: escena
personajes: [samantha]
lugares: [hospital]
lee_estado: [$estado's cap3 (biblioteca, acertijo)]
escribe_estado: [$estado's cap3's biblioteca (guarda); $estado's cap3's consulta (enlace)]
salidas: [cap3/biblioteca/pasillos, cap3/hall]
longitud: media
---
<!--
Esqueleto de diseno-capitulos (T-002, 2026-11-27). Pasaje: «Biblioteca». Decisiones: D-21; HOS-06, SAM-12 (diseno/cap3/diseno.md).
Lo que sale de una variable de estado se nombra con su clave de D-34. Siguiente paso: preparacion-pasaje («Narración»).
Comprobar: python3 tools/comprobar_ficha.py <ficha.md>
-->
## Objetivo narrativo (una frase)
Samantha entra en una biblioteca en silencio, tropieza con un carrito y la recepcionista la reprende.

## Hechos obligatorios (lista; la IA no puede quitar ni cambiar ninguno)
- Varios pasillos con mesas alargadas entre estanterías llenas de libros y un pequeño escritorio con una mujer que hace de recepción (esquema, HOS-06).
- Silencio completo. Samantha avanza mirando las estanterías, algo fascinada: siempre le gustó leer, le resulta reconfortante (esquema, SAM-12).
- Tropieza con un carrito de dejar libros; el ruido es ensordecedor y todos se giran hacia ella (esquema).
- La recepcionista se levanta y le dice que no se puede hacer ruido y que, si no sabe estar en silencio, se marche; Samantha se disculpa (esquema).
- Opciones: explorar los pasillos (mientras no tenga el acertijo, D-21) y volver al hall, que marca la vuelta de sala (D-36).
- La primera visita se marca con guarda (D-34).

## Detalles permitidos (opcional: si no se listan, solo detalles neutros)
- Recepcionista y lectores: figurantes (M-14).

## Prohibido
- Explicar las incoherencias del lugar o de las heridas (M-07)

## Tono
Calma rota por el estruendo; vergüenza.

## Variantes (opcional: texto que cambia según el estado; qué variable y qué cambia)
- Segunda visita y siguientes: solo Samantha entrando y la recepcionista mirándola de malas maneras (esquema, D-21).

## Narración
<!-- Texto del autor. La IA no lo inventa. Lo rellena preparacion-pasaje. -->

## Narración enriquecida
<!-- Lo rellena generacion-pasaje a partir de "Narración". Lo aprueba el autor. -->

## AÑADIDOS
<!-- Cada detalle sensorial nuevo de la narración enriquecida, uno por línea. "Ninguno" si no hay. -->

## DUDAS
<!-- Dudas de diseño abiertas (diseno-capitulos); generacion-pasaje añade las suyas, con 2-3 opciones. -->

