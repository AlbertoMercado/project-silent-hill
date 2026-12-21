---
id: cap4/caminos/mirador
capitulo: 4
estado: implementada
pasaje: _datos/cap4/caminos/mirador
aprobacion: 2026-12-21
tipo: datos
personajes: [samantha]
lugares: [exterior]
lee_estado: []
escribe_estado: []
salidas: []
longitud: corta
---
<!--
Esqueleto de diseno-capitulos (T-168, 2026-12-17). Pasaje: «_datos/cap4/caminos/mirador». Decisiones: D4-03, D4-07, D4-09 (diseno/cap4/diseno.md).
Lo que sale de una variable de estado se nombra con su clave de D4-29 (c4 = $estado's cap4). Lugar: exterior (bible/lugares/exterior.md, T-178).
Siguiente paso: preparacion-pasaje («Narración», con texto del autor). Comprobar: python3 tools/comprobar_ficha.py <ficha.md>
-->
## Objetivo narrativo (una frase)
Tabla de los caminos que salen de Mirador.

## Hechos obligatorios (lista; la IA no puede quitar ni cambiar ninguno)
- Etiquetas `biblioteca datos`. Solo datos (regla 6): una fila por camino con «texto» (el del enlace), «pasaje» (destino, literal) y «sube» (cierto si acerca a la mansión).
- Caminos: Fachada (sube), Campo Abierto (baja), Papeles (ladera abajo, hacia «algo blanco entre los arbustos»).
- «sube»: sube: Fachada. Es lo que usa la persecución (D4-27).
- El texto de cada enlace da la pista: los que suben dicen que suben o que van hacia las luces (D4-09).

## Detalles permitidos (opcional: si no se listan, solo detalles neutros)
- Anochecer, niebla sobre el agua, frío, humedad, hierba, el hospital a la espalda y las luces de la mansión en lo alto (borrador, «El exterior es una isla»).

## Prohibido
- Texto narrativo fuera de los textos de los enlaces.
- Caminos que no están en el mapa (D4-03).

## Tono
Textos de enlace cortos, de movimiento.

## Variantes (opcional: texto que cambia según el estado; qué variable y qué cambia)
Ninguna.

## Narración
<!-- Textos de enlace propuestos por la IA (regla «Huecos», T-182) y aceptados por el autor (2026-12-20). D4-09: los que acercan dicen «subir» o «hacia las luces».
Una fila por camino: texto del enlace → pasaje (sube). La implementación lo traduce a la tabla de datos. -->
«Subir hacia las luces de la mansión» → Fachada (sube: sí)
«Bajar al campo abierto» → Campo Abierto (sube: no)
«Bajar por la ladera, entre los arbustos» → Papeles (sube: no)

## Narración enriquecida
<!-- Lo rellena generacion-pasaje a partir de "Narración". Lo aprueba el autor. -->
| sube | texto | pasaje |
|---|---|---|
| (sube: sí) | Subir hacia las luces de la mansión | Fachada |
| (sube: no) | Bajar al campo abierto | Campo Abierto |
| (sube: no) | Bajar por la ladera, entre los arbustos | Papeles |

## AÑADIDOS
<!-- Lo rellena generacion-pasaje. -->
Ninguno.

## DUDAS
<!-- Lo rellena generacion-pasaje. -->
Ninguna.
