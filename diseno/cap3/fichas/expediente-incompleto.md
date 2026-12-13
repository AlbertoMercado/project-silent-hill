---
id: cap3/expediente/incompleto
capitulo: 3
estado: implementada
pasaje: Expediente Incompleto
aprobacion: 2026-12-13
tipo: escena
personajes: [samantha]
lugares: [hospital]
lee_estado: []
escribe_estado: [$lectura (lector, en el enlace)]
salidas: [_frag/verdad/enlace_abrir, cap3/expediente, cap3/consulta/escritorio, cap3/hall]
longitud: corta
---
<!--
Esqueleto de diseno-capitulos (T-002, 2026-11-27). Pasaje: «Expediente Incompleto». Decisiones: V-2, V-5, D-44 (diseno/cap3/diseno.md).
Lo que sale de una variable de estado se nombra con su clave de D-34. Siguiente paso: preparacion-pasaje («Narración»).
Comprobar: python3 tools/comprobar_ficha.py <ficha.md>
-->
## Objetivo narrativo (una frase)
Samantha cierra el expediente sin terminarlo.

## Hechos obligatorios (lista; la IA no puede quitar ni cambiar ninguno)
- Samantha cierra el expediente antes de llegar al final (V-2).
- No cambia nada: ni Verdad, ni consulta, ni Marta, ni afinidad (V-3).
- Puede volver a abrirlo, desde la página 1 (`_frag/verdad/enlace_abrir`, D-44), o dejarlo: revisar el escritorio (va a `Consulta Escritorio`) o volver al hall (va a `Hall`, sin vuelta de sala). Decidido por el autor (2026-12-05, T-060), como en `Consulta Archivador` (T-084); antes: volver a `Sala de Consulta`.

## Detalles permitidos (opcional: si no se listan, solo detalles neutros)
- Base: «Expediente Incompleto» del `.twee`.

## Prohibido
- Adelantar SAM-07, HAR-07 o MAR-06: solo los cuenta el fragmento 1 (V-5, M-11): no resume las páginas no leídas

## Tono
Huida de lo que no quiere leer.

## Variantes (opcional: texto que cambia según el estado; qué variable y qué cambia)
Ninguna.

## Narración
<!-- Texto del autor (T-060): base, «Expediente Incompleto» del .twee, en presente («no es ella», «puede entrar», «Tiene que moverse») y con «le atraviesa la sien». Decidido por el autor (2026-12-05): se queda «la verdad escrita»; se mantiene el cajón cerrado aunque se ofrezca reabrir; un solo texto para todas las veces que lo cierre a medias.
Texto plano: la implementación lo traduce a Harlowe. Mismo texto en todas las visitas (la ficha no tiene variantes). -->
La respiración de Samantha se vuelve agitada, como si hubiera corrido. Sus dedos tiemblan todavía sobre la carpeta cuando, de pronto, la cierra de golpe y la devuelve al cajón abierto del archivador.
No entiende nada de lo que acaba de leer. Cada palabra del expediente le resulta ajena, como si hablara de otra persona que no es ella.
Intenta forzar un recuerdo, cualquier cosa que le confirme que aquellas páginas hablan de ella.
Una punzada le atraviesa la sien, tan aguda que tiene que llevarse la mano a la cabeza. El dolor le nubla la vista, como si su mente misma rechazara el contacto con la verdad escrita.
Un ruido en el pasillo la saca de su ensimismamiento. Pasos. Voces lejanas.
El pánico la devuelve al presente.
Cierra con torpeza el cajón, respira hondo y mira hacia la puerta entreabierta de la consulta. En cualquier momento alguien puede entrar.
Tiene que moverse. Rápido.

**Enlaces**
- «Leer expediente»: vuelve a abrir la lectura desde la página 1 con el lector común (`_frag/verdad/enlace_abrir`, fragmento 1) y va a `Expediente`.
- «Revisar el escritorio»: va a `Consulta Escritorio`.
- «Volver al hall»: va a `Hall` (sale físicamente de la sala; no marca vuelta de sala, D-06).

## Narración enriquecida
<!-- Lo rellena generacion-pasaje a partir de "Narración". Lo aprueba el autor. -->
La respiración de Samantha se vuelve agitada, como si hubiera corrido. Sus dedos tiemblan todavía sobre la carpeta cuando, de pronto, la cierra de golpe y la devuelve al cajón abierto del archivador. El chasquido del cartón resuena en la sala.
No entiende nada de lo que acaba de leer. Cada palabra del expediente le resulta ajena, como si hablara de otra persona que no es ella.
Intenta forzar un recuerdo, cualquier cosa que le confirme que aquellas páginas hablan de ella.
Una punzada le atraviesa la sien, tan aguda que tiene que llevarse la mano a la cabeza. El dolor le nubla la vista, como si su mente misma rechazara el contacto con la verdad escrita.
Un ruido en el pasillo la saca de su ensimismamiento. Pasos. Voces lejanas.
El pánico la devuelve al presente.
Cierra con torpeza el cajón, que chirría al deslizarse, respira hondo y mira hacia la puerta entreabierta de la consulta. En cualquier momento alguien puede entrar.
Tiene que moverse. Rápido.

**Enlaces**
- «Leer expediente»: vuelve a abrir la lectura desde la página 1 con el lector común (`_frag/verdad/enlace_abrir`, fragmento 1) y va a `Expediente`.
- «Revisar el escritorio»: va a `Consulta Escritorio`.
- «Volver al hall»: va a `Hall` (sale físicamente de la sala; no marca vuelta de sala, D-06).

## AÑADIDOS
<!-- Cada detalle sensorial nuevo de la narración enriquecida, uno por línea. "Ninguno" si no hay. -->
- «El chasquido del cartón resuena en la sala» (sonido, al cerrar la carpeta).
- «que chirría al deslizarse» (sonido del cajón).

## DUDAS
<!-- Dudas de diseño abiertas (diseno-capitulos); generacion-pasaje añade las suyas, con 2-3 opciones. -->
Ninguna.
