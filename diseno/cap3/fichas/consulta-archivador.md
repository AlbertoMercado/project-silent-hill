---
id: cap3/consulta/archivador
capitulo: 3
estado: implementada
pasaje: Consulta Archivador
aprobacion: 2026-12-13
tipo: escena
personajes: [samantha]
lugares: [hospital]
lee_estado: [$estado's verdad (lector)]
escribe_estado: [$lectura (lector, en el enlace)]
salidas: [_frag/verdad/enlace_abrir, cap3/expediente, cap3/consulta/escritorio, cap3/hall]
longitud: corta
---
<!--
Esqueleto de diseno-capitulos (T-002, 2026-11-27). Pasaje: «Consulta Archivador». Decisiones: V-1, V-5, D-44 (diseno/cap3/diseno.md).
Lo que sale de una variable de estado se nombra con su clave de D-34. Siguiente paso: preparacion-pasaje («Narración»).
Comprobar: python3 tools/comprobar_ficha.py <ficha.md>
-->
## Objetivo narrativo (una frase)
En el archivador, Samantha encuentra un expediente con su nombre.

## Hechos obligatorios (lista; la IA no puede quitar ni cambiar ninguno)
- Samantha recorre con los dedos diferentes expedientes hasta que se paraliza al encontrar uno con su nombre (esquema).
- Un enlace abre la lectura con el lector común (`_frag/verdad/enlace_abrir`, D-44); en el cap. 3 es siempre el fragmento 1 (V-1).
- Puede no leerlo: revisar el escritorio (va a `Consulta Escritorio`) o volver al hall (va a `Hall`, sin vuelta de sala). Decidido por el autor (2026-12-05, T-060), como en `Consulta Escritorio` (T-084); antes: volver a `Sala de Consulta`.

## Detalles permitidos (opcional: si no se listan, solo detalles neutros)
- Base: «Archivador» del `.twee`, sin nada que adelante el contenido.

## Prohibido
- Adelantar SAM-07, HAR-07 o MAR-06: solo los cuenta el fragmento 1 (V-5, M-11): tampoco aquí, antes de abrirlo

## Tono
Parálisis, miedo a saber.

## Variantes (opcional: texto que cambia según el estado; qué variable y qué cambia)
- Primera visita al pasaje frente a visitas siguientes (volver tras no leerlo, o tras cerrar el expediente a medias). Se distingue por el número de visitas al propio pasaje (`visits` de Harlowe 3.3.9), sin clave de D-34. Decidido por el autor (2026-12-05, T-060); pendiente de recoger en el diseño (T-087).

## Narración
<!-- Texto del autor (T-060): caso 1, base «Archivador» del .twee, en presente, con «está», «son» y «el cajón entreabierto» (como en `consulta`); caso 2, borrador desde el caso 1, aprobado por el autor tal cual (2026-12-05). Enlaces decididos por el autor el mismo día (D1 a, D3 «Leer expediente»).
Texto plano por casos: la implementación lo traduce a Harlowe. En el cap. 3 el lector siempre abre el fragmento 1 (V-1). -->
**Caso 1. Primera visita**

Samantha se coloca frente al archivador.
El cajón entreabierto parece una boca a medio abrir, rebosante de carpetas apiladas con nombres que apenas reconoce.
Recorre con sus dedos los lomos ásperos, uno tras otro. El roce del cartón y el sonido seco del papel son lo único que rompe el silencio de la sala.
Entonces se detiene.
Sus ojos se abren de golpe.
El aire se vuelve más denso.
Allí está.
Un nombre escrito con letra inclinada, firme, inconfundible:
*Samantha.*
El temblor comienza en sus dedos y se extiende por sus muñecas.
Toca la carpeta con la yema de los dedos, como si quemara. La retira al instante.
Vuelve a posar la mano.
Su respiración se acelera.
El expediente está justo ahí. Esperando.
Apenas un movimiento, y podría abrirlo.
Pero algo en su interior se resiste.
Como si una voz susurrara en la oscuridad de su mente: *"No lo leas… no querrás saber…"*
Samantha traga saliva.
Mira hacia la puerta, aún entreabierta.
El doctor Hartmann puede regresar en cualquier momento.

**Caso 2. Visitas siguientes (no lo leyó, o lo cerró a medias)**

Samantha vuelve a colocarse frente al archivador.
Esta vez no necesita buscar. Sus dedos van directos a la carpeta, sin rozar las demás, como si ya conocieran el camino.
Ahí sigue. El mismo nombre, con la misma letra inclinada, firme, inconfundible:
*Samantha.*
Posa la mano sobre la cubierta. El cartón está frío y, aun así, le parece que quema.
El temblor vuelve a sus dedos.
Nada ha cambiado desde la última vez. Ni la carpeta, ni el nudo que se le cierra en el estómago.
Apenas un movimiento, y podría abrirlo.
La misma voz vuelve a susurrar en la oscuridad de su mente: *"No lo leas… no querrás saber…"*
Samantha traga saliva.
Mira hacia la puerta, aún entreabierta.
El doctor Hartmann puede regresar en cualquier momento.

**Enlaces (los dos casos)**
- «Leer expediente»: abre la lectura con el lector común (`_frag/verdad/enlace_abrir`, fragmento 1) y va a `Expediente`.
- «Revisar el escritorio»: va a `Consulta Escritorio`.
- «Volver al hall»: va a `Hall` (sale físicamente de la sala; no marca vuelta de sala, D-06).

## Narración enriquecida
<!-- Lo rellena generacion-pasaje a partir de "Narración". Lo aprueba el autor. -->
**Caso 1. Primera visita**

Samantha se coloca frente al archivador. Huele a cartón y a polvo.
El cajón entreabierto parece una boca a medio abrir, rebosante de carpetas apiladas con nombres que apenas reconoce.
Recorre con sus dedos los lomos ásperos, uno tras otro. El roce del cartón y el sonido seco del papel son lo único que rompe el silencio de la sala.
Entonces se detiene.
Sus ojos se abren de golpe.
El aire se vuelve más denso.
Allí está.
Un nombre escrito con letra inclinada, firme, inconfundible:
*Samantha.*
El temblor comienza en sus dedos y se extiende por sus muñecas.
Toca la carpeta con la yema de los dedos, como si quemara. La retira al instante.
Vuelve a posar la mano.
Su respiración se acelera.
El expediente está justo ahí. Esperando.
Apenas un movimiento, y podría abrirlo.
Pero algo en su interior se resiste.
Como si una voz susurrara en la oscuridad de su mente: *“No lo leas… no querrás saber…”*
Samantha traga saliva.
Mira hacia la puerta, aún entreabierta.
El doctor Hartmann puede regresar en cualquier momento.

**Caso 2. Visitas siguientes (no lo leyó, o lo cerró a medias)**

Samantha vuelve a colocarse frente al archivador. El mismo olor a cartón y a polvo.
Esta vez no necesita buscar. Sus dedos van directos a la carpeta, sin rozar las demás, como si ya conocieran el camino.
Ahí sigue. El mismo nombre, con la misma letra inclinada, firme, inconfundible:
*Samantha.*
Posa la mano sobre la cubierta. El cartón está frío y, aun así, le parece que quema.
El temblor vuelve a sus dedos.
Nada ha cambiado desde la última vez. Ni la carpeta, ni el nudo que se le cierra en el estómago.
Apenas un movimiento, y podría abrirlo.
La misma voz vuelve a susurrar en la oscuridad de su mente: *“No lo leas… no querrás saber…”*
Samantha traga saliva.
Mira hacia la puerta, aún entreabierta.
El doctor Hartmann puede regresar en cualquier momento.

**Enlaces (los dos casos)**
- «Leer expediente»: abre la lectura con el lector común (`_frag/verdad/enlace_abrir`, fragmento 1) y va a `Expediente`.
- «Revisar el escritorio»: va a `Consulta Escritorio`.
- «Volver al hall»: va a `Hall` (sale físicamente de la sala; no marca vuelta de sala, D-06).

## AÑADIDOS
<!-- Cada detalle sensorial nuevo de la narración enriquecida, uno por línea. "Ninguno" si no hay. -->
- Caso 1: «Huele a cartón y a polvo» (olor).
- Caso 2: «El mismo olor a cartón y a polvo» (olor; el mismo del caso 1).

## DUDAS
<!-- Dudas de diseño abiertas (diseno-capitulos); generacion-pasaje añade las suyas, con 2-3 opciones. -->
- Comillas rectas en la voz que susurra (`*"No lo leas… no querrás saber…"*`, casos 1 y 2; AVISO de `revisar_texto.py`). Opciones: a) dejarlas; b) comillas tipográficas, `*“No lo leas… no querrás saber…”*`, como decidió el autor para los rótulos de `inicio` (2026-12-10); c) quitarlas y dejar solo la cursiva. **Resuelta por el autor (2026-12-10): b**, aplicada en la narración enriquecida.
