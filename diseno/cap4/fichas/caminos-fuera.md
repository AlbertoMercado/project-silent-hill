---
id: cap4/caminos/fuera
capitulo: 4
estado: implementada
pasaje: _datos/cap4/caminos/fuera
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
Esqueleto de diseno-capitulos (T-168, 2026-12-17). Pasaje: «_datos/cap4/caminos/fuera». Decisiones: D4-03, D4-07, D4-09 (diseno/cap4/diseno.md).
Lo que sale de una variable de estado se nombra con su clave de D4-29 (c4 = $estado's cap4). Lugar: exterior (bible/lugares/exterior.md, T-178).
Siguiente paso: preparacion-pasaje («Narración», con texto del autor). Comprobar: python3 tools/comprobar_ficha.py <ficha.md>
-->
## Objetivo narrativo (una frase)
Tabla de los caminos que salen de Fuera de Blackwood.

## Hechos obligatorios (lista; la IA no puede quitar ni cambiar ninguno)
- Etiquetas `biblioteca datos`. Solo datos (regla 6): una fila por camino con «texto» (el del enlace), «pasaje» (destino, literal) y «sube» (cierto si acerca a la mansión).
- Caminos: Campo Abierto (sube la colina, alejándose del hospital), Valla Rota (rodear el edificio).
- «sube»: sube Campo Abierto (distancia menor, D4-27; corregido con el autor, 2026-12-20). Es lo que usa la persecución.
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
<!-- Textos de enlace propuestos por la IA (regla «Huecos», T-182) y aceptados por el autor (2026-12-20). D4-09: los que acercan dicen «subir» o «hacia las luces». «sube» de Campo Abierto corregido por el autor (2026-12-20): el campo está más cerca de la mansión (D4-27, D4-03) y en «Inicio» el sendero va «colina arriba».
Una fila por camino: texto del enlace → pasaje (sube). La implementación lo traduce a la tabla de datos. -->
«Subir por el sendero entre los arbustos» → Campo Abierto (sube: sí)
«Rodear el edificio, junto al muro» → Valla Rota (sube: no)

## Narración enriquecida
<!-- Lo rellena generacion-pasaje a partir de "Narración". Lo aprueba el autor. -->
| sube | texto | pasaje |
|---|---|---|
| (sube: sí) | Subir por el sendero entre los arbustos | Campo Abierto |
| (sube: no) | Rodear el edificio, junto al muro | Valla Rota |

## AÑADIDOS
<!-- Lo rellena generacion-pasaje. -->
Ninguno.

## DUDAS
<!-- Lo rellena generacion-pasaje. -->
Ninguna.
