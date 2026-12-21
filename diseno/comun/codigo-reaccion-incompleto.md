---
id: comun/codigo-reaccion-incompleto
capitulo: comun
estado: implementada
pasaje: _frag/codigo/reaccion/incompleto
aprobacion: 2026-12-21
tipo: fragmento
personajes: [cheshire]
lugares: []
lee_estado: [$codigo's intentos]
escribe_estado: [ninguno]
salidas: [ninguna (la salida la pone `Comprobación del código`)]
longitud: corta
---
<!--
Esqueleto de diseno-capitulos (T-168 con T-076, 2026-12-17). Pasaje: «_frag/codigo/reaccion/incompleto», en shared/comun/codigo_reacciones.twee (lo escribe implementacion). Decisiones: D4-31; T-076; D-32 del cap. 3.
Modelo: las otras cinco reacciones comunes (diseno/comun/codigo-reaccion-*.md). Hasta que exista, el cap. 4 mostraría «ERROR DE MONTAJE» con este resultado.
Siguiente paso: preparacion-pasaje («Narración», con texto del autor). Comprobar: python3 tools/comprobar_ficha.py <ficha.md>
-->
## Objetivo narrativo (una frase)
Cheshire recibe un código al que le faltan partes y se irrita; con cada fallo se enfada más, y desde el tercero dice dónde buscarlo.

## Hechos obligatorios (lista; la IA no puede quitar ni cambiar ninguno)
- Se ve cuando faltan piezas o el registro es más corto que cualquier versión publicada (`incompleto`, docs/CODIGO-ENCADENADO.md §2): por ejemplo, una palabra antigua del cap. 2 sola. La elige `Comprobación del código`.
- Cheshire nota que le dan menos de lo que pide y se queda esperando otro código. No deja pasar.
- Tres niveles según `$codigo's intentos`, con el mismo contador que las otras reacciones (D-32): 1, irritación leve; 2, más enfado; 3 o más, dice dónde está el código (lo que apareció escrito al final del capítulo anterior, tal cual), sin nombrar el soporte ni quién lo dio.
- Texto propio en cada nivel, distinto del de las otras reacciones (T-054).
- Variantes con `(if:)`/`(else-if:)`/`(else:)`, una macro por línea (reglas 3 y 7). Diálogo con el formato de estilo.md. Narración en presente.
- No tiene enlaces ni cambia estado.

## Detalles permitidos (opcional: si no se listan, solo detalles neutros)
- Anochecer, niebla sobre el agua, frío, humedad, hierba, el hospital a la espalda y las luces de la mansión en lo alto (borrador, «El exterior es una isla»).

## Prohibido
- Contar piezas o hablar de «eslabones», «posiciones» o «registro».
- Decir qué falta exactamente.

## Tono
Cheshire impaciente, de cara al lector (CHE-08).

## Variantes (opcional: texto que cambia según el estado; qué variable y qué cambia)
Nivel según `$codigo's intentos`.

## Narración
<!-- Propuesto por la IA (regla «Huecos», T-182) sobre la ficha y el modelo de las otras cinco reacciones comunes (diseno/comun/codigo-reaccion-*.md), y aceptado tal cual por el autor (2026-12-21, T-189). Ninguna parte es texto del autor: generacion-pasaje puede trabajarlo. «a tu altura» y «Te espero» hablan al lector (CHE-08), como la reacción `erroneo`.
Texto plano por niveles, con las macros del modelo: la implementación lo copia en shared/comun/codigo_reacciones.twee. -->
(if:$codigo's intentos <= 1)[Cheshire mira el código y frunce el ceño. Lo recorre con un dedo, de principio a fin, y se detiene antes de lo que esperaba, con el dedo en el aire.

(text-colour:purple)[Cheshire: ] —¿Ya está? ¿Eso es todo? —ladea la cabeza—. Se te ha quedado algo por el camino.

Da unos golpecitos en el suelo con la bota, esperando a que le des lo demás.]
(else-if:$codigo's intentos is 2)[Cheshire ni siquiera termina de mirarlo. Resopla y se cruza de brazos.

(text-colour:purple)[Cheshire: ] —Otra vez a medias. No me sirven los trozos, ¿sabes? O me lo das entero, o no me lo des.

La oscuridad se estrecha a su alrededor, impaciente, como un público que ya se aburre.]
(else:)[Cheshire suspira y se acuclilla, con los codos en las rodillas, para quedar a tu altura. Habla despacio, como quien se lo explica a un niño.

(text-colour:purple)[Cheshire: ] —Escúchame bien. Al final del camino que acabas de recorrer apareció algo escrito. Entero. No una parte: todo. Eso es lo que quiero. Cópialo tal cual, de principio a fin.

Se levanta sin apartar la vista.

(text-colour:purple)[Cheshire: ] —Te espero. Pero no eternamente.]

## Narración enriquecida
<!-- Lo rellena generacion-pasaje a partir de "Narración". Lo aprueba el autor. -->
(if:$codigo's intentos <= 1)[Cheshire mira el código y frunce el ceño. Lo recorre con un dedo, de principio a fin, y se detiene antes de lo que esperaba, con el dedo en el aire.

(text-colour:purple)[Cheshire: ] —¿Ya está? ¿Eso es todo? —ladea la cabeza—. Se te ha quedado algo por el camino.

Da unos golpecitos en el suelo con la bota, esperando a que le des lo demás. El golpeteo suena hueco en la oscuridad.]\
(else-if:$codigo's intentos is 2)[Cheshire ni siquiera termina de mirarlo. Resopla, y el sonido se apaga enseguida, como si la oscuridad se lo tragara. Luego se cruza de brazos.

(text-colour:purple)[Cheshire: ] —Otra vez a medias. No me sirven los trozos, ¿sabes? O me lo das entero, o no me lo des.

La oscuridad se estrecha a su alrededor, impaciente, como un público que ya se aburre.]\
(else:)[Cheshire suspira y se acuclilla, con los codos en las rodillas, para quedar a tu altura. Las botas crujen al doblarse. Habla despacio, como quien se lo explica a un niño.

(text-colour:purple)[Cheshire: ] —Escúchame bien. Al final del camino que acabas de recorrer apareció algo escrito. Entero. No una parte: todo. Eso es lo que quiero. Cópialo tal cual, de principio a fin.

Se levanta sin apartar la vista.

(text-colour:purple)[Cheshire: ] —Te espero. Pero no eternamente.]

## AÑADIDOS
<!-- Lo rellena generacion-pasaje. -->
- Nivel 1: «El golpeteo suena hueco en la oscuridad» (sonido; los golpecitos con la bota, ya en la narración).
- Nivel 2: «y el sonido se apaga enseguida, como si la oscuridad se lo tragara» (sonido; el resoplido, ya en la narración). «Luego» enlaza con «se cruza de brazos», que estaba en la misma frase.
- Nivel 3: «Las botas crujen al doblarse» (sonido; el gesto de acuclillarse, ya en la narración).

## DUDAS
<!-- Lo rellena generacion-pasaje. -->
Ninguna.
