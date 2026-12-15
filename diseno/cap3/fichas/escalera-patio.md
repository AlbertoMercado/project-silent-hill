---
id: cap3/escalera/patio
capitulo: 3
estado: implementada
pasaje: _frag/cap3/escalera/patio
aprobacion: 2026-12-13
tipo: fragmento
personajes: [samantha, cheshire]
lugares: [hospital]
lee_estado: []
escribe_estado: []
salidas: []
longitud: corta
---
<!--
Esqueleto de diseno-capitulos (T-002, 2026-11-27). Pasaje: «_frag/cap3/escalera/patio». Decisiones: D-08, D-09, D-42; HOS-08 (diseno/cap3/diseno.md).
Lo que sale de una variable de estado se nombra con su clave de D-34. Siguiente paso: preparacion-pasaje («Narración»).
Comprobar: python3 tools/comprobar_ficha.py <ficha.md>
-->
## Objetivo narrativo (una frase)
Cheshire le revela a Samantha una puerta tras la escalera que da al patio.

## Hechos obligatorios (lista; la IA no puede quitar ni cambiar ninguno)
- Cheshire revela un nuevo destino: el patio, por una puerta tras la escalera (esquema, HOS-08).
- Desde ahora el menú ofrece «Salir al patio» (D-08).
- Cheshire no se marcha en este fragmento: se queda junto a la puerta, con la mano en el picaporte, para que en `Escalera` se le pueda preguntar por el acertijo (D-41). Su marcha queda implícita al elegir «Alejarse de la escalera». Decidido por el autor (2026-12-03, T-060, opción a).

## Detalles permitidos (opcional: si no se listan, solo detalles neutros)
- CHE-06.

## Prohibido
- Contar lo que hay en el patio.
- Mostrar o insinuar un marcador de afinidad: es oculta (D-27, M-08); solo se nota en el trato de Cheshire (CHE-11)

## Tono
Cómplice.

## Variantes (opcional: texto que cambia según el estado; qué variable y qué cambia)
Ninguna.

## Narración
<!-- Texto del autor (T-060): base, el final de «Cheshire Escaleras» y de «Susto Escaleras» del .twee, en presente; empieza con «Pues conozco un modo» para seguir a `plan` y a `susto`, que terminan con Samantha asintiendo. Sin la marcha de Cheshire (opción a). Aprobado por el autor (2026-12-03).
Texto plano: la implementación lo traduce a Harlowe. -->
(text-colour:purple)[Cheshire: ] —Pues conozco un modo.

La sonrisa de Cheshire se ensancha. Con un ademán amplio, cómplice, señala un rincón en sombra detrás de la escalera, donde Samantha no había reparado hasta ahora: una puerta pequeña, casi escondida, encajada bajo los peldaños.

(text-colour:purple)[Cheshire: ] —Esa puerta da al patio. —Da un par de saltitos hasta ella y apoya la mano en el picaporte—. Y desde allí… bueno, digamos que hay un modo de salir al exterior. ¿O no te fías de mí?

Le guiña un ojo, sin esperar respuesta.

(text-colour:purple)[Cheshire: ] —Te espero fuera.

Samantha mira la puerta, con el estómago encogido. Ese nuevo camino puede ser una salida tanto como una trampa.

## Narración enriquecida
<!-- Lo rellena generacion-pasaje a partir de "Narración". Lo aprueba el autor. -->
(text-colour:purple)[Cheshire: ] —Pues conozco un modo.

La sonrisa de Cheshire se ensancha. Con un ademán amplio, cómplice, señala un rincón en sombra detrás de la escalera, donde Samantha no había reparado hasta ahora: una puerta pequeña, casi escondida, encajada bajo los peldaños. Del rincón llega un olor a humedad estancada.

(text-colour:purple)[Cheshire: ] —Esa puerta da al patio. —Da un par de saltitos hasta ella y apoya la mano en el picaporte—. Y desde allí… bueno, digamos que hay un modo de salir al exterior. ¿O no te fías de mí?

Le guiña un ojo, sin esperar respuesta.

(text-colour:purple)[Cheshire: ] —Te espero fuera.

Samantha mira la puerta, con el estómago encogido. Ese nuevo camino puede ser una salida tanto como una trampa.

## AÑADIDOS
<!-- Cada detalle sensorial nuevo de la narración enriquecida, uno por línea. "Ninguno" si no hay. -->
- «Del rincón llega un olor a humedad estancada» (olor; olor recurrente de `bible/estilo.md`; no cuenta nada del patio).

## DUDAS
<!-- Dudas de diseño abiertas (diseno-capitulos); generacion-pasaje añade las suyas, con 2-3 opciones. -->
Ninguna.
