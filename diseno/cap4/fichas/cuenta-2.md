---
id: cap4/cuenta/2
capitulo: 4
estado: implementada
pasaje: _frag/cap4/cuenta/2
aprobacion: 2026-12-21
tipo: fragmento
personajes: [samantha, cheshire]
lugares: [exterior]
lee_estado: [c4's cheshire]
escribe_estado: []
salidas: []
longitud: corta
---
<!--
Esqueleto de diseno-capitulos (T-168, 2026-12-17). Pasaje: «_frag/cap4/cuenta/2». Decisiones: D4-23 (diseno/cap4/diseno.md).
Lo que sale de una variable de estado se nombra con su clave de D4-29 (c4 = $estado's cap4). Lugar: exterior (bible/lugares/exterior.md, T-178).
Siguiente paso: preparacion-pasaje («Narración», con texto del autor). Comprobar: python3 tools/comprobar_ficha.py <ficha.md>
-->
## Objetivo narrativo (una frase)
Indicio 2 de la cuenta atrás: algo no va bien.

## Hechos obligatorios (lista; la IA no puede quitar ni cambiar ninguno)
- Samantha: intranquilidad: se siente observada (autor, mensaje 7).
- Si Cheshire acompaña: más alterada.
- Vale para cualquier ubicación: no nombra el sitio (D4-23).
- Sin números ni avisos de mecánica.

## Detalles permitidos (opcional: si no se listan, solo detalles neutros)
- Anochecer, niebla sobre el agua, frío, humedad, hierba, el hospital a la espalda y las luces de la mansión en lo alto (borrador, «El exterior es una isla»).

## Prohibido
- Nombrar a la mujer o verla del todo antes del ataque.
- Decir cuántos pasos quedan.
- Explicar qué es el exterior, por qué el hospital está en una isla o qué son Cheshire y la mujer (M-07, MUJ-04, CHE-10).

## Tono
Inquietud creciente.

## Variantes (opcional: texto que cambia según el estado; qué variable y qué cambia)
`c4's cheshire` acompana o no.

## Narración
<!-- Borrador de la IA (regla «Huecos», T-182) sobre el esquema (mensajes 7 y 8), aceptado por el autor (2026-12-20). Del autor, el indicio (sentirse observada) y Cheshire más alterada; de la IA, la redacción y la frase de Cheshire. No nombra el lugar (D4-23).
Texto plano por casos: la implementación lo traduce a Harlowe. -->
Samantha no consigue quitarse de encima la sensación de que alguien la mira. Se gira varias veces. Solo hay niebla, hierba y sombras. Aun así, la sensación no se va.
**Con Cheshire (estado `acompana`):**
Cheshire camina pegada a ella, mirando a todos lados, sin rastro de su sonrisa.

(text-colour:purple)[Cheshire: ] —No me gusta esto. No me gusta nada. Vamos a la mansión, ¿vale?

## Narración enriquecida
<!-- Lo rellena generacion-pasaje a partir de "Narración". Lo aprueba el autor. -->
Samantha no consigue quitarse de encima la sensación de que alguien la mira. Se gira varias veces. Tiene la piel de la nuca erizada. Solo hay niebla, hierba y sombras. Aun así, la sensación no se va.
**Con Cheshire (estado `acompana`):**
Cheshire camina pegada a ella, mirando a todos lados, sin rastro de su sonrisa.

(text-colour:purple)[Cheshire: ] —No me gusta esto. No me gusta nada. Vamos a la mansión, ¿vale?

## AÑADIDOS
<!-- Lo rellena generacion-pasaje. -->
- «Tiene la piel de la nuca erizada» (tacto).

## DUDAS
<!-- Lo rellena generacion-pasaje. -->
Ninguna.
