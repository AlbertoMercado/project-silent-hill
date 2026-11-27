---
id: cap3/epilogo
capitulo: 3
estado: esqueleto
pasaje:
aprobacion:
tipo: escena
personajes: [mujer]
lugares: []
lee_estado: [$estado's verdad, $estado's cap3's cuchillo, $estado's inventario (Dibujo)]
escribe_estado: [$codigo_final (con _frag/codigo/generar)]
salidas: [_frag/codigo/generar]
longitud: media
---
<!--
Esqueleto de diseno-capitulos (T-002, 2026-11-27). Pasaje: «Epílogo». Decisiones: D-25; C-17 (DUDA) (diseno/cap3/diseno.md).
Lo que sale de una variable de estado se nombra con su clave de D-34. Siguiente paso: preparacion-pasaje («Narración»).
Comprobar: python3 tools/comprobar_ficha.py <ficha.md>
-->
## Objetivo narrativo (una frase)
Escena final, fuera de la mirada de Samantha: la mujer de la planta 3 araña una pared, y los arañazos dan el código para el capítulo 4.

## Hechos obligatorios (lista; la IA no puede quitar ni cambiar ninguno)
- Una habitación oscura; se oyen ruidos de algo que rasca la pared (esquema).
- La oscuridad se aclara: la extraña mujer de la planta 3, encorvada, araña incansable la pared (esquema, MUJ-01).
- Se detiene, gira la cabeza para mirar por encima del hombro y sale corriendo a cuatro patas hacia la oscuridad (esquema, MUJ-02).
- Deja a la vista la pared: los arañazos parecen formar una palabra (esquema).
- El código de salida lo genera `_frag/codigo/generar` (D-25) y se enseña con `(verbatim-print:)`.
- Termina con «FIN CAPÍTULO 3», como los caps. 1 y 2.
- Etiqueta `no-hud`.

## Detalles permitidos (opcional: si no se listan, solo detalles neutros)
-

## Prohibido
- Explicar qué es la mujer (MUJ-04, MUJ-05).

## Tono
Horror quieto; cierre de capítulo como en los anteriores.

## Variantes (opcional: texto que cambia según el estado; qué variable y qué cambia)
Ninguna.

## Narración
<!-- Texto del autor. La IA no lo inventa. Lo rellena preparacion-pasaje. -->

## Narración enriquecida
<!-- Lo rellena generacion-pasaje a partir de "Narración". Lo aprueba el autor. -->

## AÑADIDOS
<!-- Cada detalle sensorial nuevo de la narración enriquecida, uno por línea. "Ninguno" si no hay. -->

## DUDAS
<!-- Dudas de diseño abiertas (diseno-capitulos); generacion-pasaje añade las suyas, con 2-3 opciones. -->
- DUDA de canon (C-17, T-058): cómo aparece el código, que es una cadena (`P2_P3_C_A`). Opciones: (a) los arañazos forman la cadena entera, con los «_»; (b) los arañazos forman solo la palabra del cap. 3 y la cadena aparece aparte, como rótulo antes de «FIN CAPÍTULO 3»; (c) los arañazos forman la palabra del cap. 3 y Cheshire enseña la cadena en una última línea de cuarta pared.
