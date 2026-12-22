---
id: cap4/llegada
capitulo: 4
estado: implementada
pasaje: _frag/cap4/llegada
aprobacion: 2026-12-21
tipo: fragmento
personajes: [samantha, cheshire]
lugares: [exterior]
lee_estado: [c4 (aviso, pasos, fase, cheshire)]
escribe_estado: []
salidas: []
longitud: corta
---
<!--
Esqueleto de diseno-capitulos (T-168, 2026-12-17). Pasaje: «_frag/cap4/llegada». Decisiones: D4-08, D4-15, D4-23, D4-24, D4-27 (diseno/cap4/diseno.md).
Lo que sale de una variable de estado se nombra con su clave de D4-29 (c4 = $estado's cap4). Lugar: exterior (bible/lugares/exterior.md, T-178).
Siguiente paso: preparacion-pasaje («Narración», con texto del autor). Comprobar: python3 tools/comprobar_ficha.py <ficha.md>
-->
## Objetivo narrativo (una frase)
Cuenta, al llegar a una ubicación, lo que ha dejado el movimiento: la pullita, el indicio de la cuenta atrás o la persecución.

## Hechos obligatorios (lista; la IA no puede quitar ni cambiar ninguno)
- Lo muestran todas las ubicaciones al empezar su texto. Solo lee estado.
- `aviso` alcanza: Cheshire la alcanza, le pregunta por qué retrocede y sigue con ella (D4-24). Sin pullita en esa llegada, aunque la ubicación se repita (autor, 2026-12-22; D4-36).
- `aviso` pullita: `_frag/cap4/pullita`.
- En la cuenta, el indicio del paso: `_frag/cap4/cuenta/1`, `/2` o `/3` según `pasos` (con la fachada en el paso 4, el 3: D4-25).
- En la persecución: `_frag/cap4/persecucion/huida` o `/ataque` según `aviso`.

## Detalles permitidos (opcional: si no se listan, solo detalles neutros)
- Anochecer, niebla sobre el agua, frío, humedad, hierba, el hospital a la espalda y las luces de la mansión en lo alto (borrador, «El exterior es una isla»).

## Prohibido
- Cambiar estado (regla 4).

## Tono
El de cada pieza.

## Variantes (opcional: texto que cambia según el estado; qué variable y qué cambia)
Ninguna.

## Narración
<!-- Propuesto por la IA (regla «Huecos», T-182) y aceptado por el autor (2026-12-20). Texto propio solo en «alcanza» (esquema, mensaje 3, respuesta 4: Cheshire la alcanza, le pregunta por qué retrocede y sigue con ella); el resto muestra fragmentos ya preparados (pullita, indicios de la cuenta, persecución).
Texto plano por casos: la implementación lo traduce a Harlowe. -->
**`aviso` alcanza:**
Unos pasos rápidos suenan a su espalda. Cheshire la alcanza y se le planta al lado, con los brazos cruzados.

(text-colour:purple)[Cheshire: ] —¿Se puede saber por qué retrocedes? —Resopla—. Venga, vamos. No pienso dejarte sola.

**Los demás avisos:** sin texto propio (muestran su fragmento).

## Narración enriquecida
<!-- Lo rellena generacion-pasaje a partir de "Narración". Lo aprueba el autor. -->
**`aviso` alcanza:**
Unos pasos rápidos suenan a su espalda. Cheshire la alcanza, todavía jadeando por la carrera, y se le planta al lado, con los brazos cruzados.

(text-colour:purple)[Cheshire: ] —¿Se puede saber por qué retrocedes? —Resopla—. Venga, vamos. No pienso dejarte sola.

**Los demás avisos:** sin texto propio (muestran su fragmento).

## AÑADIDOS
<!-- Lo rellena generacion-pasaje. -->
- «todavía jadeando por la carrera» (sonido).

## DUDAS
<!-- Lo rellena generacion-pasaje. -->
Ninguna.
