---
id: cap3/hall/menu
capitulo: 3
estado: implementada
pasaje: _frag/cap3/hall/menu
aprobacion: 2026-12-13
tipo: fragmento
personajes: [samantha, cheshire]
lugares: [hospital]
lee_estado: [$estado's cap3 (puerta, aseos, escalera, consulta, cheshire_hall), $estado's inventario (Llave)]
escribe_estado: [en el enlace: $estado's cap3's cheshire_hall; afinidad +10]
salidas: [cap3/destinos, cap3/puerta-principal, cap3/salida-puerta, cap3/recepcion, cap3/aseos, cap3/cafeteria, cap3/biblioteca, cap3/escalera, cap3/consulta, cap3/patio, _frag/afinidad/cambiar]
longitud: corta
---
<!--
Esqueleto de diseno-capitulos (T-002, 2026-11-27). Pasaje: «_frag/cap3/hall/menu». Decisiones: D-06, D-07, D-08, D-12, D-26, D-35, D-37 (diseno/cap3/diseno.md).
Lo que sale de una variable de estado se nombra con su clave de D-34. Siguiente paso: preparacion-pasaje («Narración»).
Comprobar: python3 tools/comprobar_ficha.py <ficha.md>
-->
## Objetivo narrativo (una frase)
Menú único del hall: pinta los destinos disponibles con un bucle sobre `_datos/cap3/destinos`.

## Hechos obligatorios (lista; la IA no puede quitar ni cambiar ninguno)
- Lo muestran `Inicio` y `Hall` (D-35).
- Disponibilidad (tabla «Transiciones»): puerta principal siempre; recepción si la puerta ya se visitó y sin la llave (D-12); aseos hasta visitarlos; cafetería y biblioteca siempre (D-20, D-21); escalera hasta visitarla (D-07), y después «Salir al patio» (D-08); sala de consultas si `consulta` es abierta.
- Con `cheshire_hall` esperando: elegir la escalera suma afinidad +10 (D-26); elegir cualquier otro destino pone `cheshire_hall` a se_fue (D-07). Los dos cambios, dentro del enlace (regla 4).

## Detalles permitidos (opcional: si no se listan, solo detalles neutros)
-

## Prohibido
- Arrays de strings con enlaces (regla 6).
- Texto narrativo: solo enlaces.

## Tono
—

## Variantes (opcional: texto que cambia según el estado; qué variable y qué cambia)
Ninguna.

## Narración
<!-- Aprobado por el autor (T-060). Nota del autor para la ficha `hall` (T-060): al elegir otro destino con Cheshire esperando, el menú la hace irse sin texto; si se muestra («Al volver la vista, Cheshire ya no está»), va en `Hall` o en el destino, nunca aquí. -->
Sin texto propio: solo los enlaces de `_datos/cap3/destinos` (ficha `destinos`), en el orden de esa tabla, filtrados por la disponibilidad de los hechos obligatorios.

## Narración enriquecida
<!-- Lo rellena generacion-pasaje a partir de "Narración". Lo aprueba el autor. -->
Sin texto propio: solo los enlaces de `_datos/cap3/destinos` (ficha `destinos`), en el orden de esa tabla, filtrados por la disponibilidad de los hechos obligatorios.

## AÑADIDOS
<!-- Cada detalle sensorial nuevo de la narración enriquecida, uno por línea. "Ninguno" si no hay. -->
Ninguno.

## DUDAS
<!-- Dudas de diseño abiertas (diseno-capitulos); generacion-pasaje añade las suyas, con 2-3 opciones. -->
Ninguna.
