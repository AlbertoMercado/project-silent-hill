---
id: cap3/inicio
capitulo: 3
estado: esqueleto
pasaje:
aprobacion:
tipo: hub
personajes: [samantha, marta, cheshire, hartmann]
lugares: [hospital]
lee_estado: [$estado's heredado's cap2's cheshire; $estado's cap3's cheshire_hall]
escribe_estado: [$estado's cap3 e $estado's inventario (guarda de primera vez, con _frag/cap3/estado_inicial)]
salidas: [cap3/estado-inicial, cap3/hall/menu]
longitud: larga
---
<!--
Esqueleto de diseno-capitulos (T-002, 2026-11-27). Pasaje: «Inicio». Decisiones: D-06, D-07, D-19, D-28, D-45 (diseno/cap3/diseno.md).
Lo que sale de una variable de estado se nombra con su clave de D-34. Siguiente paso: preparacion-pasaje («Narración»).
Comprobar: python3 tools/comprobar_ficha.py <ficha.md>
-->
## Objetivo narrativo (una frase)
Samantha, recién salida de la sesión con Hartmann, está en el hall; Marta la increpa y se va, y Samantha tiene que decidir adónde ir.

## Hechos obligatorios (lista; la IA no puede quitar ni cambiar ninguno)
- Samantha está en mitad del hall principal tras la sesión con Hartmann del final del cap. 2 (esquema).
- Marta la increpa: que se vaya a su habitación y deje de molestar (esquema; trato de MAR-02).
- Después Marta se aleja por uno de los pasillos y desaparece; no se dice adónde ni por qué (D-28). La recepción queda desatendida.
- En el hall está la estatua de mármol que se parece a Hartmann (D-19, HAR-05).
- Al final, el menú del hall (`_frag/cap3/hall/menu`).
- Con guarda de primera vez, muestra `_frag/cap3/estado_inicial` antes de nada (D-45).

## Detalles permitidos (opcional: si no se listan, solo detalles neutros)
- Base: «Inicio» del `.twee` (Marta, la estatua, la marcha de Marta).
- HOS-05: fluorescentes que parpadean, baldosas, olor a desinfectante.

## Prohibido
- Adelantar SAM-07, HAR-07 o MAR-06: solo los cuenta el fragmento 1 (V-5, M-11)
- Que Marta mire o mencione la recepción o la vitrina.
- Mostrar o insinuar un marcador de afinidad: es oculta (D-27, M-08); solo se nota en el trato de Cheshire (CHE-11)

## Tono
Tensión contenida; Samantha aún aturdida por la sesión.

## Variantes (opcional: texto que cambia según el estado; qué variable y qué cambia)
- `$estado's cap3's cheshire_hall` es esperando: un párrafo más antes del menú, en el que Samantha mira a la escalera y ve a Cheshire escondida detrás, sonriendo y haciéndole señas cómplices para que se acerque (esquema; base: «Cheshire Hall» del `.twee`). Ese día el destino de la escalera es acercarse a Cheshire (D-35).

## Narración
<!-- Texto del autor. La IA no lo inventa. Lo rellena preparacion-pasaje. -->

## Narración enriquecida
<!-- Lo rellena generacion-pasaje a partir de "Narración". Lo aprueba el autor. -->

## AÑADIDOS
<!-- Cada detalle sensorial nuevo de la narración enriquecida, uno por línea. "Ninguno" si no hay. -->

## DUDAS
<!-- Dudas de diseño abiertas (diseno-capitulos); generacion-pasaje añade las suyas, con 2-3 opciones. -->

