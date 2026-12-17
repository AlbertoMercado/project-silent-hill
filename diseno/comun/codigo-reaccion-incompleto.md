---
id: comun/codigo-reaccion-incompleto
capitulo: comun
estado: esqueleto
pasaje:
aprobacion:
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
<!-- Texto del autor. La IA no lo inventa. Lo rellena preparacion-pasaje. -->

## Narración enriquecida
<!-- Lo rellena generacion-pasaje a partir de "Narración". Lo aprueba el autor. -->

## AÑADIDOS
<!-- Lo rellena generacion-pasaje. -->

## DUDAS
<!-- Lo rellena generacion-pasaje. -->
