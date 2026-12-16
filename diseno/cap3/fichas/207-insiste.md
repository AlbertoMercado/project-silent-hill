---
id: cap3/207/insiste
capitulo: 3
estado: implementada
pasaje: _frag/cap3/207/insiste
aprobacion: 2026-12-13
tipo: fragmento
personajes: [samantha, cheshire]
lugares: [hab207]
lee_estado: []
escribe_estado: []
salidas: []
longitud: corta
---
<!--
Esqueleto de diseno-capitulos (T-088, 2026-12-09). Pasaje: «_frag/cap3/207/insiste». Decisiones: D-40 (diseno/cap3/diseno.md).
Lo que sale de una variable de estado se nombra con su clave de D-34. Siguiente paso: preparacion-pasaje («Narración»: el texto ya está redactado y aprobado en el caso 2 de `207-cama`; T-091).
Comprobar: python3 tools/comprobar_ficha.py <ficha.md>
-->
## Objetivo narrativo (una frase)
Cheshire vuelve a llamar a la puerta de la 207 e insiste en que no se va a ir.

## Hechos obligatorios (lista; la IA no puede quitar ni cambiar ninguno)
- Lo muestran `207 Cama`, `207 Escritorio` y `207 Baño` al final, cuando `habitacion_207` es explorada (Samantha ya miró otra subescena); con sin_explorar muestran la primera llamada, «¿Estás ahí?» (D-40).
- Es un solo texto común a las tres subescenas (regla 7; decidido por el autor, 2026-12-05, T-060; T-088).
- Cheshire sigue al otro lado de la puerta: no la abre (la abre en `207 Cheshire` o en `207 Ignorar`).

## Detalles permitidos (opcional: si no se listan, solo detalles neutros)
- CHE-06.

## Prohibido
- Mostrar o insinuar un marcador de afinidad: es oculta (D-27, M-08); solo se nota en el trato de Cheshire (CHE-11)
- Nada que dependa de la subescena desde la que se muestra: es común a las tres.

## Tono
Insistencia juguetona.

## Variantes (opcional: texto que cambia según el estado; qué variable y qué cambia)
Ninguna.

## Narración
<!-- Texto del autor: el caso 2 de `207-cama` tal cual, aprobado por el autor (2026-12-05; T-088, T-091). Lo muestran `207 Cama`, `207 Escritorio` y `207 Baño` cuando `habitacion_207` es explorada.
Texto plano: la implementación lo traduce a Harlowe. -->
Unos golpecitos vuelven a sonar en la puerta. Rítmicos, pacientes, como quien tamborilea con los dedos mientras espera.

(text-colour:purple)[Cheshire: ] —¿Sigues ahí? —canturrea Cheshire al otro lado—. Que no me pienso ir, ¿eh?

## Narración enriquecida
<!-- Lo rellena generacion-pasaje a partir de "Narración". Lo aprueba el autor. -->
Unos golpecitos vuelven a sonar en la puerta. Rítmicos, pacientes, como quien tamborilea con los dedos mientras espera. El metal los devuelve amortiguados.

(text-colour:purple)[Cheshire: ] —¿Sigues ahí? —canturrea Cheshire al otro lado—. Que no me pienso ir, ¿eh?

## AÑADIDOS
<!-- Cada detalle sensorial nuevo de la narración enriquecida, uno por línea. "Ninguno" si no hay. -->
- «El metal los devuelve amortiguados» (sonido; puerta de metal, L207-01).

## DUDAS
<!-- Dudas de diseño abiertas (diseno-capitulos); generacion-pasaje añade las suyas, con 2-3 opciones. -->
Ninguna.
