---
id: cap3/salida-patio
capitulo: 3
estado: esqueleto
pasaje:
aprobacion:
tipo: escena
personajes: [samantha, mujer]
lugares: [hospital]
lee_estado: [$estado's heredado's cap2's encuentro]
escribe_estado: [afinidad +10 (en el enlace al epílogo)]
salidas: [_frag/afinidad/cambiar, cap3/epilogo]
longitud: corta
---
<!--
Esqueleto de diseno-capitulos (T-002, 2026-11-27). Pasaje: «Salida Patio». Decisiones: D-26, D-36, D-43 (diseno/cap3/diseno.md).
Lo que sale de una variable de estado se nombra con su clave de D-34. Siguiente paso: preparacion-pasaje («Narración»).
Comprobar: python3 tools/comprobar_ficha.py <ficha.md>
-->
## Objetivo narrativo (una frase)
Antes de cruzar la valla, Samantha mira atrás; luego sale del hospital.

## Hechos obligatorios (lista; la IA no puede quitar ni cambiar ninguno)
- Antes de salir, Samantha echa un vistazo atrás (esquema).
- Sale finalmente: es uno de los dos finales del capítulo (esquema).
- El enlace al `Epílogo` suma afinidad +10 (D-26, D-36).

## Detalles permitidos (opcional: si no se listan, solo detalles neutros)
-

## Prohibido
- Explicar qué es la mujer (MUJ-04).
- Mostrar o insinuar un marcador de afinidad: es oculta (D-27, M-08); solo se nota en el trato de Cheshire (CHE-11)

## Tono
Salida con una última inquietud.

## Variantes (opcional: texto que cambia según el estado; qué variable y qué cambia)
- `encuentro` del cap. 2 es si: en una ventana de la tercera planta ve una figura asomada; el destello azul de los ojos es inconfundible y la mira fijamente (esquema; HOS-04). Si no (también UNKNOWN, D-33), sin figura.

## Narración
<!-- Texto del autor. La IA no lo inventa. Lo rellena preparacion-pasaje. -->

## Narración enriquecida
<!-- Lo rellena generacion-pasaje a partir de "Narración". Lo aprueba el autor. -->

## AÑADIDOS
<!-- Cada detalle sensorial nuevo de la narración enriquecida, uno por línea. "Ninguno" si no hay. -->

## DUDAS
<!-- Dudas de diseño abiertas (diseno-capitulos); generacion-pasaje añade las suyas, con 2-3 opciones. -->

