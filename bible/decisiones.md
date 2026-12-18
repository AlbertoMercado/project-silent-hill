# Decisiones que viajan entre capítulos (contrato de estado)

Qué transmite el código entre capítulos (M-04) y qué guarda cada pieza. Decidido por el autor el 2026-11-10 (T-026 y T-033) y cambiado el 2026-12-16 con P-003 (registro posicional; idea de partida de Jorge). El mecanismo está en `docs/CODIGO-ENCADENADO.md` y el espejo en código, en `shared/logic/codigo_datos.twee`. Las palabras las elige el autor (T-032: las del cap. 3 y las de afinidad, en inglés como las del cap. 2).

## Formato del código [CANON]

```
Para empezar el cap. 3:                PALABRA del cap. 2           (p. ej. KNIFE)
Para empezar el cap. 4 y siguientes:   PALABRA_REGISTRO_C_A         (p. ej. MARKS_KQBTHRWXPNZDM_2_WIND, orientativo)
```

- **PALABRA:** la del capítulo que acaba de terminar. Se «lee» como resumen de ese capítulo, y puede depender de todo lo que pasó en él (también de si se leyó un fragmento). **No transmite estado:** ningún capítulo saca datos de ella. Solo dice qué capítulo generó el código. Una PALABRA que no está en la tabla del capítulo anterior es un código erróneo.
- **REGISTRO:** una cadena en la que cada posición es siempre el mismo dato, de cualquier capítulo, terminada en un carácter de control. Reglas abajo.
- **C, cordura** al terminar el capítulo anterior, en número del 1 al 4 (M-05). *Porqué del número:* la cordura ya se ve en el HUD, así que no revela nada.
- **A, palabra del tramo de afinidad** (hostil, recelosa, cómplice o aliada; M-08). Son 4 palabras para todo el juego. Es una palabra y no un número porque la afinidad es oculta (D-27), y las palabras no deben dejar ver el orden de los tramos (nada de ENEMIGA o AMIGA).
- **Cada capítulo sustituye el código entero:** escribe su PALABRA, el registro actualizado, y su C y su A. Del cap. 2 al 3 solo viaja la palabra del cap. 2 (M-08, D-03).

### Reglas del registro [CANON]

1. **Solo crece.** Un dato nuevo es una posición nueva al final, justo antes del carácter de control. Las posiciones nunca se reordenan ni se reutilizan, aunque un dato deje de leerse.
   - **Congelación:** en cuanto se publica un capítulo, el registro de los anteriores queda congelado. Una versión nueva de un capítulo que ya tiene otro publicado detrás puede corregir su texto, pero no añadir posiciones.
2. **Dos clases de posición:**
   - **hecho**, que nace en un capítulo y no cambia;
   - **estado**, que los capítulos posteriores actualizan (la Verdad, el cuchillo, el dibujo).
3. **El estado se guarda tal cual, no interpretado:** cada posición copia una clave del estado del capítulo, o la combinación mínima de dos claves que dependen una de otra. Ningún dato está dos veces.
4. **Carácter de control:** el último carácter del registro se calcula con los demás y con C y A. Si no cuadra, el código es erróneo. Cheshire solo puede decir que el registro no cuadra, no qué letra falla.
5. **Longitud y versiones:** la longitud del registro, comprobada con el control, dice qué versión del capítulo anterior lo generó (por la regla 1, dos versiones nunca tienen la misma). Cada capítulo guarda las longitudes publicadas del anterior:
   - igual a la versión actual: válido;
   - igual a una versión anterior publicada: código antiguo, y las posiciones que le faltan valen `desconocido`;
   - otra longitud menor: incompleto (solo se reintenta);
   - mayor: sobrante.
6. **Registrar de más:** al publicar un capítulo, su registro guarda todo lo que pueda importar después, aunque hoy no lo lea nadie, también lo que llegó de capítulos anteriores. Lo que no guarda lo dice por escrito, con su motivo. *Porqué (autor):* un dato que no se guardó en un capítulo publicado no se recupera nunca.
7. **Dónde va cada decisión** (lo clasifica cada `diseno.md`):
   - si solo la usa su capítulo, no viaja;
   - si la puede leer un capítulo posterior, va al registro;
   - si ya está dentro de la afinidad o la cordura, se guarda igualmente si se quiere conocer el hecho (regla de lectura 2).
8. **Lo que no puede dejar ver:**
   - la Verdad (M-11): su posición usa una tabla barajada, sin orden alfabético ni numérico;
   - la afinidad: solo viaja en A (D-27).
9. **Forma de los caracteres** (la concreta arquitectura):
   - mayúsculas, un carácter por posición, sin espacios, «_» ni «-»;
   - sin vocales ni Y, para que no forme palabras que se lean como mensaje;
   - sin caracteres que se confundan al copiar (I, L, 1, O, 0…);
   - una prueba rechaza secuencias desafortunadas (por ejemplo, KYS o KMS);
   - el código sigue cumpliendo M-04 «Cómo aparece dentro de la ficción».
10. **Las vistas previas no cuentan:** los códigos con la cadena que mostraron las vistas previas del cap. 3 no se aceptan; nunca fueron producción.

*Historia:* del 2026-11-09 al 2026-12-16 el código fue una **cadena** de una palabra por capítulo (`P2_P3_…_C_A`), cada una con las decisiones de su capítulo, y la Verdad era la suma de los `fragmentos` de cada palabra. Se dejó porque cada capítulo tenía que aceptar y saber leer todo el pasado (782 códigos al entrar en el cap. 4), un mismo dato podía estar en varias palabras («manda el último eslabón») y añadir un dato obligaba a inventar palabras. *Descartado (P-003):* una sola palabra de resumen y ranuras de palabras por tema.

## Reglas de lectura [CANON]

1. **Verdad** = posición 1 del registro, acotada a 0-6 (M-11). Los finales con la Verdad exigen los 6 (P-11, P-002). *Porqué:* los fragmentos se leen en orden fijo, así que saber cuántos se han leído dice cuáles.
2. **Afinidad.** Al empezar el cap. 3 se calcula desde 50 con el cuchillo y la actitud de Cheshire del cap. 2 (M-08). Desde el cap. 4 sale **solo de A** (25, 40, 60 o 75). Lo que el registro guarda y ya cuenta en la afinidad o la cordura (por ejemplo, la salida del cap. 3 o el deportista, D-26) **no vuelve a moverlas**: ya está dentro del tramo y del número.
3. **Cordura.** Al empezar el cap. 3 sale de la herida del cap. 2 (D-03). Desde el cap. 4, de C.
4. **La PALABRA no transmite estado; manda el registro.** Si la PALABRA y el registro parecen contradecirse (por ejemplo, un código escrito a mano), el dato sale del registro. Las copias mal hechas las detecta el carácter de control. Un código inventado a propósito se acepta (`docs/CODIGO-ENCADENADO.md` §9).
5. **`desconocido`** es el valor de un dato que el código no transmite:
   - **dentro del registro:** tiene su propio carácter. Hoy solo lo producen las dimensiones del cap. 2 cuando el cap. 3 empezó con la palabra antigua UNKNOWN (D-02);
   - **en las posiciones que faltan** a un código antiguo (regla del registro 5).

   Cuenta 0 en la afinidad, y una herida desconocida deja la cordura en 4 (D-03: solo baja si se sabe que llegó herida). Se copia en su posición en cada capítulo, y quien la lea tiene que prever ese caso con un valor neutro. *Porqué:* no se inventan decisiones que el jugador no tomó, y solo afecta a los códigos antiguos.

## Eslabón del cap. 2 [CANON]

Es la entrada al cap. 3, que copia sus cuatro dimensiones al registro (posiciones 4-7). Lo escribe el `Final` del cap. 2: una palabra por cada combinación alcanzable de `encuentro` × `herida` × `cuchillo` × `cheshire`, 19 en total, todas con sus valores reales (T-023, contadas con los recorridos). No todas las combinaciones de la tabla se pueden dar: por ejemplo, tras ver a la mujer no hay encuentro con Cheshire. La tabla del código tiene además UNKNOWN, un código antiguo válido sin estado (D-02) que ningún recorrido genera. Compatibilidad con los códigos antiguos y lista de combinaciones: `docs/CODIGO-ENCADENADO.md` §6.

| dimensión | valores | dónde se usa |
|---|---|---|
| encuentro | no, si (ha visto a la mujer de la planta 3) | cap. 3: escaleras, puerta principal y patio (atisbos de la mujer); registro, posición 4 |
| herida | no, si (arañazo en la cara) | cap. 3: aseos y cordura inicial (D-03); registro, posición 5 |
| cuchillo | sin_ofrecer, rechazado, aceptado, utilizado, entregado | cap. 3: inventario, aseos, cicatriz (D-15) y afinidad inicial; registro, posición 6 |
| cheshire (actitud en la planta 1) | sin_encuentro, ignorada, enfadada (aceptó el plan y se arrepintió), plan | cap. 3: Cheshire tras la escalera y afinidad inicial; registro, posición 7 |
| fragmentos | 0 | Verdad |

Afinidad inicial del cap. 3 (M-08), en valores netos: cuchillo aceptado o utilizado +5, rechazado −5, entregado −5 (sustituye al +5 de aceptarlo), sin ofrecer 0; Cheshire con plan +10, ignorada −5, enfadada −10, sin encuentro 0; `desconocido` 0. Usar el cuchillo contra la mujer no suma aparte. Resultado: entre 35 y 65.

## PALABRA y registro del cap. 3 [CANON]

El cap. 3 es el primero que escribe el código nuevo (P-003). Su PALABRA y su registro salen del estado al terminar el capítulo (`diseno/cap3/diseno.md`, D-34).

**Registro del cap. 3** (posiciones en este orden; las 13 y 14, por decisión del autor el 2026-12-16 en T-157, por la regla «registrar de más»; la 15, el mismo día en T-163, porque la necesita el cap. 4):

| Pos. | Dato | Clase | Valores | De dónde sale |
|---|---|---|---|---|
| 1 | Verdad (fragmentos leídos en total) | estado | 0-6 (en el cap. 3, 0 o 1: 1 si leyó el expediente **completo**, M-11) | `$estado's verdad` |
| 2 | Cuchillo | estado | nunca, guardado, usado, perdido | `cuchillo` del cap. 3 |
| 3 | Dibujo felino (JUS-01) | estado | no, si (el cap. 4 añade dado y negado) | inventario |
| 4 | La mujer de la planta 3 en el cap. 2 | hecho | no, si, desconocido | `encuentro` del cap. 2 |
| 5 | Herida en la cara en el cap. 2 | hecho | no, si, desconocido | `herida` del cap. 2 |
| 6 | Cuchillo en el cap. 2 | hecho | sin_ofrecer, rechazado, aceptado, utilizado, entregado, desconocido | `cuchillo` del cap. 2 |
| 7 | Cheshire en la planta 1 del cap. 2 | hecho | sin_encuentro, ignorada, enfadada, plan, desconocido | `cheshire` del cap. 2 |
| 8 | Salida del cap. 3 | hecho | puerta, patio | clave `salida` (nueva, T-157) |
| 9 | Valerie y el acertijo | hecho | sin_encontrar (no la vio), encontrado (la vio), preguntado (además preguntó a Cheshire) | `acertijo` (a la pelirroja solo se la ve en `Biblioteca Pasillos`) |
| 10 | Derek | hecho | sin_ayudar, levantado, sandwich | `deportista`. Si no llegó al patio lo dice la posición 8 |
| 11 | Justin | hecho | sin_visitar (no lo vio), visitada (lo vio), cola (además le pagó el sándwich) | `cafeteria` y `cola` |
| 12 | Expedientes del escritorio | hecho | sin_leer, leidos | clave `expedientes` (nueva, T-157) |
| 13 | Cheshire tras la escalera, al empezar | hecho | no (no la esperaba: no hubo plan en el cap. 2), se_fue (eligió otra cosa), esperando (fue a la escalera con ella) | `cheshire_hall` |
| 14 | Encerrada en la 207 | hecho | sin_explorar, explorada (acabó encerrada) | `habitacion_207` |
| 15 | Escalera: Cheshire le enseñó la puerta del patio | hecho | sin_visitar, visitada, desconocido (código de la versión de 14 posiciones) | `escalera` |
| — | carácter de control | — | — | regla del registro 4 |

- **Escalera (posición 15):** al visitarla, Cheshire le enseña la puerta del patio (`diseno/cap3/diseno.md`, D-08 y D-09). La lee el cap. 4: a quien salió por la puerta principal, Cheshire solo lo espera en la valla rota si le enseñó el patio (borrador de los caps. 4-7).
  - **Versiones:** el registro de 14 posiciones (longitud 15 con el control) se generó antes de T-163 y se acepta como versión antigua (regla del registro 5). En esos códigos la escalera vale `desconocido`; su lectura neutra la fija el diseño del cap. 4.
- **Cuchillo (posición 2):** estado al **terminar** el cap. 3.
  - **nunca:** no lo tenía al empezar el capítulo.
  - **guardado:** lo tiene y no lo ha usado contra Marta.
  - **usado:** hirió a Marta y lo conserva.
  - **perdido:** hirió a Marta y luego Marta se lo quitó (D-13). Exige haber leído el expediente (D-12, D-17).
- **Lo usan:** el inventario (M-12) y las heridas reflejadas en el antebrazo (M-15, SAM-13); el detalle del cap. 2 (posición 6), la cicatriz de D-15.
- *Porqué del cuchillo con 4 valores:* la herida a Marta deja marca permanente en Samantha (M-15). Con «perdido» la herida ya está implícita, y sin cuchillo no pudo herirla. Unirlo al cuchillo evita una dimensión aparte llena de combinaciones imposibles.
- *Porqué «nunca» aunque se deduzca del cap. 2:* la posición describe el estado al terminar el capítulo y se lee sola; el detalle del cap. 2 está en la posición 6.
- **Combinaciones imposibles entre posiciones** (Derek con el sándwich exige que Justin se lo pagara; «perdido» exige Verdad 1): no se validan una a una. El control detecta la copia equivocada, y un código inventado se acepta (regla de lectura 4).

**PALABRA del cap. 3:** una por cada combinación alcanzable de Verdad, cuchillo y dibujo. Es la tabla de T-032, sin valor de lectura (regla de lectura 4). El autor las mantiene (2026-12-16, T-157).

*Palabras* (T-032; espejo en `_datos/codigo/cap3` y `tests/combinaciones/capitulo-3.json`):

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

**Lo que el cap. 3 no guarda, y por qué** (regla del registro 6):
- **el expediente leído a medias:** no tiene efecto; el siguiente soporte vuelve a mostrar el fragmento 1 (M-11, V-6);
- **los encuentros con Marta, el esquive y los encierros:** su efecto está en la cordura (C) y en el cuchillo (usado, perdido). Que hiriera a Marta lo dice el cuchillo;
- **`cheshire_207`** (cómo trató a Cheshire en la 207): su efecto está en la afinidad y la cordura, y ningún capítulo previsto lo lee. Cheshire en el hall, el encierro en la 207 y la escalera sí se guardan (posiciones 13, 14 y 15);
- **el susto y los aseos:** van dentro de la cordura;
- **el sándwich, el acertijo como objeto y la llave:** no cruzan (D-23, M-12).

## PALABRA y registro del cap. 4 [CANON]

Sale del estado al terminar el cap. 4 (`diseno/cap4/diseno.md`, D4-32 y D4-33; aprobado por el autor el 2026-12-17). Implantado en `shared/logic/codigo_datos.twee` (T-180).

**Registro del cap. 4:** actualiza las posiciones de estado, copia las demás tal cual y añade cinco hechos al final (20 posiciones y el control):

| Pos. | Dato | Clase | Valores | De dónde sale |
|---|---|---|---|---|
| 1 | Verdad | estado | 0-6 (al salir del cap. 4, 0-2) | `$estado's verdad` |
| 2 | Cuchillo | estado | nunca, guardado, usado, perdido (el cap. 4 no lo cambia) | se copia |
| 3 | Dibujo felino | estado | no, si, **dado**, **negado** (valores nuevos del cap. 4) | `c4's dibujo`: lo lleva (del cap. 3 o encontrado en la valla) → si; nunca lo tuvo → no; se lo dio a Cheshire → dado; se lo negó → negado |
| 4-15 | Los hechos de los caps. 2 y 3 | hecho | los suyos (la escalera, posición 15, también `desconocido`, que llega de un código de la versión de 14 posiciones del cap. 3) | se copian |
| 16 | Cheshire en la valla rota | hecho | sin_encuentro, inicio (empezó con ella), llegada (la encontró allí) | `c4's valla` |
| 17 | Discusión en el campo abierto | hecho | no, si | `c4's discusion` |
| 18 | Charlas con Cheshire | hecho | 0, 1, 2, 3 | `c4's charlas` |
| 19 | Mirador (vio que no hay adónde ir) | hecho | sin_visitar, visitado | `c4's mirador` |
| 20 | La sombra al salir | hecho | no_salio (entró a la primera), a_tiempo (cuenta atrás sin ataque), ataque_cheshire, persecucion | `c4's sombra` |
| — | carácter de control | — | — | regla del registro 4 |

- **Dibujo dado o negado:** si Cheshire acompaña lo dice el dibujo (dado), así que no hay posición aparte para eso (regla del registro 3).

**PALABRA del cap. 4:** una por combinación de dibujo al salir × si hubo ataque de la sombra (sí: ataque_cheshire o persecucion). **No depende de la Verdad**, para que la palabra no deje ver lo que el registro esconde (M-11; aviso C5 de P-003). Las elige el rol con el visto bueno del autor (2026-12-17: «las que sean»).

| dibujo | sin ataque | con ataque |
|---|---|---|
| no | ISLAND | CHASE |
| si | POCKET | CLUTCH |
| dado | EMBRACE | CLAWS |
| negado | REFUSAL | ALONE |

**Lo que el cap. 4 no guarda, y por qué** (regla del registro 6): las pullitas, las visitas y el lago (están en la afinidad o en la cordura); los pasos de la cuenta atrás (solo el resultado, posición 20); la lectura a medias (el siguiente soporte vuelve a mostrar el mismo fragmento, M-11).

## Piezas de estado: C y A (desde el cap. 4) [CANON]

| pieza | valores | lectura |
|---|---|---|
| C, cordura | 1, 2, 3, 4 | cordura inicial del capítulo (M-05) |
| A, afinidad | RAIN (hostil), FOG (recelosa), WIND (cómplice), SNOW (aliada) (T-032) | RAIN → 25, FOG → 40, WIND → 60, SNOW → 75 (M-08). Tramos: hostil ≤ 25 < recelosa ≤ 50 < cómplice < 75 ≤ aliada |

*Porqué del tiempo atmosférico:* son palabras sin orden ni valencia, así que no delatan el tramo (D-27).

## Estado dentro de un capítulo (no viaja en el código)

| dato | valores | nace | se usa |
|---|---|---|---|
| cordura | 1-4 (Tranquila, Incómoda, Nerviosa, Pánico); por debajo de 1, Game Over (M-05, M-10) | cap. 3 | HUD, Game Over; cruza en C |
| afinidad | 0-100 (M-08) | se calcula al empezar el cap. 3 | trato de Cheshire, finales (M-09); cruza en A |
| verdad | fragmentos leídos completos, 0-6 (M-11); 6 = Verdad completa | cap. 3 en adelante | documentos de verdad, finales; cruza en la posición 1 del registro |
| verdad admitida | sí, no | la última sesión con Hartmann, solo con verdad = 6 (M-09) | con «sí», confrontación y finales con la Verdad; con «no», finales sin la Verdad. No cruza: nace y se usa en el capítulo final |
