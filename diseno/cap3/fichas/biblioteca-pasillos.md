---
id: cap3/biblioteca/pasillos
capitulo: 3
estado: esqueleto
pasaje:
aprobacion:
tipo: escena
personajes: [samantha, valerie]
lugares: [hospital]
lee_estado: [$estado's cap3's acertijo]
escribe_estado: [$estado's cap3's acertijo, $estado's inventario (Acertijo) (guarda)]
salidas: [cap3/biblioteca]
longitud: larga
---
<!--
Esqueleto de diseno-capitulos (T-002, 2026-11-27). Pasaje: «Biblioteca Pasillos». Decisiones: D-21; VAL-01, M-13, SAM-12 (diseno/cap3/diseno.md).
Lo que sale de una variable de estado se nombra con su clave de D-34. Siguiente paso: preparacion-pasaje («Narración»).
Comprobar: python3 tools/comprobar_ficha.py <ficha.md>
-->
## Objetivo narrativo (una frase)
Perdida entre las estanterías, Samantha ve a una chica pelirroja que la encara, se va y pierde un papel con un acertijo.

## Hechos obligatorios (lista; la IA no puede quitar ni cambiar ninguno)
- Samantha se pierde entre los pasillos y ve algunos de sus favoritos: «Alicia en el país de las maravillas», «Los tres mosqueteros», «El extraño caso del Dr. Jekyll y Mr. Hyde», «Drácula» (SAM-12).
- Absorta, oye un susurro a su espalda; se gira y ve a una chica pelirroja con un vestido inmaculado, el pelo lacio perfectamente cepillado, trabajando con un libro y una hoja, frustrada (VAL-01).
- La chica nota su mirada y la encara: «¿Tengo monos en la cara o algo?», con tono muy desagradable. Samantha aparta la mirada (VAL-01).
- La chica bufa, cierra el libro de mala manera y se marcha; del libro cae un trozo de papel (VAL-01).
- Samantha empieza a decir «¡Oye!», pero un carraspeo de la recepcionista la detiene (esquema).
- Recoge el papel: es el acertijo, con el texto literal de M-13. Queda más confundida y lo guarda (esquema).
- Con guarda de primera vez: `acertijo` encontrado y «Acertijo» al inventario (D-34).

## Detalles permitidos (opcional: si no se listan, solo detalles neutros)
-

## Prohibido
- Nombrar a Justin, Valerie o Derek: ningún nombre aparece en el cap. 3 (JUS-02, VAL-04, DER-03)
- Cambiar una sola palabra del acertijo (M-13).
- Decir para qué quiere la chica el acertijo (VAL-02 no se cuenta aquí).

## Tono
Refugio de los libros roto por la hostilidad.

## Variantes (opcional: texto que cambia según el estado; qué variable y qué cambia)
Ninguna.

## Narración
<!-- Texto del autor. La IA no lo inventa. Lo rellena preparacion-pasaje. -->

## Narración enriquecida
<!-- Lo rellena generacion-pasaje a partir de "Narración". Lo aprueba el autor. -->

## AÑADIDOS
<!-- Cada detalle sensorial nuevo de la narración enriquecida, uno por línea. "Ninguno" si no hay. -->

## DUDAS
<!-- Dudas de diseño abiertas (diseno-capitulos); generacion-pasaje añade las suyas, con 2-3 opciones. -->

