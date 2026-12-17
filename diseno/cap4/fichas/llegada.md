---
id: cap4/llegada
capitulo: 4
estado: esqueleto
pasaje:
aprobacion:
tipo: fragmento
personajes: [samantha, cheshire]
lugares: []
lee_estado: [c4 (aviso, pasos, fase, cheshire)]
escribe_estado: []
salidas: []
longitud: corta
---
<!--
Esqueleto de diseno-capitulos (T-168, 2026-12-17). Pasaje: «_frag/cap4/llegada». Decisiones: D4-08, D4-15, D4-23, D4-24, D4-27 (diseno/cap4/diseno.md).
Lo que sale de una variable de estado se nombra con su clave de D4-29 (c4 = $estado's cap4). El exterior aún no está en bible/ (DUDA-9): lugares vacío.
Siguiente paso: preparacion-pasaje («Narración», con texto del autor). Comprobar: python3 tools/comprobar_ficha.py <ficha.md>
-->
## Objetivo narrativo (una frase)
Cuenta, al llegar a una ubicación, lo que ha dejado el movimiento: la pullita, el indicio de la cuenta atrás o la persecución.

## Hechos obligatorios (lista; la IA no puede quitar ni cambiar ninguno)
- Lo muestran todas las ubicaciones al empezar su texto. Solo lee estado.
- `aviso` alcanza: Cheshire la alcanza, le pregunta por qué retrocede y sigue con ella (D4-24).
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
<!-- Texto del autor. La IA no lo inventa. Lo rellena preparacion-pasaje. -->

## Narración enriquecida
<!-- Lo rellena generacion-pasaje a partir de "Narración". Lo aprueba el autor. -->

## AÑADIDOS
<!-- Lo rellena generacion-pasaje. -->

## DUDAS
<!-- Lo rellena generacion-pasaje. -->
