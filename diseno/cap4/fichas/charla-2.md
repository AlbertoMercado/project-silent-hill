---
id: cap4/charla/2
capitulo: 4
estado: implementada
pasaje: _frag/cap4/charla/2
aprobacion: 2026-12-21
tipo: fragmento
personajes: [samantha, cheshire]
lugares: [exterior]
lee_estado: [$estado's registro (justin_cap3)]
escribe_estado: []
salidas: []
longitud: corta
---
<!--
Esqueleto de diseno-capitulos (T-168, 2026-12-17). Pasaje: «_frag/cap4/charla/2». Decisiones: D4-14 (diseno/cap4/diseno.md).
Lo que sale de una variable de estado se nombra con su clave de D4-29 (c4 = $estado's cap4). Lugar: exterior (bible/lugares/exterior.md, T-178).
Siguiente paso: preparacion-pasaje («Narración», con texto del autor). Comprobar: python3 tools/comprobar_ficha.py <ficha.md>
-->
## Objetivo narrativo (una frase)
Samantha pregunta por quién hizo el dibujo, y Cheshire se queda sin respuesta.

## Hechos obligatorios (lista; la IA no puede quitar ni cambiar ninguno)
- **Si vio al chico** (`justin_cap3` distinto de sin_visitar): Samantha le dice que vio a un chico dibujando y le pregunta por él. Cheshire se queda paralizada un momento y luego intenta cambiar de tema.
- **Si no lo vio:** le pregunta si lo dibujó ella misma. Cheshire se queda parada, como mirando al vacío: «No… fue otra persona…».

## Detalles permitidos (opcional: si no se listan, solo detalles neutros)
- Anochecer, niebla sobre el agua, frío, humedad, hierba, el hospital a la espalda y las luces de la mansión en lo alto (borrador, «El exterior es una isla»).

## Prohibido
- Nombrar a Justin (JUS-02) o explicar quién es.
- Que Cheshire diga nada de su pasado (H-16 se siembra, no se explica).

## Tono
Un instante de grieta en Cheshire.

## Variantes (opcional: texto que cambia según el estado; qué variable y qué cambia)
`justin_cap3`: sin_visitar o no.

## Narración
<!-- Borrador de la IA (regla «Huecos», T-182) sobre las frases del autor (esquema, mensaje 3), aceptado por él (2026-12-20). Del autor, las dos preguntas, la parálisis y «No… fue otra persona…»; de la IA, el cambio de tema («Mira qué niebla…»), que no nombra a Justin (JUS-02) ni dice nada del pasado (H-16). «Vi a un chico dibujando» vale tanto si cogió el dibujo en el cap. 3 como si lo encontró en la valla.
Texto plano por casos: la implementación lo traduce a Harlowe. -->
**Si vio al chico en la cafetería del cap. 3:**

(text-colour:yellow)[Samantha:] —En la cafetería vi a un chico dibujando. ¿Lo conoces?

Cheshire se queda paralizada un instante. Luego sigue andando, más deprisa.

(text-colour:purple)[Cheshire: ] —Mira qué niebla —dice, sin mirarla—. Así no hay quien vea nada, ¿eh?

**Si no lo vio:**

(text-colour:yellow)[Samantha:] —¿Lo dibujaste tú?

Cheshire se detiene. Se queda mirando al frente, a ninguna parte, como si de pronto estuviera muy lejos.

(text-colour:purple)[Cheshire: ] —No… fue otra persona…

Un momento después parpadea y sigue caminando, como si nada.

## Narración enriquecida
<!-- Lo rellena generacion-pasaje a partir de "Narración". Lo aprueba el autor. -->
**Si vio al chico en la cafetería del cap. 3:**

(text-colour:yellow)[Samantha:] —En la cafetería vi a un chico dibujando. ¿Lo conoces?

Cheshire se queda paralizada un instante, con un pie todavía en el aire. Luego sigue andando, más deprisa.

(text-colour:purple)[Cheshire: ] —Mira qué niebla —dice, sin mirarla—. Así no hay quien vea nada, ¿eh?

**Si no lo vio:**

(text-colour:yellow)[Samantha:] —¿Lo dibujaste tú?

Cheshire se detiene. Se queda mirando al frente, a ninguna parte, como si de pronto estuviera muy lejos.

(text-colour:purple)[Cheshire: ] —No… fue otra persona…

Un momento después parpadea y sigue caminando, como si nada.

## AÑADIDOS
<!-- Lo rellena generacion-pasaje. -->
- «con un pie todavía en el aire» (vista; la parálisis en mitad del paso).

## DUDAS
<!-- Lo rellena generacion-pasaje. -->
Ninguna.
