# Decisiones que viajan entre capítulos (contrato de estado)

Qué codifica cada eslabón del código encadenado (M-04). Decidido por el autor el 2026-11-10 (T-026 y T-033). El mecanismo está en `docs/CODIGO-ENCADENADO.md` y el espejo en código, en `shared/logic/codigo_datos.twee`. Las palabras las eligió el autor el 2026-12-02 (T-032), en inglés como las del cap. 2.

## Formato y orden de los eslabones [CANON]

```
Para empezar el cap. 3:   P2
Para empezar el cap. 4:   P2_P3_C_A
Para empezar el cap. N:   P2_P3_…_P(N−1)_C_A
```

- **Pn, palabra del capítulo n.** Lleva solo las decisiones de ese capítulo, más `fragmentos`, que son los fragmentos de la Verdad leídos completos **en ese capítulo** (M-11). No cambia nunca: cada capítulo añade la suya detrás de las anteriores.
- **C, cordura** al terminar el capítulo anterior, en número del 1 al 4 (M-05). Es el único eslabón que puede ser solo un número. *Porqué:* la cordura ya se ve en el HUD, así que el número no revela nada.
- **A, palabra del tramo de afinidad** (hostil, recelosa, cómplice o aliada; M-08). Son 4 palabras para todo el juego. Es una palabra y no un número porque la afinidad es oculta (D-27), y las palabras no deben dejar ver el orden de los tramos (nada de ENEMIGA o AMIGA).
- **C y A se sustituyen en cada capítulo.** El capítulo que termina quita las dos del final y pone las suyas. Del cap. 2 al 3 no hay C ni A: del cap. 2 no viaja estado (M-08, D-03).

## Reglas de lectura [CANON]

1. **Verdad** = suma de `fragmentos` de todas las palabras de capítulo, acotada al número total de fragmentos (6, M-11). Los finales con la Verdad exigen los 6 (P-11, P-002). *Porqué:* los fragmentos se leen en orden fijo, así que saber cuántos se han leído dice cuáles.
2. **Afinidad.** Al empezar el cap. 3 se calcula desde 50 con el cuchillo y la actitud de Cheshire del cap. 2 (M-08). Desde el cap. 4 sale **solo de A** (25, 40, 60 o 75). Las decisiones de los eslabones anteriores **no se vuelven a contar**, porque ya están dentro del tramo.
3. **Cordura.** Al empezar el cap. 3 sale de la herida del cap. 2 (D-03). Desde el cap. 4, de C.
4. **Si dos eslabones se contradicen** (por ejemplo, un código escrito a mano), **manda el último que transmite el dato.** No hay suma de control (`docs/CODIGO-ENCADENADO.md` §9).
5. **`desconocido`** es el valor de una dimensión que el código no transmite. Hoy solo lo transmite la palabra antigua UNKNOWN, en todas sus dimensiones (D-02). Las 19 palabras que genera el `Final` del cap. 2 llevan siempre valores reales. Cuenta 0 en la afinidad, y una herida desconocida deja la cordura en 4 (D-03: solo baja si se sabe que llegó herida). Se arrastra por toda la cadena: cada capítulo que lea una dimensión del cap. 2 tiene que prever ese caso. *Porqué:* no se inventan decisiones que el jugador no tomó, y solo afecta a los códigos antiguos.

## Eslabón del cap. 2 [CANON]

Lo escribe el `Final` del cap. 2: una palabra por cada combinación alcanzable de `encuentro` × `herida` × `cuchillo` × `cheshire`, 19 en total, todas con sus valores reales (T-023, contadas con los recorridos). No todas las combinaciones de la tabla se pueden dar: por ejemplo, tras ver a la mujer no hay encuentro con Cheshire. La tabla del código tiene además UNKNOWN, un código antiguo válido sin estado (D-02) que ningún recorrido genera. Compatibilidad con los códigos antiguos y lista de combinaciones: `docs/CODIGO-ENCADENADO.md` §6.

| dimensión | valores | dónde se usa |
|---|---|---|
| encuentro | no, si (ha visto a la mujer de la planta 3) | cap. 3: escaleras, puerta principal y patio (atisbos de la mujer) |
| herida | no, si (arañazo en la cara) | cap. 3: aseos y cordura inicial (D-03) |
| cuchillo | sin_ofrecer, rechazado, aceptado, utilizado, entregado | cap. 3: inventario, aseos, cicatriz (D-15) y afinidad inicial |
| cheshire (actitud en la planta 1) | sin_encuentro, ignorada, enfadada (aceptó el plan y se arrepintió), plan | cap. 3: Cheshire tras la escalera y afinidad inicial |
| fragmentos | 0 | Verdad |

Afinidad inicial del cap. 3 (M-08), en valores netos: cuchillo aceptado o utilizado +5, rechazado −5, entregado −5 (sustituye al +5 de aceptarlo), sin ofrecer 0; Cheshire con plan +10, ignorada −5, enfadada −10, sin encuentro 0; `desconocido` 0. Usar el cuchillo contra la mujer no suma aparte. Resultado: entre 35 y 65.

## Eslabón del cap. 3 [CANON]

| dimensión | valores | qué significa | dónde se usa |
|---|---|---|---|
| fragmentos | 0, 1 | 1 si leyó el expediente **completo** (fragmento 1, M-11) | Verdad |
| cuchillo | nunca, guardado, usado, perdido | estado al **terminar** el cap. 3. **nunca:** no lo tenía al empezar el capítulo. **guardado:** lo tiene y no lo ha usado contra Marta. **usado:** hirió a Marta y lo conserva. **perdido:** hirió a Marta y luego Marta se lo quitó (D-13) | inventario (M-12) y heridas reflejadas en el antebrazo (M-15, SAM-13) |
| dibujo | si, no | dibujo de Cheshire con rasgos felinos (JUS-01) | cap. 4 (D-22) |

- **Combinaciones:** 2 × 4 × 2 = 16. Si Marta solo puede enfrentarse a Samantha dos veces (al salir de la recepción y al leer el expediente, D-12 y D-17), «perdido» exige haber leído el expediente: quedan **14** combinaciones alcanzables, que hay que confirmar con el grafo. Una palabra por combinación alcanzable.

**Palabras del cap. 3** (T-032; espejo en `_datos/codigo/cap3` y `tests/combinaciones/capitulo-3.json`):

| fragmentos | cuchillo | dibujo | palabra |
|---|---|---|---|
| 0 | nunca | no | UNARMED |
| 0 | nunca | si | SKETCH |
| 0 | guardado | no | RESTRAINT |
| 0 | guardado | si | KEEPSAKE |
| 0 | usado | no | RED-HANDED |
| 0 | usado | si | STAINED |
| 1 | nunca | no | PAST |
| 1 | nunca | si | PORTRAIT |
| 1 | guardado | no | SILENCE |
| 1 | guardado | si | SOUVENIRS |
| 1 | usado | no | DEFENSE |
| 1 | usado | si | MARKS |
| 1 | perdido | no | DISARMED |
| 1 | perdido | si | TRADE |

0 con «perdido» no se alcanza (sin palabra).

- *Porqué del cuchillo con 4 valores:* la herida a Marta deja marca permanente en Samantha (M-15). Con «perdido» la herida ya está implícita, y sin cuchillo no pudo herirla. Unirlo al cuchillo evita una dimensión aparte llena de combinaciones imposibles.
- *Porqué «nunca» aunque se deduzca del cap. 2:* el eslabón describe el estado al terminar el capítulo y se lee solo (regla 4).

**No entran en el eslabón del cap. 3:**
- **mujer:** en el cap. 3 no hay ninguna decisión sobre ella; sus atisbos dependen de `encuentro` del cap. 2.
- **salida (puerta o patio):** ya cuenta en la afinidad (D-26). Si un capítulo futuro la necesita, se añade con `desconocido` para las palabras anteriores.
- **sándwich, acertijo y llave:** no cruzan (D-23, M-12).
- **encierros, susto y aseos:** van dentro de la cordura.
- **deportista y Cheshire en la 207 o en el patio:** van dentro de la afinidad.

## Eslabones de estado (desde el cap. 4) [CANON]

| eslabón | valores | lectura |
|---|---|---|
| C, cordura | 1, 2, 3, 4 | cordura inicial del capítulo (M-05) |
| A, afinidad | RAIN (hostil), FOG (recelosa), WIND (cómplice), SNOW (aliada) (T-032) | RAIN → 25, FOG → 40, WIND → 60, SNOW → 75 (M-08). Tramos: hostil ≤ 25 < recelosa ≤ 50 < cómplice < 75 ≤ aliada |

*Porqué del tiempo atmosférico:* son palabras sin orden ni valencia, así que no delatan el tramo (D-27).

## Estado dentro de un capítulo (no es un eslabón)

| dato | valores | nace | se usa |
|---|---|---|---|
| cordura | 1-4 (Tranquila, Incómoda, Nerviosa, Pánico); por debajo de 1, Game Over (M-05, M-10) | cap. 3 | HUD, Game Over; cruza en C |
| afinidad | 0-100 (M-08) | se calcula al empezar el cap. 3 | trato de Cheshire, finales (M-09); cruza en A |
| verdad | fragmentos leídos completos, 0-6 (M-11); 6 = Verdad completa | cap. 3 en adelante | documentos de verdad, finales; cruza en `fragmentos` de cada palabra |
| verdad admitida | sí, no | la última sesión con Hartmann, solo con verdad = 6 (M-09) | con «sí», confrontación y finales con la Verdad; con «no», finales sin la Verdad. No cruza: nace y se usa en el capítulo final |
