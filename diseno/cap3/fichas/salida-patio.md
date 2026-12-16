---
id: cap3/salida-patio
capitulo: 3
estado: implementada
pasaje: Salida Patio
aprobacion: 2026-12-13
tipo: escena
personajes: [samantha, mujer]
lugares: [hospital]
lee_estado: [$estado's heredado's cap2's encuentro]
escribe_estado: [afinidad +10 y $estado's cap3's salida = patio (en el enlace al epílogo)]
salidas: [_frag/afinidad/cambiar, cap3/epilogo]
longitud: corta
---
<!--
Esqueleto de diseno-capitulos (T-002, 2026-11-27). Pasaje: «Salida Patio». Decisiones: D-26, D-36, D-43 (diseno/cap3/diseno.md).
Lo que sale de una variable de estado se nombra con su clave de D-34. Siguiente paso: preparacion-pasaje («Narración»).
Comprobar: python3 tools/comprobar_ficha.py <ficha.md>
-->
## Objetivo narrativo (una frase)
Antes de cruzar la valla, Samantha mira atrás; luego sale del hospital.

## Hechos obligatorios (lista; la IA no puede quitar ni cambiar ninguno)
- Antes de salir, Samantha echa un vistazo atrás (esquema).
- Sale finalmente: es uno de los dos finales del capítulo (esquema).
- El enlace al `Epílogo` suma afinidad +10 (D-26, D-36) y pone `salida` a patio (D-34; registro, posición 8; T-157).

## Detalles permitidos (opcional: si no se listan, solo detalles neutros)
-

## Prohibido
- Explicar qué es la mujer (MUJ-04).
- Mostrar o insinuar un marcador de afinidad: es oculta (D-27, M-08); solo se nota en el trato de Cheshire (CHE-11)

## Tono
Salida con una última inquietud.

## Variantes (opcional: texto que cambia según el estado; qué variable y qué cambia)
- `encuentro` del cap. 2 es si: en una ventana de la tercera planta ve una figura asomada; el destello azul de los ojos es inconfundible y la mira fijamente (esquema; HOS-04). Si no (también UNKNOWN, D-33), sin figura.

## Narración
<!-- Borrador desde el esquema (T-060): el .twee no tiene texto. Misma estructura que `salida-puerta` (y la misma frase «como si el edificio pudiera llamarla de vuelta», a propósito). La mujer según MUJ-01, sin explicarla (MUJ-04). DUDA (Cheshire al salir): opción a, los arbustos vacíos. Aprobado por el autor (2026-12-09).
Texto plano por casos: la implementación lo traduce a Harlowe. -->
**Texto común de apertura**
Samantha se agacha frente al hueco de la valla. Los alambres rotos le rozan el pelo cuando mete primero un brazo, luego el hombro.
Antes de pasar del todo, algo la obliga a detenerse y mirar atrás.
El patio sigue igual: los pacientes caminando en círculos, los enfermeros vigilando, los bancos de hierro. Los arbustos, a su lado, están vacíos. Cheshire ya no está.
Por encima de los muros se alza la fachada gris del hospital, con sus hileras de ventanas. Sin querer, sus ojos suben hasta las de la tercera planta.
**Caso 1. Con la mujer (`encuentro` del cap. 2 es si)**
Entonces la ve. En una de las ventanas de la planta 3 hay una figura asomada, pegada al cristal. Una melena rubia y apagada le cae sobre la cara, pero entre los mechones brilla un destello azul, inconfundible. Dos ojos desorbitados la miran fijamente, sin parpadear.
Samantha se queda helada, a medio cruzar, incapaz de apartar la vista. La figura no se mueve. Solo mira.
**Caso 2. Sin la mujer (`encuentro` no es si; también UNKNOWN, D-33)**
Las ventanas están vacías, oscuras, como ojos cerrados. Nada se mueve tras ellas. Aun así, le cuesta apartar la vista, como si el edificio pudiera llamarla de vuelta.
**Texto común de cierre**
Samantha traga saliva, se da la vuelta y termina de cruzar.
**Enlace**
- «Cruzar la valla»: afinidad +10 (`_frag/afinidad/cambiar`, D-26, D-36) y va a `Epílogo`.

## Narración enriquecida
<!-- Lo rellena generacion-pasaje a partir de "Narración". Lo aprueba el autor. -->
**Texto común de apertura**
Samantha se agacha frente al hueco de la valla, sobre la tierra blanda. Los alambres rotos, fríos, le rozan el pelo cuando mete primero un brazo, luego el hombro.
Antes de pasar del todo, algo la obliga a detenerse y mirar atrás.
El patio sigue igual: los pacientes caminando en círculos, los enfermeros vigilando, los bancos de hierro. Los arbustos, a su lado, están vacíos. Cheshire ya no está.
Por encima de los muros se alza la fachada gris del hospital, con sus hileras de ventanas. Sin querer, sus ojos suben hasta las de la tercera planta.
**Caso 1. Con la mujer (`encuentro` del cap. 2 es si)**
Entonces la ve. En una de las ventanas de la planta 3 hay una figura asomada, pegada al cristal. Una melena rubia y apagada le cae sobre la cara, pero entre los mechones brilla un destello azul, inconfundible. Dos ojos desorbitados la miran fijamente, sin parpadear.
Samantha se queda helada, a medio cruzar, incapaz de apartar la vista. La figura no se mueve. Solo mira.
**Caso 2. Sin la mujer (`encuentro` no es si; también UNKNOWN, D-33)**
Las ventanas están vacías, oscuras, como ojos cerrados. Nada se mueve tras ellas. Aun así, le cuesta apartar la vista, como si el edificio pudiera llamarla de vuelta.
**Texto común de cierre**
Samantha traga saliva, se da la vuelta y termina de cruzar.
**Enlace**
- «Cruzar la valla»: afinidad +10 (`_frag/afinidad/cambiar`, D-26, D-36) y va a `Epílogo`.

## AÑADIDOS
<!-- Cada detalle sensorial nuevo de la narración enriquecida, uno por línea. "Ninguno" si no hay. -->
- «sobre la tierra blanda», al agacharse frente al hueco (tacto; la tierra de los arbustos, HOS-04).
- «fríos», en los alambres que le rozan el pelo (temperatura).

## DUDAS
<!-- Dudas de diseño abiertas (diseno-capitulos); generacion-pasaje añade las suyas, con 2-3 opciones. -->
Ninguna.
