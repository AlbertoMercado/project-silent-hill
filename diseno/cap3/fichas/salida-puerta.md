---
id: cap3/salida-puerta
capitulo: 3
estado: esqueleto
pasaje:
aprobacion:
tipo: escena
personajes: [samantha, mujer]
lugares: [hospital]
lee_estado: [$estado's heredado's cap2's encuentro]
escribe_estado: [afinidad −10 (en el enlace al epílogo)]
salidas: [_frag/afinidad/cambiar, cap3/epilogo]
longitud: media
---
<!--
Esqueleto de diseno-capitulos (T-002, 2026-11-27). Pasaje: «Salida Puerta». Decisiones: D-26, D-36, D-37 (diseno/cap3/diseno.md).
Lo que sale de una variable de estado se nombra con su clave de D-34. Siguiente paso: preparacion-pasaje («Narración»).
Comprobar: python3 tools/comprobar_ficha.py <ficha.md>
-->
## Objetivo narrativo (una frase)
Con la llave, Samantha abre la puerta principal y sale del hospital, con un último vistazo atrás.

## Hechos obligatorios (lista; la IA no puede quitar ni cambiar ninguno)
- Samantha usa la llave directamente y abre la puerta principal (esquema, D-37).
- Antes de salir echa un último vistazo al lugar.
- Sale del hospital: es uno de los dos finales del capítulo.
- El enlace al `Epílogo` resta afinidad −10 (D-26, D-36).

## Detalles permitidos (opcional: si no se listan, solo detalles neutros)
-

## Prohibido
- Explicar las incoherencias del lugar o de las heridas (M-07)
- Explicar qué es la mujer (MUJ-04).
- Mostrar o insinuar un marcador de afinidad: es oculta (D-27, M-08); solo se nota en el trato de Cheshire (CHE-11)

## Tono
Alivio con un poso de inquietud.

## Variantes (opcional: texto que cambia según el estado; qué variable y qué cambia)
- `$estado's heredado's cap2's encuentro` es si: al fijarse en las escaleras le parece ver un destello azulado y una figura extraña que baja a cuatro patas y la mira fijamente (MUJ-01, MUJ-02). Samantha sale con la inquietud de esos ojos persiguiéndola (esquema). Si no, sale sin la figura (D-33).

## Narración
<!-- Texto del autor. La IA no lo inventa. Lo rellena preparacion-pasaje. -->

## Narración enriquecida
<!-- Lo rellena generacion-pasaje a partir de "Narración". Lo aprueba el autor. -->

## AÑADIDOS
<!-- Cada detalle sensorial nuevo de la narración enriquecida, uno por línea. "Ninguno" si no hay. -->

## DUDAS
<!-- Dudas de diseño abiertas (diseno-capitulos); generacion-pasaje añade las suyas, con 2-3 opciones. -->

