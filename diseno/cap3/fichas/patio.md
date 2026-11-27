---
id: cap3/patio
capitulo: 3
estado: esqueleto
pasaje:
aprobacion:
tipo: escena
personajes: [samantha, cheshire, derek]
lugares: [hospital]
lee_estado: []
escribe_estado: [en los enlaces: afinidad −10 o +10]
salidas: [cap3/patio/deportista, cap3/patio/cheshire, _frag/afinidad/cambiar]
longitud: media
---
<!--
Esqueleto de diseno-capitulos (T-002, 2026-11-27). Pasaje: «Patio». Decisiones: D-26, D-43; HOS-04, M-14 (diseno/cap3/diseno.md).
Lo que sale de una variable de estado se nombra con su clave de D-34. Siguiente paso: preparacion-pasaje («Narración»).
Comprobar: python3 tools/comprobar_ficha.py <ficha.md>
-->
## Objetivo narrativo (una frase)
Samantha sale al patio, sin vuelta atrás, y ve caer a un chico que corre.

## Hechos obligatorios (lista; la IA no puede quitar ni cambiar ninguno)
- Al salir al patio, todas las demás opciones quedan deshabilitadas: no se vuelve a entrar (esquema, D-43).
- Pacientes con ropa de hospital caminan cabizbajos, como seres sin alma; personal de enfermería acompaña o atiende a pacientes (esquema, HOS-04, M-14).
- Un chico corre alrededor del patio; Cheshire, escondida en unos arbustos, le hace señas para que se acerque (esquema).
- Antes de que Samantha se mueva, el chico tropieza y cae (esquema, DER-01).
- Opciones: ir a ayudar al chico (afinidad −10) o ir con Cheshire (afinidad +10), en el enlace (D-26).

## Detalles permitidos (opcional: si no se listan, solo detalles neutros)
- HOS-04: patio de cemento entre muros altos, bancos de hierro, batas largas, trajes azul claro; se ven las ventanas de la planta 3.

## Prohibido
- Nombrar a Justin, Valerie o Derek: ningún nombre aparece en el cap. 3 (JUS-02, VAL-04, DER-03)
- Mostrar o insinuar un marcador de afinidad: es oculta (D-27, M-08); solo se nota en el trato de Cheshire (CHE-11)

## Tono
Aire libre que no alivia; gente vacía.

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

