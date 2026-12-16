---
id: cap3/escalera/plan
capitulo: 3
estado: implementada
pasaje: _frag/cap3/escalera/plan
aprobacion: 2026-12-13
tipo: fragmento
personajes: [samantha, cheshire]
lugares: [hospital]
lee_estado: []
escribe_estado: []
salidas: []
longitud: media
---
<!--
Esqueleto de diseno-capitulos (T-002, 2026-11-27). Pasaje: «_frag/cap3/escalera/plan». Decisiones: D-07, D-09, D-42 (diseno/cap3/diseno.md).
Lo que sale de una variable de estado se nombra con su clave de D-34. Siguiente paso: preparacion-pasaje («Narración»).
Comprobar: python3 tools/comprobar_ficha.py <ficha.md>
-->
## Objetivo narrativo (una frase)
Cheshire, que esperaba tras la escalera, habla con Samantha del plan de distracción que falló en el capítulo 2.

## Hechos obligatorios (lista; la IA no puede quitar ni cambiar ninguno)
- Solo con `cheshire_hall` esperando: Samantha llega desde Inicio (D-07).
- Un pequeño diálogo con Cheshire sobre el plan fallido del cap. 2 (esquema; CHE-07).

## Detalles permitidos (opcional: si no se listan, solo detalles neutros)
- Base: «Cheshire Escaleras» del `.twee`.
- CHE-06.

## Prohibido
- Mostrar o insinuar un marcador de afinidad: es oculta (D-27, M-08); solo se nota en el trato de Cheshire (CHE-11)
- Que Cheshire explique qué es (CHE-10).

## Tono
Complicidad irónica.

## Variantes (opcional: texto que cambia según el estado; qué variable y qué cambia)
Ninguna.

## Narración
<!-- Texto del autor (T-060): base, «Cheshire Escaleras» del .twee hasta que Samantha asiente, en presente; lo que sigue (la puerta del patio) va en `_frag/cap3/escalera/patio` (D-09). Añadidos de CHE-06: el canturreo, «¿Y quién sabe?» y el balanceo. Aprobado por el autor (2026-12-03).
Texto plano: la implementación lo traduce a Harlowe. -->
Samantha se acerca a la escalera con paso inseguro. Entre los barrotes de la barandilla, una silueta la observa. Cheshire.
La chica gótica asoma medio rostro desde su escondite, con los ojos brillándole de picardía, y le hace señas con la mano para que se acerque más.

(text-colour:purple)[Cheshire: ] —Espero que ese peñazo de doctor no te haya dado mucho la lata —dice, en un susurro que suena a canturreo—. Es una pena que el plan no saliera bien…

Samantha suspira y baja la mirada un instante.

(text-colour:yellow)[Samantha:] —No fue culpa tuya. Esa enfermera… ¿por qué me tendrá tanta manía?

Cheshire pone los ojos en blanco y sale un poco más de su escondite.

(text-colour:purple)[Cheshire: ] —¿Y quién sabe? Olvídate de esa amargada. —Se balancea sobre los talones, como si no pudiera estarse quieta—. Tengo otra idea. Si aún quieres salir de aquí, claro.

Samantha entrecierra los ojos, dudando. Pero al final asiente.

## Narración enriquecida
<!-- Lo rellena generacion-pasaje a partir de "Narración". Lo aprueba el autor. -->
Samantha se acerca a la escalera con paso inseguro. El aire, junto a los peldaños, huele a polvo. Entre los barrotes de la barandilla, una silueta la observa. Cheshire.
La chica gótica asoma medio rostro desde su escondite, con los ojos brillándole de picardía, y le hace señas con la mano para que se acerque más.

(text-colour:purple)[Cheshire: ] —Espero que ese peñazo de doctor no te haya dado mucho la lata —dice, en un susurro que suena a canturreo—. Es una pena que el plan no saliera bien…

Samantha suspira y baja la mirada un instante.

(text-colour:yellow)[Samantha:] —No fue culpa tuya. Esa enfermera… ¿por qué me tendrá tanta manía?

Cheshire pone los ojos en blanco y sale un poco más de su escondite. Sobre ellas, un fluorescente parpadea.

(text-colour:purple)[Cheshire: ] —¿Y quién sabe? Olvídate de esa amargada. —Se balancea sobre los talones, como si no pudiera estarse quieta—. Tengo otra idea. Si aún quieres salir de aquí, claro.

Samantha entrecierra los ojos, dudando. Pero al final asiente.

## AÑADIDOS
<!-- Cada detalle sensorial nuevo de la narración enriquecida, uno por línea. "Ninguno" si no hay. -->
- «El aire, junto a los peldaños, huele a polvo» (olor; olor recurrente de `bible/estilo.md`).
- «Sobre ellas, un fluorescente parpadea» (luz; HOS-05).

## DUDAS
<!-- Dudas de diseño abiertas (diseno-capitulos); generacion-pasaje añade las suyas, con 2-3 opciones. -->
Ninguna.
