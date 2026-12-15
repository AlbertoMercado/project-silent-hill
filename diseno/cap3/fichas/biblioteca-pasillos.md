---
id: cap3/biblioteca/pasillos
capitulo: 3
estado: implementada
pasaje: Biblioteca Pasillos
aprobacion: 2026-12-13
tipo: escena
personajes: [samantha, valerie]
lugares: [hospital]
lee_estado: [$estado's cap3's acertijo]
escribe_estado: [$estado's cap3's acertijo, $estado's inventario (Acertijo) (guarda); $estado's cap3's consulta (enlace)]
salidas: [cap3/hall]
longitud: larga
---
<!--
Esqueleto de diseno-capitulos (T-002, 2026-11-27). Pasaje: «Biblioteca Pasillos». Decisiones: D-21, D-47; VAL-01, M-13, SAM-12 (diseno/cap3/diseno.md).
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
- **Presentación del acertijo (D-47; autor, 2026-12-15, T-138):** los seis versos se ven sobre una nota de papel pequeña, con el estilo de los documentos (`.pagina-libro`), dentro de este pasaje, entre «Hay unas líneas escritas a mano:» y «Samantha lo lee una vez». Sin pasaje ni enlace nuevos, y el texto de las narraciones no cambia.
- Con guarda de primera vez: `acertijo` encontrado y «Acertijo» al inventario (D-34).
- Salida: volver al hall (va a `Hall` y marca la vuelta de sala, D-36). Decidido por el autor (2026-12-03, T-060), como en las subescenas de la cafetería; antes: volver a `Biblioteca`.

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
<!-- Texto del autor (T-060): sin base en el .twee; borrador desde el esquema (línea 65), VAL-01, SAM-12 y M-13 (literal), aprobado tal cual por el autor (2026-12-03).
Texto plano: la implementación lo traduce a Harlowe. -->
Samantha se adentra en los pasillos. Uno lleva a otro, y ese a otro más, y pronto deja de saber por dónde ha entrado. No le importa. Recorre con la vista estantería tras estantería, rozando los lomos con la yema de los dedos, leyendo títulos en voz baja, solo con los labios.
Y entonces los ve. *Alicia en el país de las maravillas.* *Los tres mosqueteros.* *El extraño caso del Dr. Jekyll y Mr. Hyde.* *Drácula.* Sus favoritos, uno detrás de otro, y muchos más a su alrededor. Saca uno a medias de la estantería solo para sentir su peso, y lo vuelve a dejar en su sitio con cuidado. Es como encontrarse con viejos amigos en un lugar donde no esperaba conocer a nadie.
Tan absorta está que tarda en darse cuenta del susurro.
Es apenas un siseo a su espalda, alguien que murmura para sí. Samantha se gira despacio.
En la mesa más cercana hay una chica joven, pelirroja, con un vestido precioso, tan inmaculado que parece fuera de lugar en aquel sitio. Tiene un libro abierto delante y, al lado, una hoja de papel llena de anotaciones. Trabaja con el ceño fruncido, murmurando, tachando, volviendo a empezar. Se la nota frustrada. En un momento dado se lleva la mano al pelo, lacio y perfectamente cepillado, y lo aparta de la cara con un gesto impaciente.
Samantha no puede dejar de mirarla.
La chica lo nota. Levanta la vista de golpe, con el ceño todavía fruncido, y la encara.

(text-colour:#ff69b4)[Chica pelirroja:] —¿Tengo monos en la cara o algo?

El tono es tan desagradable que Samantha aparta la mirada de inmediato, sin decir nada, con las mejillas encendidas.
La chica suelta un bufido. Cierra el libro de mala manera, de un golpe seco, recoge sus cosas, se levanta y se marcha entre las estanterías.
Samantha no puede evitar seguirla con la mirada mientras se aleja. Por eso lo ve: del libro, al cerrarlo, se ha escapado un pequeño trozo de papel, que planea un instante y se posa en el suelo.

(text-colour:yellow)[Samantha:] —¡Oy…!

Un carraspeo la corta en seco. Samantha se gira. Al fondo del pasillo, la recepcionista la mira con los labios apretados y una advertencia muy clara en los ojos.
Samantha cierra la boca.
Cuando vuelve a mirar, la chica ya ha desaparecido. Se acerca al trozo de papel, se agacha y lo recoge. Hay unas líneas escritas a mano:
*Un círculo estrecho, triste y decaído, por un puente caminaba.*
*Lo habían confundido con una letra y eso lo apenaba.*
*Al final del puente con el infinito se topó.*
*Parecía cansado y abatido, así que a ponerse en pie lo ayudó.*
*Verse erguidos, uno junto al otro, a ambos animó.*
*Así decidieron esperar, en aquel paraje otoñal, entre luces y campanas, la llegada de la Navidad.*
Samantha lo lee una vez. Luego otra. No entiende nada. ¿Un círculo que camina? ¿Un infinito que se pone en pie? Frunce el ceño, igual que la chica hace un momento.
Dobla el papel y se lo guarda.

**Enlaces**
- «Volver al hall»: va a `Hall`; marca la vuelta de sala (D-36).

## Narración enriquecida
<!-- Lo rellena generacion-pasaje a partir de "Narración". Lo aprueba el autor. -->
Samantha se adentra en los pasillos. Uno lleva a otro, y ese a otro más, y pronto deja de saber por dónde ha entrado. No le importa. Recorre con la vista estantería tras estantería, rozando los lomos con la yema de los dedos, leyendo títulos en voz baja, solo con los labios. Huele a polvo y a cola de encuadernar.
Y entonces los ve. *Alicia en el país de las maravillas.* *Los tres mosqueteros.* *El extraño caso del Dr. Jekyll y Mr. Hyde.* *Drácula.* Sus favoritos, uno detrás de otro, y muchos más a su alrededor. Saca uno a medias de la estantería solo para sentir su peso, y lo vuelve a dejar en su sitio con cuidado. Es como encontrarse con viejos amigos en un lugar donde no esperaba conocer a nadie.
Tan absorta está que tarda en darse cuenta del susurro.
Es apenas un siseo a su espalda, alguien que murmura para sí. Samantha se gira despacio.
En la mesa más cercana hay una chica joven, pelirroja, con un vestido precioso, tan inmaculado que parece fuera de lugar en aquel sitio. Tiene un libro abierto delante y, al lado, una hoja de papel llena de anotaciones. Trabaja con el ceño fruncido, murmurando, tachando, volviendo a empezar. Se la nota frustrada. En un momento dado se lleva la mano al pelo, lacio y perfectamente cepillado, y lo aparta de la cara con un gesto impaciente.
Samantha no puede dejar de mirarla.
La chica lo nota. Levanta la vista de golpe, con el ceño todavía fruncido, y la encara.

(text-colour:#ff69b4)[Chica pelirroja:] —¿Tengo monos en la cara o algo?

El tono es tan desagradable que Samantha aparta la mirada de inmediato, sin decir nada, con las mejillas encendidas.
La chica suelta un bufido. Cierra el libro de mala manera, de un golpe seco, recoge sus cosas, se levanta y se marcha entre las estanterías. Sus pasos se pierden enseguida entre los libros.
Samantha no puede evitar seguirla con la mirada mientras se aleja. Por eso lo ve: del libro, al cerrarlo, se ha escapado un pequeño trozo de papel, que planea un instante y se posa en el suelo.

(text-colour:yellow)[Samantha:] —¡Oy…!

Un carraspeo la corta en seco. Samantha se gira. Al fondo del pasillo, la recepcionista la mira con los labios apretados y una advertencia muy clara en los ojos.
Samantha cierra la boca.
Cuando vuelve a mirar, la chica ya ha desaparecido. Se acerca al trozo de papel, se agacha y lo recoge. Hay unas líneas escritas a mano:
*Un círculo estrecho, triste y decaído, por un puente caminaba.*
*Lo habían confundido con una letra y eso lo apenaba.*
*Al final del puente con el infinito se topó.*
*Parecía cansado y abatido, así que a ponerse en pie lo ayudó.*
*Verse erguidos, uno junto al otro, a ambos animó.*
*Así decidieron esperar, en aquel paraje otoñal, entre luces y campanas, la llegada de la Navidad.*
Samantha lo lee una vez. Luego otra. No entiende nada. ¿Un círculo que camina? ¿Un infinito que se pone en pie? Frunce el ceño, igual que la chica hace un momento.
Dobla el papel y se lo guarda.

**Enlaces**
- «Volver al hall»: va a `Hall`; marca la vuelta de sala (D-36).

## AÑADIDOS
<!-- Cada detalle sensorial nuevo de la narración enriquecida, uno por línea. "Ninguno" si no hay. -->
- «Huele a polvo y a cola de encuadernar» (olor).
- «Sus pasos se pierden enseguida entre los libros» (sonido, cuando se va la chica).

## DUDAS
<!-- Dudas de diseño abiertas (diseno-capitulos); generacion-pasaje añade las suyas, con 2-3 opciones. -->
Ninguna.
