---
id: cap3/candado-fallido
capitulo: 3
estado: implementada
pasaje: Candado Fallido
aprobacion: 2026-12-13
tipo: escena
personajes: [samantha]
lugares: [hospital]
lee_estado: []
escribe_estado: []
salidas: [cap3/candado, cap3/recepcion]
longitud: corta
---
<!--
Esqueleto de diseno-capitulos (T-002, 2026-11-27). Pasaje: «Candado Fallido». Decisiones: D-38 (diseno/cap3/diseno.md).
Lo que sale de una variable de estado se nombra con su clave de D-34. Siguiente paso: preparacion-pasaje («Narración»).
Comprobar: python3 tools/comprobar_ficha.py <ficha.md>
-->
## Objetivo narrativo (una frase)
La combinación no es correcta y Samantha suelta el candado, frustrada.

## Hechos obligatorios (lista; la IA no puede quitar ni cambiar ninguno)
- El candado no se abre; Samantha lo suelta frustrada (esquema).
- Puede volver a intentarlo (`Candado`) o dejarlo (`Recepción`) (D-38). Enlaces: «Intentarlo de nuevo» y «Apartarse de la vitrina» (decidido por el autor, T-060).
- El mismo texto sale con cualquier combinación errónea, también con el campo vacío (decidido por el autor, T-060).

## Detalles permitidos (opcional: si no se listan, solo detalles neutros)
-

## Prohibido
- Pistas sobre la combinación.

## Tono
Frustración breve.

## Variantes (opcional: texto que cambia según el estado; qué variable y qué cambia)
Ninguna.

## Narración
<!-- Texto del autor (T-060): sin base en el .twee; borrador desde el esquema (línea 109), aprobado tal cual por el autor. Mismo texto en cada fallo, también con el campo vacío. -->
Clic. Clic. Clic. Clic. Las cuatro ruedecillas quedan alineadas y Samantha tira del arco con todas sus fuerzas.
Nada. El candado no cede ni un milímetro; solo responde un leve traqueteo metálico, casi burlón, contra las asas de la vitrina. Lo intenta otra vez, retorciéndolo, como si a fuerza de insistir pudiera convencerlo. El latón le muerde los dedos.
Al otro lado del cristal, la llave sigue colgada de su gancho, quieta, brillando bajo el fluorescente como si nada de esto fuera con ella.
Samantha suelta el candado de golpe. Rebota contra el cristal con un tintineo seco que la hace encogerse y mirar por encima del hombro, hacia el pasillo vacío.

(text-colour:yellow)[Samantha:] —Vamos… ¿cuál eres? —murmura entre dientes, con la frente apoyada en el vidrio frío.

[[Intentarlo de nuevo->Candado]]
[[Apartarse de la vitrina->Recepción]]

## Narración enriquecida
<!-- Lo rellena generacion-pasaje a partir de "Narración". Lo aprueba el autor. -->
Clic. Clic. Clic. Clic. Las cuatro ruedecillas quedan alineadas y Samantha tira del arco con todas sus fuerzas.
Nada. El candado no cede ni un milímetro; solo responde un leve traqueteo metálico, casi burlón, contra las asas de la vitrina. Lo intenta otra vez, retorciéndolo, como si a fuerza de insistir pudiera convencerlo. El latón le muerde los dedos y le deja en la piel un olor agrio a metal.
Al otro lado del cristal, la llave sigue colgada de su gancho, quieta, brillando bajo el fluorescente como si nada de esto fuera con ella.
Samantha suelta el candado de golpe. Rebota contra el cristal con un tintineo seco que la hace encogerse y mirar por encima del hombro, hacia el pasillo vacío. El tintineo se apaga poco a poco en el silencio.

(text-colour:yellow)[Samantha:] —Vamos… ¿cuál eres? —murmura entre dientes, con la frente apoyada en el vidrio frío.

[[Intentarlo de nuevo->Candado]]
[[Apartarse de la vitrina->Recepción]]

## AÑADIDOS
<!-- Cada detalle sensorial nuevo de la narración enriquecida, uno por línea. "Ninguno" si no hay. -->
- «y le deja en la piel un olor agrio a metal» (olor, tras «El latón le muerde los dedos»).
- «El tintineo se apaga poco a poco en el silencio» (sonido).

## DUDAS
<!-- Dudas de diseño abiertas (diseno-capitulos); generacion-pasaje añade las suyas, con 2-3 opciones. -->
Ninguna.
