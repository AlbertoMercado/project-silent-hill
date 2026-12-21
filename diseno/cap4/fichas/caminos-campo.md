---
id: cap4/caminos/campo
capitulo: 4
estado: implementada
pasaje: _datos/cap4/caminos/campo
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
Esqueleto de diseno-capitulos (T-168, 2026-12-17). Pasaje: «_datos/cap4/caminos/campo». Decisiones: D4-03, D4-07, D4-09 (diseno/cap4/diseno.md).
Lo que sale de una variable de estado se nombra con su clave de D4-29 (c4 = $estado's cap4). Lugar: exterior (bible/lugares/exterior.md, T-178).
Siguiente paso: preparacion-pasaje («Narración», con texto del autor). Comprobar: python3 tools/comprobar_ficha.py <ficha.md>
-->
## Objetivo narrativo (una frase)
Tabla de los caminos que salen de Campo Abierto.

## Hechos obligatorios (lista; la IA no puede quitar ni cambiar ninguno)
- Etiquetas `biblioteca datos`. Solo datos (regla 6): una fila por camino con «texto» (el del enlace), «pasaje» (destino, literal) y «sube» (cierto si acerca a la mansión).
- Caminos: Fuera de Blackwood y Valla Rota (bajan hacia el hospital), Mirador (sube), Lago (sube: desde el lago se llega a la mansión sin volver al campo; autor, D4-27).
- «sube»: sube: Mirador y Lago. Es lo que usa la persecución (D4-27).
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
<!-- Textos de enlace propuestos por la IA (regla «Huecos», T-182) y aceptados por el autor (2026-12-20). D4-09: los que acercan dicen «subir» o «hacia las luces». Hacia Valla Rota, «el muro del hospital»: quien salió por la puerta puede no saber que hay una valla. El del lago dice «hacia las luces» aunque primero baje al agua (DUDA-6).
Una fila por camino: texto del enlace → pasaje (sube). La implementación lo traduce a la tabla de datos. -->
«Subir por la pendiente» → Mirador (sube: sí)
«Seguir el sendero del agua, hacia las luces» → Lago (sube: sí)
«Volver hacia la puerta del hospital» → Fuera de Blackwood (sube: no)
«Bajar hacia el muro del hospital» → Valla Rota (sube: no)

## Narración enriquecida
<!-- Lo rellena generacion-pasaje a partir de "Narración". Lo aprueba el autor. -->
| sube | texto | pasaje |
|---|---|---|
| (sube: sí) | Subir por la pendiente | Mirador |
| (sube: sí) | Seguir el sendero del agua, hacia las luces | Lago |
| (sube: no) | Volver hacia la puerta del hospital | Fuera de Blackwood |
| (sube: no) | Bajar hacia el muro del hospital | Valla Rota |

## AÑADIDOS
<!-- Lo rellena generacion-pasaje. -->
Ninguno.

## DUDAS
<!-- Lo rellena generacion-pasaje. -->
Ninguna.
