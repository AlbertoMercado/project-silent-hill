---
id: cap4/lago/cheshire
capitulo: 4
estado: implementada
pasaje: _frag/cap4/lago/cheshire
aprobacion: 2026-12-21
tipo: fragmento
personajes: [cheshire]
lugares: [exterior]
lee_estado: [$estado's afinidad (tramo)]
escribe_estado: []
salidas: []
longitud: corta
---
<!--
Esqueleto de diseno-capitulos (T-168, 2026-12-17). Pasaje: «_frag/cap4/lago/cheshire». Decisiones: D4-16 (diseno/cap4/diseno.md).
Lo que sale de una variable de estado se nombra con su clave de D4-29 (c4 = $estado's cap4). Lugar: exterior (bible/lugares/exterior.md, T-178).
Siguiente paso: preparacion-pasaje («Narración», con texto del autor). Comprobar: python3 tools/comprobar_ficha.py <ficha.md>
-->
## Objetivo narrativo (una frase)
Cheshire comenta algo junto al lago, y el comentario deja ver cómo está la relación.

## Hechos obligatorios (lista; la IA no puede quitar ni cambiar ninguno)
- Cuatro variantes según el tramo de la afinidad en ese momento: hostil, recelosa, cómplice, aliada (M-08).
- Llegar al lago no suma ni resta.
- Cuatro frases, una por tramo (DUDA-5): propuestas por la IA y aceptadas por el autor (2026-12-20, T-179).

## Detalles permitidos (opcional: si no se listan, solo detalles neutros)
- Anochecer, niebla sobre el agua, frío, humedad, hierba, el hospital a la espalda y las luces de la mansión en lo alto (borrador, «El exterior es una isla»).

## Prohibido
- Nombrar el tramo o la afinidad.

## Tono
De frío a cercano, según el tramo.

## Variantes (opcional: texto que cambia según el estado; qué variable y qué cambia)
Tramo de `$estado's afinidad`.

## Narración
<!-- Borrador de la IA a petición del autor (regla «Huecos», T-182), aceptado por él (2026-12-20): cierra T-179 y DUDA-5. De fría a cercana (CHE-06, CHE-11); la recelosa anticipa el reflejo sin explicarlo. Ninguna nombra el tramo.
Texto plano por casos: la implementación lo traduce a Harlowe. -->
**Hostil:**

(text-colour:purple)[Cheshire: ] —Bebe, si quieres. A ver si así se te aclaran las ideas.

**Recelosa:**

(text-colour:purple)[Cheshire: ] —Agua quieta… —Mira la superficie y luego a Samantha, de reojo—. No te fíes de lo que parece tranquilo.

**Cómplice:**

(text-colour:purple)[Cheshire: ] —¿Ves? No todo aquí fuera es tan horrible —dice, agachándose a su lado para mojarse los dedos.

**Aliada:**

(text-colour:purple)[Cheshire: ] —Descansa un poco. —Se sienta en la orilla, muy cerca de ella—. Yo vigilo.

## Narración enriquecida
<!-- Lo rellena generacion-pasaje a partir de "Narración". Lo aprueba el autor. -->
**Hostil:**

(text-colour:purple)[Cheshire: ] —Bebe, si quieres. A ver si así se te aclaran las ideas.

**Recelosa:**

(text-colour:purple)[Cheshire: ] —Agua quieta… —Mira la superficie y luego a Samantha, de reojo—. No te fíes de lo que parece tranquilo.

**Cómplice:**

(text-colour:purple)[Cheshire: ] —¿Ves? No todo aquí fuera es tan horrible —dice, agachándose a su lado para mojarse los dedos.

**Aliada:**

(text-colour:purple)[Cheshire: ] —Descansa un poco. —Se sienta en la orilla, muy cerca de ella—. Yo vigilo.

## AÑADIDOS
<!-- Lo rellena generacion-pasaje. -->
Ninguno.

## DUDAS
<!-- Lo rellena generacion-pasaje. -->
Ninguna.
