---
id: cap3/recepcion
capitulo: 3
estado: implementada
pasaje: Recepción
aprobacion: 2026-12-13
tipo: escena
personajes: [samantha]
lugares: [hospital]
lee_estado: [$estado's cap3's recepcion]
escribe_estado: [$estado's cap3's recepcion (guarda)]
salidas: [cap3/candado, cap3/hall]
longitud: media
---
<!--
Esqueleto de diseno-capitulos (T-002, 2026-11-27). Pasaje: «Recepción». Decisiones: D-12, D-28, D-38 (diseno/cap3/diseno.md).
Lo que sale de una variable de estado se nombra con su clave de D-34. Siguiente paso: preparacion-pasaje («Narración»).
Comprobar: python3 tools/comprobar_ficha.py <ficha.md>
-->
## Objetivo narrativo (una frase)
Samantha se asoma a la recepción vacía y descubre de dónde venía el destello: una llave en una vitrina con candado.

## Hechos obligatorios (lista; la IA no puede quitar ni cambiar ninguno)
- La recepción está vacía: Marta no está y nadie más ocupa el mostrador (D-28, HOS-09).
- La primera vez se describe todo el lugar, y Samantha se da cuenta de que el destello viene de una llave dentro de una vitrina de cristal cerrada con un candado de números (esquema, HOS-09).
- Puede inspeccionar el candado (`Candado`) o volver al hall. Enlaces: «Examinar el candado» y «Salir de la recepción» (decidido por el autor, T-060).
- Solo se puede visitar mientras no tenga la llave (D-12).

## Detalles permitidos (opcional: si no se listan, solo detalles neutros)
- MAR-03: el mostrador de Marta.
- HOS-05.

## Prohibido
- Decir adónde ha ido Marta o por qué no está (D-28).
- Leer ya la etiqueta de la llave: se lee al cogerla.

## Tono
Curiosidad nerviosa; el silencio de un puesto vacío.

## Variantes (opcional: texto que cambia según el estado; qué variable y qué cambia)
- Visitas siguientes: texto corto, sin la descripción completa. Sin ser escueto: tres párrafos breves (decidido por el autor, T-060).

## Narración
<!-- Texto del autor (T-060): sin base en el .twee (pasaje vacío); borrador desde el esquema (línea 108), aprobado por el autor con la frase final de Samantha explícita. La guarda de `recepcion` la fija implementacion (D-34, regla 4). -->
(if: $estado's cap3's recepcion is "sin_visitar")[
Samantha rodea el mostrador despacio, como quien entra en un sitio prohibido. Nadie le sale al paso. La silla de Marta está vacía, apartada de la mesa.
Sobre el mostrador, el desorden que vio desde la puerta: carpetas apiladas sin criterio, hojas sueltas con los bordes doblados, un bolígrafo sin capuchón. Huele a papel viejo y a desinfectante. Un fluorescente parpadea encima de ella, con un zumbido que se le mete en los dientes.
Al fondo, contra la pared, hay una vitrina de cristal. Es ahí donde nace el destello. Samantha se acerca hasta que su aliento empaña el vidrio: dentro, colgada de un pequeño gancho, hay una llave. El metal recoge la luz intermitente del techo y la devuelve en destellos breves, insistentes, igual que cuando la llamaba desde la puerta.
Prueba a abrir la vitrina. No cede. Un candado de números mantiene cerradas las dos hojas de cristal.

(text-colour:yellow)[Samantha:] —Así que eso era lo que brillaba…
]
(else:)[
La recepción sigue igual de vacía. La silla de Marta, apartada de la mesa; las carpetas, en el mismo desorden; el fluorescente, zumbando sobre el mostrador como un insecto atrapado.
Samantha mira hacia el pasillo por el que se marchó la enfermera y aguza el oído. Nada. Solo el silencio pesado del hall a su espalda.
Al fondo, tras el cristal de la vitrina, la llave sigue colgada de su gancho, brillando a ratos bajo la luz intermitente. Tan cerca. Y el candado, cerrado, esperándola.
]

[[Examinar el candado->Candado]]
[[Salir de la recepción->Hall]]

## Narración enriquecida
<!-- Lo rellena generacion-pasaje a partir de "Narración". Lo aprueba el autor. -->
(if: $estado's cap3's recepcion is "sin_visitar")[
Samantha rodea el mostrador despacio, como quien entra en un sitio prohibido. Nadie le sale al paso. Sus zapatillas apenas hacen ruido sobre las baldosas. La silla de Marta está vacía, apartada de la mesa.
Sobre el mostrador, el desorden que vio desde la puerta: carpetas apiladas sin criterio, hojas sueltas con los bordes doblados, un bolígrafo sin capuchón. Huele a papel viejo y a desinfectante. Un fluorescente parpadea encima de ella, con un zumbido que se le mete en los dientes.
Al fondo, contra la pared, hay una vitrina de cristal. Es ahí donde nace el destello. Samantha se acerca hasta que su aliento empaña el vidrio: dentro, colgada de un pequeño gancho, hay una llave. El metal recoge la luz intermitente del techo y la devuelve en destellos breves, insistentes, igual que cuando la llamaba desde la puerta.
Prueba a abrir la vitrina. No cede: las hojas solo tiemblan en el marco, con un roce de cristal contra cristal. Un candado de números mantiene cerradas las dos hojas de cristal.

(text-colour:yellow)[Samantha:] —Así que eso era lo que brillaba…
]
(else:)[
La recepción sigue igual de vacía. La silla de Marta, apartada de la mesa; las carpetas, en el mismo desorden; el fluorescente, zumbando sobre el mostrador como un insecto atrapado. El olor a papel viejo sigue ahí.
Samantha mira hacia el pasillo por el que se marchó la enfermera y aguza el oído. Nada. Solo el silencio pesado del hall a su espalda.
Al fondo, tras el cristal de la vitrina, la llave sigue colgada de su gancho, brillando a ratos bajo la luz intermitente. Tan cerca. Y el candado, cerrado, esperándola.
]

[[Examinar el candado->Candado]]
[[Salir de la recepción->Hall]]

## AÑADIDOS
<!-- Cada detalle sensorial nuevo de la narración enriquecida, uno por línea. "Ninguno" si no hay. -->
- Primera vez: «Sus zapatillas apenas hacen ruido sobre las baldosas» (sonido; zapatillas de SAM-08, baldosas de HOS-05).
- Primera vez: «las hojas solo tiemblan en el marco, con un roce de cristal contra cristal» (sonido y tacto; anticipa el tintineo de `vitrina-abierta`).
- Vueltas: «El olor a papel viejo sigue ahí» (olor; el mismo de la primera visita).

## DUDAS
<!-- Dudas de diseño abiertas (diseno-capitulos); generacion-pasaje añade las suyas, con 2-3 opciones. -->
Ninguna.
