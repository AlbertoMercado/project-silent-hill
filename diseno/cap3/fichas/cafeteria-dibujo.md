---
id: cap3/cafeteria/dibujo
capitulo: 3
estado: implementada
pasaje: Cafetería Dibujo
aprobacion: 2026-12-13
tipo: escena
personajes: [samantha, cheshire]
lugares: [hospital]
lee_estado: [$estado's cap3's cola]
escribe_estado: [$estado's cap3's consulta (enlace)]
salidas: [cap3/cafeteria/cola, cap3/hall]
longitud: corta
---
<!--
Esqueleto de diseno-capitulos (T-002, 2026-11-27). Pasaje: «Cafetería Dibujo». Decisiones: D-22; JUS-01 (diseno/cap3/diseno.md).
Lo que sale de una variable de estado se nombra con su clave de D-34. Siguiente paso: preparacion-pasaje («Narración»).
Comprobar: python3 tools/comprobar_ficha.py <ficha.md>
-->
## Objetivo narrativo (una frase)
La hoja es un dibujo de Cheshire con rasgos felinos.

## Hechos obligatorios (lista; la IA no puede quitar ni cambiar ninguno)
- La hoja muestra un dibujo de una figura que Samantha reconoce de inmediato: una figura gótica con camiseta sin mangas, pantalón vaquero corto, medias de rayas y guantes que cubren los antebrazos: Cheshire (esquema, CHE-02).
- El dibujo la muestra con rasgos felinos (JUS-01).
- Samantha guarda el dibujo (ya está en el inventario; no tiene uso en el cap. 3, D-22).
- Salidas: ir a la barra (mientras no haya hecho la cola; va a `Cafetería Cola`) o volver al hall (va a `Hall` y marca la vuelta de sala, D-36). Decidido por el autor (2026-12-03, T-060), como en `Cafetería Mesa`; antes: volver a `Cafetería`.

## Detalles permitidos (opcional: si no se listan, solo detalles neutros)
-

## Prohibido
- Explicar por qué el chico dibuja a Cheshire (H-15, spoiler).
- Nombrar a Justin, Valerie o Derek: ningún nombre aparece en el cap. 3 (JUS-02, VAL-04, DER-03)
- Calificar el trazo o relacionarlo con los dibujos del expediente (D-31).

## Tono
Desconcierto.

## Variantes (opcional: texto que cambia según el estado; qué variable y qué cambia)
Ninguna.

## Narración
<!-- Texto del autor (T-060): sin base en el .twee; borrador desde el esquema (línea 57), JUS-01 y CHE-02, aprobado tal cual por el autor (2026-12-03).
Texto plano: la implementación lo traduce a Harlowe. -->
Samantha coge la hoja y le da la vuelta.
Lo reconoce al instante. Es un dibujo, y la figura que la mira desde el papel no podría ser de nadie más: una chica gótica con una camiseta sin mangas, un pantalón vaquero corto, medias de rayas y unos guantes que le cubren los antebrazos. Cheshire.
Pero no es exactamente ella. Hay algo en el dibujo que la convierte en otra cosa. Entre el pelo le asoman unas orejas puntiagudas, los ojos son rasgados, con las pupilas finas como rendijas, y la sonrisa es un poco demasiado ancha. Es Cheshire, y a la vez es un gato.
Samantha levanta la vista hacia la sala. La gente sigue con sus bandejas, sus colas y sus mesas, sin mirarla. El chico no está por ninguna parte.
Vuelve a mirar el dibujo. ¿De qué conoce él a Cheshire?
No encuentra respuesta. Dobla la hoja con cuidado, por la misma esquina que ya estaba doblada, y la guarda.

**Enlaces**
- «Ir a la barra»: solo si aún no ha hecho la cola; va a `Cafetería Cola`.
- «Volver al hall»: va a `Hall`; marca la vuelta de sala (D-36).

## Narración enriquecida
<!-- Lo rellena generacion-pasaje a partir de "Narración". Lo aprueba el autor. -->
Samantha coge la hoja y le da la vuelta. El papel es fino y cruje un poco entre sus dedos.
Lo reconoce al instante. Es un dibujo, y la figura que la mira desde el papel no podría ser de nadie más: una chica gótica con una camiseta sin mangas, un pantalón vaquero corto, medias de rayas y unos guantes que le cubren los antebrazos. Cheshire.
Pero no es exactamente ella. Hay algo en el dibujo que la convierte en otra cosa. Entre el pelo le asoman unas orejas puntiagudas, los ojos son rasgados, con las pupilas finas como rendijas, y la sonrisa es un poco demasiado ancha. Es Cheshire, y a la vez es un gato.
Samantha levanta la vista hacia la sala. La gente sigue con sus bandejas, sus colas y sus mesas, sin mirarla. El ruido de la sala vuelve a llenarle los oídos. El chico no está por ninguna parte.
Vuelve a mirar el dibujo. ¿De qué conoce él a Cheshire?
No encuentra respuesta. Dobla la hoja con cuidado, por la misma esquina que ya estaba doblada, y la guarda.

**Enlaces**
- «Ir a la barra»: solo si aún no ha hecho la cola; va a `Cafetería Cola`.
- «Volver al hall»: va a `Hall`; marca la vuelta de sala (D-36).

## AÑADIDOS
<!-- Cada detalle sensorial nuevo de la narración enriquecida, uno por línea. "Ninguno" si no hay. -->
- «El papel es fino y cruje un poco entre sus dedos» (tacto y sonido de la hoja; no califica el dibujo, D-31).
- «El ruido de la sala vuelve a llenarle los oídos» (sonido).

## DUDAS
<!-- Dudas de diseño abiertas (diseno-capitulos); generacion-pasaje añade las suyas, con 2-3 opciones. -->
Ninguna.
