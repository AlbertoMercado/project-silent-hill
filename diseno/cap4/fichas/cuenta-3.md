---
id: cap4/cuenta/3
capitulo: 4
estado: implementada
pasaje: _frag/cap4/cuenta/3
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
Esqueleto de diseno-capitulos (T-168, 2026-12-17). Pasaje: «_frag/cap4/cuenta/3». Decisiones: D4-23 (diseno/cap4/diseno.md).
Lo que sale de una variable de estado se nombra con su clave de D4-29 (c4 = $estado's cap4). Lugar: exterior (bible/lugares/exterior.md, T-178).
Siguiente paso: preparacion-pasaje («Narración», con texto del autor). Comprobar: python3 tools/comprobar_ficha.py <ficha.md>
-->
## Objetivo narrativo (una frase)
Indicio 3 de la cuenta atrás: algo no va bien.

## Hechos obligatorios (lista; la IA no puede quitar ni cambiar ninguno)
- Samantha: «jura» que unos arbustos o la hierba se han movido; la sensación es más intensa (autor, mensaje 7).
- Si Cheshire acompaña: alterada, pide no seguir hacia atrás.
- Vale para cualquier ubicación: no nombra el sitio (D4-23).
- Sin números ni avisos de mecánica.

## Detalles permitidos (opcional: si no se listan, solo detalles neutros)
- Anochecer, niebla sobre el agua, frío, humedad, hierba, el hospital a la espalda y las luces de la mansión en lo alto (borrador, «El exterior es una isla»).

## Prohibido
- Nombrar a la mujer o verla del todo antes del ataque.
- Decir cuántos pasos quedan.
- Explicar qué es el exterior, por qué el hospital está en una isla o qué son Cheshire y la mujer (M-07, MUJ-04, CHE-10).

## Tono
Miedo contenido, a punto de romperse.

## Variantes (opcional: texto que cambia según el estado; qué variable y qué cambia)
`c4's cheshire` acompana o no.

## Narración
<!-- Borrador de la IA (regla «Huecos», T-182) sobre el esquema (mensajes 7 y 8), aceptado por el autor (2026-12-20). Del autor, el indicio (jura que la hierba se mueve) y Cheshire pidiendo no volver atrás; de la IA, la redacción y la frase de Cheshire. No nombra el lugar (D4-23).
Texto plano por casos: la implementación lo traduce a Harlowe. -->
Algo se mueve entre la hierba, a unos metros. Samantha se queda clavada en el sitio. Juraría que los arbustos se han agitado, y no sopla nada de viento. La sensación de que algo la sigue es ya tan fuerte que le cuesta respirar.
**Con Cheshire (estado `acompana`):**

(text-colour:purple)[Cheshire: ] —¡Para! —Cheshire la agarra del brazo, con los ojos muy abiertos—. No vuelvas atrás. Por favor. Hacia la mansión, ahora.

## Narración enriquecida
<!-- Lo rellena generacion-pasaje a partir de "Narración". Lo aprueba el autor. -->
Algo se mueve entre la hierba, a unos metros. Un roce, y luego nada. Samantha se queda clavada en el sitio. Juraría que los arbustos se han agitado, y no sopla nada de viento. La sensación de que algo la sigue es ya tan fuerte que le cuesta respirar.
**Con Cheshire (estado `acompana`):**

(text-colour:purple)[Cheshire: ] —¡Para! —Cheshire la agarra del brazo, con los ojos muy abiertos—. No vuelvas atrás. Por favor. Hacia la mansión, ahora.

## AÑADIDOS
<!-- Lo rellena generacion-pasaje. -->
- «Un roce, y luego nada» (sonido).

## DUDAS
<!-- Lo rellena generacion-pasaje. -->
Ninguna.
