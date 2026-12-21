---
id: cap4/codigo/erroneo
capitulo: 4
estado: implementada
pasaje: _frag/cap4/codigo/erroneo
aprobacion: 2026-12-21
tipo: fragmento
personajes: [cheshire]
lugares: []
lee_estado: [$codigo's erroneos, $codigo's orden]
escribe_estado: []
salidas: []
longitud: corta
---
<!--
Esqueleto de diseno-capitulos (T-168, 2026-12-17). Pasaje: «_frag/cap4/codigo/erroneo». Decisiones: D4-31; T-076 (diseno/cap4/diseno.md).
Lo que sale de una variable de estado se nombra con su clave de D4-29 (c4 = $estado's cap4). Sin lugar.
Siguiente paso: preparacion-pasaje («Narración», con texto del autor). Comprobar: python3 tools/comprobar_ficha.py <ficha.md>
-->
## Objetivo narrativo (una frase)
Añadido del cap. 4 a la reacción común `erroneo`: Cheshire dice qué parte del código no le cuadra.

## Hechos obligatorios (lista; la IA no puede quitar ni cambiar ninguno)
- Se muestra debajo de `_frag/codigo/reaccion/erroneo`, dentro de `Comprobación del código` (docs/CODIGO-ENCADENADO.md §5 bis).
- Lee `$codigo's erroneos` (posiciones de las piezas mal: 1 PALABRA, 2 registro, 3 cordura, 4 afinidad) y `$codigo's orden`.
- Dice qué pieza falla con palabras de la ficción, sin tecnicismos («posición», «registro», «eslabón»): por ejemplo, la primera palabra, el trozo de letras, el número, la última palabra.
- Del registro no puede decir qué letra falla (regla del registro 4): solo que esa parte no cuadra.
- No cambia estado ni tiene enlaces.

## Detalles permitidos (opcional: si no se listan, solo detalles neutros)
- Anochecer, niebla sobre el agua, frío, humedad, hierba, el hospital a la espalda y las luces de la mansión en lo alto (borrador, «El exterior es una isla»).

## Prohibido
- Tecnicismos del código.
- Decir el valor correcto de la pieza.

## Tono
Cheshire, irritada como en la reacción común, pero concreta.

## Variantes (opcional: texto que cambia según el estado; qué variable y qué cambia)
Una frase por pieza que falla; si fallan varias, las nombra todas.

## Narración
<!-- Propuesto por la IA (regla «Huecos», T-182) y aceptado por el autor (2026-12-20). Sin tecnicismos: la primera palabra, el trozo de letras, el número, la última palabra; del registro no dice qué letra falla (regla del registro 4). Si fallan varias piezas, salen todas, en orden.
Texto plano por casos: la implementación lo traduce a Harlowe. -->
**Siempre (si falla alguna pieza):**
Cheshire ladea la cabeza y repasa la clave con un dedo, en el aire, trozo a trozo.
**Pieza 1 (la primera palabra):**

(text-colour:purple)[Cheshire: ] —La primera palabra no es la que te di. Esa no la reconozco.

**Pieza 2 (el trozo de letras):**

(text-colour:purple)[Cheshire: ] —Ese trozo de letras de en medio… no cuadra. Algo has copiado mal.

**Pieza 3 (el número):**

(text-colour:purple)[Cheshire: ] —Y ese número no me suena de nada.

**Pieza 4 (la última palabra):**

(text-colour:purple)[Cheshire: ] —La última palabra tampoco es la buena.

## Narración enriquecida
<!-- Lo rellena generacion-pasaje a partir de "Narración". Lo aprueba el autor. -->
**Siempre (si falla alguna pieza):**
Cheshire ladea la cabeza y repasa la clave con un dedo, en el aire, trozo a trozo.
**Pieza 1 (la primera palabra):**

(text-colour:purple)[Cheshire: ] —La primera palabra no es la que te di. Esa no la reconozco.

**Pieza 2 (el trozo de letras):**

(text-colour:purple)[Cheshire: ] —Ese trozo de letras de en medio… no cuadra. Algo has copiado mal.

**Pieza 3 (el número):**

(text-colour:purple)[Cheshire: ] —Y ese número no me suena de nada.

**Pieza 4 (la última palabra):**

(text-colour:purple)[Cheshire: ] —La última palabra tampoco es la buena.

## AÑADIDOS
<!-- Lo rellena generacion-pasaje. -->
Ninguno.

## DUDAS
<!-- Lo rellena generacion-pasaje. -->
Ninguna.
