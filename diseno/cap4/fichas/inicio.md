---
id: cap4/inicio
capitulo: 4
estado: implementada
pasaje: Inicio
aprobacion: 2026-12-21
tipo: escena
personajes: [samantha, cheshire]
lugares: [exterior]
lee_estado: [$estado's registro (salida_cap3)]
escribe_estado: [c4 e inventario (guarda, con _frag/cap4/estado_inicial); afinidad +5 si salió por el patio (guarda)]
salidas: [Campo Abierto, Valla Rota, Fuera de Blackwood]
longitud: media
---
<!--
Esqueleto de diseno-capitulos (T-168, 2026-12-17). Pasaje: «Inicio». Decisiones: D4-04, D4-06, D4-10 (diseno/cap4/diseno.md).
Lo que sale de una variable de estado se nombra con su clave de D4-29 (c4 = $estado's cap4). Lugar: exterior (bible/lugares/exterior.md, T-178).
Siguiente paso: preparacion-pasaje («Narración», con texto del autor). Comprobar: python3 tools/comprobar_ficha.py <ficha.md>
-->
## Objetivo narrativo (una frase)
Samantha está fuera de Blackwood por primera vez, al anochecer y con niebla, en el sitio por el que salió.

## Hechos obligatorios (lista; la IA no puede quitar ni cambiar ninguno)
- Etiqueta `primera-escena`. Solo se ve una vez; con guarda de primera vez muestra `_frag/cap4/estado_inicial`.
- **Salió por la puerta** (`salida_cap3` puerta): Samantha ante la puerta principal de Blackwood, por fuera; el hospital a la espalda; el anochecer y la niebla.
- **Salió por el patio** (`salida_cap3` patio): en la valla rota, Cheshire junto a ella respira hondo y le dice, sonriendo, que ahora solo hay que seguir adelante; se va corriendo entre risas y la deja sola. Afinidad **+5** (guarda de primera vez).
- Termina con los caminos de la ubicación de partida (`_datos/cap4/caminos/fuera` o `/valla` y `_frag/cap4/caminos`).
- Las pistas del camino (D4-09): dónde quedan las luces de la mansión; los enlaces que acercan «suben».

## Detalles permitidos (opcional: si no se listan, solo detalles neutros)
- Anochecer, niebla sobre el agua, frío, humedad, hierba, el hospital a la espalda y las luces de la mansión en lo alto (borrador, «El exterior es una isla»).

## Prohibido
- Explicar qué es el exterior, por qué el hospital está en una isla o qué son Cheshire y la mujer (M-07, MUJ-04, CHE-10).
- Números de cordura o de afinidad en el texto (D-27).
- Que Cheshire diga adónde va o qué busca.

## Tono
Alivio frágil de estar fuera, que se enfría con la niebla.

## Variantes (opcional: texto que cambia según el estado; qué variable y qué cambia)
`salida_cap3`: puerta o patio (dos textos de llegada).

## Narración
<!-- Texto del autor (2026-12-18), pulido con él en preparacion-pasaje: ortografía, formato de diálogo (EST-02) y, aceptado por el autor, el anochecer en los dos casos, las luces de la mansión «en lo alto» (D4-09) y la despedida de Cheshire del esquema (respira hondo, «ahora solo hay que seguir adelante», se va entre risas). Lugar: EXT-01 a EXT-04 (bible/lugares/exterior.md). Continuidad con el cap. 3 («Salida Patio»: Cheshire ya no está en los arbustos; «Te dije que había un modo de salir»).
Los caminos no van en el texto: salen de _datos/cap4/caminos/fuera o /valla (el sendero que rodea el edificio y el que sube la colina).
Texto plano por casos: la implementación lo traduce a Harlowe. -->
**Caso 1. Salió por la puerta (`salida_cap3` es puerta)**
La puerta se cierra a la espalda de Samantha. El exterior la recibe con una brisa fría que la obliga, por un momento, a abrazarse para buscar algo de calor. Está anocheciendo, y una niebla espesa lo cubre todo. Echa un último vistazo a la puerta. No tiene intención de volver, así que mira hacia delante, lista para continuar. Ante ella se abren dos senderos: uno parece rodear la fachada del hospital y el otro se pierde entre enormes arbustos, colina arriba. A lo lejos, en lo alto de la colina, unas luces tratan de llamar su atención entre la niebla. Samantha mira a su alrededor. No reconoce el paisaje, así que suspira.

(text-colour:yellow)[Samantha:] —Tiene que haber alguna forma de ubicarme…

**Caso 2. Salió por el patio (`salida_cap3` es patio)**
Samantha hace un último esfuerzo para pasar por el pequeño hueco de la valla que le había señalado Cheshire. Se encoge como puede para que los alambres sueltos no le arañen la piel. Cuando lo consigue y está fuera, se pone de pie, aunque tiene que apoyarse un momento en las rodillas para tomar aire. A su lado, Cheshire da saltos y palmadas.

(text-colour:purple)[Cheshire: ] —¡Te dije que podrías salir! —ríe, con el pecho henchido de orgullo.

Samantha mira a su alrededor. La brisa la envuelve y la obliga a abrazarse para buscar algo de calor. Está anocheciendo, y una niebla espesa lo cubre todo. Ve algunos caminos: uno rodea el edificio y otro parece perderse entre arbustos y árboles, colina arriba.

(text-colour:yellow)[Samantha:] —¿Y ahora qué?

Cheshire la mira por un momento. Luego se lleva teatralmente una mano sobre los ojos, como si tratara de vislumbrar algo a través de la niebla, y señala hacia la colina, donde unas luces asoman en lo alto. Después respira hondo y sonríe.

(text-colour:purple)[Cheshire: ] —Ahora solo hay que seguir adelante.

Antes de que Samantha pueda decir nada, Cheshire sale corriendo entre risas mientras le hace gestos para que la siga, y se pierde rápidamente entre los árboles.

## Narración enriquecida
<!-- Lo rellena generacion-pasaje a partir de "Narración". Lo aprueba el autor. -->
**Al empezar (guarda de primera vez)**
`_frag/cap4/estado_inicial`.
**Caso 1. Salió por la puerta (`salida_cap3` es puerta)**
La puerta se cierra a la espalda de Samantha con un golpe sordo. El exterior la recibe con una brisa fría que la obliga, por un momento, a abrazarse para buscar algo de calor. Huele a hierba mojada y a tierra, a nada que recuerde al desinfectante.
Está anocheciendo, y una niebla espesa lo cubre todo. Echa un último vistazo a la puerta. No tiene intención de volver, así que mira hacia delante, lista para continuar.
Ante ella se abren dos senderos: uno parece rodear la fachada del hospital y el otro se pierde entre enormes arbustos, colina arriba. A lo lejos, en lo alto de la colina, unas luces tratan de llamar su atención entre la niebla. Samantha mira a su alrededor. No reconoce el paisaje, así que suspira.

(text-colour:yellow)[Samantha:] —Tiene que haber alguna forma de ubicarme…

**Caso 2. Salió por el patio (`salida_cap3` es patio)**
Samantha hace un último esfuerzo para pasar por el pequeño hueco de la valla que le había señalado Cheshire. Se encoge como puede para que los alambres sueltos no le arañen la piel. Uno le roza el hombro, frío. Cuando lo consigue y está fuera, se pone de pie, aunque tiene que apoyarse un momento en las rodillas para tomar aire. La hierba está húmeda bajo sus pies. A su lado, Cheshire da saltos y palmadas.

(text-colour:purple)[Cheshire: ] —¡Te dije que podrías salir! —ríe, con el pecho henchido de orgullo.

Samantha mira a su alrededor. La brisa la envuelve y la obliga a abrazarse para buscar algo de calor. Huele a hierba mojada y a tierra. Está anocheciendo, y una niebla espesa lo cubre todo. Ve algunos caminos: uno rodea el edificio y otro parece perderse entre arbustos y árboles, colina arriba.

(text-colour:yellow)[Samantha:] —¿Y ahora qué?

Cheshire la mira por un momento. Luego se lleva teatralmente una mano sobre los ojos, como si tratara de vislumbrar algo a través de la niebla, y señala hacia la colina, donde unas luces asoman en lo alto. Después respira hondo y sonríe.

(text-colour:purple)[Cheshire: ] —Ahora solo hay que seguir adelante.

Antes de que Samantha pueda decir nada, Cheshire sale corriendo entre risas mientras le hace gestos para que la siga, y se pierde rápidamente entre los árboles.
**Al final**
`_frag/cap4/caminos` con la tabla de partida.

## AÑADIDOS
<!-- Lo rellena generacion-pasaje. -->
- «con un golpe sordo», al cerrarse la puerta (sonido).
- «Huele a hierba mojada y a tierra, a nada que recuerde al desinfectante» (caso 1) y «Huele a hierba mojada y a tierra» (caso 2) (olor; el desinfectante es el olor recurrente del hospital, `bible/estilo.md`).
- «Uno le roza el hombro, frío», en los alambres de la valla (tacto, temperatura).
- «La hierba está húmeda bajo sus pies» (tacto; hierba y humedad, detalles permitidos).

## DUDAS
<!-- Lo rellena generacion-pasaje. -->
Ninguna.
