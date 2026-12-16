---
id: cap3/salida-puerta
capitulo: 3
estado: implementada
pasaje: Salida Puerta
aprobacion: 2026-12-13
tipo: escena
personajes: [samantha, mujer]
lugares: [hospital]
lee_estado: [$estado's heredado's cap2's encuentro]
escribe_estado: [afinidad −10 y $estado's cap3's salida = puerta (en el enlace al epílogo)]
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
- El enlace al `Epílogo` resta afinidad −10 (D-26, D-36) y pone `salida` a puerta (D-34; registro, posición 8; T-157). Dice «Cruzar la puerta»: el texto acaba en el umbral y el enlace la saca (decidido por el autor, T-060).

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
<!-- Texto del autor (T-060): sin base en el .twee; borrador desde el esquema (línea 40), aprobado tal cual por el autor. La afinidad −10 va dentro del enlace (D-36), la pone implementacion. -->
Samantha se planta frente al portón doble con la llave apretada en el puño, tan fuerte que el metal se le clava en la palma. La etiqueta cuelga de la anilla y tiembla con ella: «Puerta Principal».
Mete la llave en la cerradura. Entra con un roce áspero, como si llevara mucho tiempo sin usarse. La gira despacio, conteniendo el aliento.
Clac.
Esta vez el sonido no es una negativa. El cerrojo cede y la puerta se abre unos centímetros con un quejido largo de bisagras. Por la rendija entra un aire distinto, más frío, que no huele a desinfectante.
Samantha se queda quieta un instante, con la mano en el pomo. Algo la obliga a girarse y mirar el hall por última vez: la estatua de mármol, la recepción vacía, la escalera central perdiéndose en la penumbra de los pisos superiores.
(if: $estado's heredado's cap2's encuentro is "si")[
Entonces lo ve. En lo alto de la escalera, un destello azulado. Después, una figura que baja los escalones a cuatro patas, despacio, con los codos y las rodillas doblados en ángulos que un cuerpo no debería tener. Se detiene a mitad de camino. Dos ojos azules, desorbitados, se clavan en ella sin parpadear.
Samantha retrocede hasta el umbral con el corazón golpeándole el pecho, incapaz de apartar la vista de esos ojos que parecen seguirla.
]
(else:)[
Nada se mueve. Solo el zumbido de los fluorescentes y el eco de su propia respiración. Aun así, le cuesta apartar la vista, como si el edificio pudiera llamarla de vuelta.
]

(link: "Cruzar la puerta")[(go-to: "Epílogo")]

## Narración enriquecida
<!-- Lo rellena generacion-pasaje a partir de "Narración". Lo aprueba el autor. -->
Samantha se planta frente al portón doble con la llave apretada en el puño, tan fuerte que el metal se le clava en la palma. La etiqueta cuelga de la anilla y tiembla con ella: «Puerta Principal».
Mete la llave en la cerradura. Entra con un roce áspero, como si llevara mucho tiempo sin usarse. La gira despacio, conteniendo el aliento.
Clac.
Esta vez el sonido no es una negativa. El cerrojo cede y la puerta se abre unos centímetros con un quejido largo de bisagras. Por la rendija entra un aire distinto, más frío, que no huele a desinfectante.
Samantha se queda quieta un instante, con la mano en el pomo helado. Algo la obliga a girarse y mirar el hall por última vez: la estatua de mármol, la recepción vacía, la escalera central perdiéndose en la penumbra de los pisos superiores.
(if: $estado's heredado's cap2's encuentro is "si")[
Entonces lo ve. En lo alto de la escalera, un destello azulado. Después, una figura que baja los escalones a cuatro patas, despacio, con los codos y las rodillas doblados en ángulos que un cuerpo no debería tener. Se detiene a mitad de camino. Dos ojos azules, desorbitados, se clavan en ella sin parpadear.
Samantha retrocede hasta el umbral con el corazón golpeándole el pecho, incapaz de apartar la vista de esos ojos que parecen seguirla.
]
(else:)[
Nada se mueve. Solo el zumbido de los fluorescentes y el eco de su propia respiración. Aun así, le cuesta apartar la vista, como si el edificio pudiera llamarla de vuelta.
]

(link: "Cruzar la puerta")[(go-to: "Epílogo")]

## AÑADIDOS
<!-- Cada detalle sensorial nuevo de la narración enriquecida, uno por línea. "Ninguno" si no hay. -->
- «helado», en el pomo (temperatura; el aire más frío que entra por la rendija ya estaba).

## DUDAS
<!-- Dudas de diseño abiertas (diseno-capitulos); generacion-pasaje añade las suyas, con 2-3 opciones. -->
Ninguna.
