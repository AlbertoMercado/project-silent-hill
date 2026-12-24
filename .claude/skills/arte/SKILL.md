---
name: arte
description: Sesiones de arte de Project Silent Hill con el rol `arte`. Monta prompts de imagen para Gemini con la guía de arte (`diseno/arte/`), revisa cada resultado contra las fichas visuales y el canon, propone una edición cada vez, guarda la imagen aprobada en `Concept Art/` sin pisar nada, le pone el título si es un póster y la apunta en `diseno/arte/registro.md`. Úsala cuando la sesión abra con «Rol: arte», cuando el autor quiera una imagen, una escena, un póster, una hoja de personaje o un prompt para Gemini, cuando traiga una imagen generada para revisar o aprobar, o escriba /arte.
---

# Sesión de arte

La IA **no genera imágenes**. Monta el prompt; el autor lo pega en Gemini con las referencias adjuntas y trae el resultado a la conversación; la IA lo revisa y propone el siguiente paso. Así hasta que el autor aprueba. Entonces la IA la guarda y la registra.

Rol: `arte` (`prompts/roles/arte.md`). Escribe solo en `diseno/arte/` y `Concept Art/`. Los scripts de `tools/` los **usa**; si fallan, pendiente para `arquitectura`. Un hecho que falta en el canon, pendiente para `diseno-narrativo`.

Idioma: se habla con el autor en español; la escena, el encuadre y las ediciones para Gemini se escriben en **inglés** (los bloques de estilo y las fichas ya lo están).

## 0. Al empezar

Lee, en este orden:
1. `diseno/arte/README.md`: el método y las trampas del generador.
2. `diseno/arte/estilo.md`: bloques `anime`, `hoja`, `poster`, `dibujo-justin` y `siempre`.
3. `python3 tools/prompt_arte.py --lista`: estilos disponibles y estado de cada ficha visual.
4. Las fichas visuales de los personajes que salen: `diseno/arte/personajes/<id>.md`. De cada una importan cuatro secciones: «Descripción» (va tal cual al prompt), «Referencias» (se adjuntan), «Nunca» y «Divergencias en el arte actual» (lo que Gemini suele hacer mal con esas referencias).
5. `diseno/arte/registro.md`: imágenes ya aprobadas, por si hay una parecida que sirva de base o de ejemplo de prompt.

## 1. Entender qué se pide

Antes de escribir el prompt, localiza la escena en el **texto**, no en la memoria:
- Escena de un capítulo: busca el pasaje en `Capitulo N/fuente/` y su ficha en `diseno/capN/fichas/` (`grep -rn "<palabra clave>" "Capitulo N/fuente" diseno/capN/fichas`). Lee el texto exacto: quién está, qué hace cada uno, en qué orden, dónde.
- Lugar: `bible/lugares/` (por ejemplo, el patio es HOS-04: cemento, muros altos, bancos de hierro, arbustos que tapan una valla rota, se ven las ventanas de la planta 3).
- Personajes: `bible/personajes/<id>.md`, en especial lo marcado `[SPOILER-NO-REVELAR]`.

Después, contrasta la idea del autor con el texto y **díselo antes de montar nada**, en una lista corta:
- **Lo que encaja** con el canon, con su id (HOS-04, DER-01…).
- **Licencias:** un personaje en un sitio donde el texto no lo pone, o dos momentos del texto juntados en una imagen. Son aceptables en un póster o en una ilustración, pero las decide el autor y se apuntan en el registro.
- **Interpretaciones:** si el autor dice «el cielo» y el texto dice «el techo», se dibuja lo del texto y se le dice.
- **Si la escena sale en varios sitios** (un fragmento compartido por dos pasajes), propón uno y di por qué.
- **Spoilers:** una imagen pública (póster, portada, anuncio) no puede enseñar nada `SPOILER-NO-REVELAR`. Ejemplos vigentes: que Cheshire y Samantha son la misma persona (no las pongas en espejo ni con rasgos compartidos); que la mujer de la planta 3 es Samantha (en un póster, solo una silueta pequeña; nunca su cara cerca de la de Samantha); las cicatrices bajo los guantes de Cheshire y en los brazos de Samantha.

Si falta un dato de canon que la imagen necesita, no lo inventes: DUDA con 2-3 opciones al autor.

## 2. Montar el prompt

Siempre con el script; nunca a mano. Así el estilo y las descripciones van idénticos en cada imagen:

```bash
python3 tools/prompt_arte.py --estilo <anime|hoja|poster|dibujo-justin> --personajes <id1,id2> --escena "…" --encuadre "…"
```

El script imprime el prompt y las imágenes que hay que **adjuntar en Gemini**. Pásale al autor las dos cosas: el prompt entero en un bloque de código y la lista de adjuntos.

### Cómo se escribe la `--escena`
- **Primera frase: lo que Gemini no debe fallar**, empezando por «Important:». Ahí va lo que ya falló otras veces o lo que, si sale mal, obliga a regenerar de cero: la edad relativa («Cheshire is a young teenager of about sixteen, clearly smaller and younger-looking than Samantha»), el tamaño del lugar («the courtyard is very large and open…»), el número de personajes («three characters only, each in her own fixed place in the frame; do not mix their features or clothes»).
- **No repitas «Scene:»** dentro de la escena; el script ya lo pone.
- **Una zona fija del encuadre para cada personaje**, en mayúsculas: «BOTTOM CENTRE, foreground: Samantha…», «LEFT, mid-ground: Valerie…», «RIGHT, mid-ground: Cheshire…». Usa las mismas palabras en las ediciones posteriores.
- **Acción y gesto concretos**, con el detalle que pide el texto («bent down low, almost crouching, arms stretched out to catch the paper a hand's width above the floor»). Si la ficha dice una expresión fija («slightly too wide grin») y la escena pide otra, dilo: «her usual grin is gone, replaced by an angry snarl».
- **Corrige las referencias que contradicen la ficha.** Gemini hace más caso a la imagen que al texto, así que hay que nombrarlo: «The reference image shows a cream t-shirt for Samantha; draw it pure white.» Mira «Divergencias en el arte actual» de cada ficha. Las que fallan casi siempre: la camiseta de Samantha (sale crema), las botas de Cheshire (salen botines de combate), sus puntas descoloridas (no salen) y sus ojos (salen brillando): «her eyes are blue and do not glow».
- **Lugar:** el bloque `anime` describe un interior («worn tiles, metal beds and dim fluorescent light»). En exteriores, describe el lugar en la escena para que lo sustituya: cielo, luz, suelo, muros.
- **Lo que debe quedar vacío también se dice:** «No other people in the courtyard; the far wall and the background stay empty.» Así quedan huecos para añadir personajes después y Gemini no inventa figurantes.

### El `--encuadre`
- Formato: `Horizontal 3:2` para escenas, `Vertical 2:3` para pósters y presentaciones de personaje.
- Plano y punto de vista: «medium-wide shot at a slightly low angle», «wide shot from a slightly raised viewpoint behind Samantha». Un plano más abierto da más espacio, pero las caras salen más pequeñas: al autor le basta con que se reconozcan.
- Qué tiene que caber: «both characters fully visible from head to shoes», «so Cheshire's raised finger and the ceiling are both in frame».

### Muchos personajes: por capas
Con más de tres personajes, Gemini mezcla rasgos (pelo, ropa) y los cambia de sitio. Se monta por capas:
1. **Base:** el lugar y hasta tres personajes, los que más importan, con sus referencias adjuntas. Deja descritos y vacíos los sitios donde irán los demás («a plain open doorway… dark and empty», «all windows are dark and empty»).
2. **Una edición por cada personaje más**, sobre la última imagen buena. Si el personaje sale pequeño o al fondo, basta con su descripción de la ficha, sin referencia.
3. Primero se arregla el encuadre y la composición; después se añaden personajes.

Ejemplo completo: el póster del cap. 3 en `diseno/arte/registro.md`.

### Pósters
- `--estilo poster`: vertical 2:3, con el quinto inferior oscuro y vacío para el título.
- El título **nunca** lo pone Gemini, porque cambia las letras y se come las tildes. Se pone al final con el script (paso 6).

### Personaje nuevo
Primero su ficha visual (`diseno/arte/personajes/<id>.md`, con el formato de las demás: descripción, de dónde sale cada rasgo, referencias, «Nunca», divergencias; `estado: borrador` hasta que el autor la apruebe). Después, su hoja de personaje con `--estilo hoja`, y la sección «Hoja de personaje sugerida» de la ficha, si la tiene. Si una ficha no está `aprobada`, el script avisa: díselo al autor antes de usarla en una escena.

## 3. Revisar el resultado

Cuando el autor trae la imagen, revísala **siempre** antes de opinar. La imagen está en la ruta que da la conversación; para verla de cerca:

```bash
S=<directorio temporal de la sesión>
python3 tools/imagen_arte.py info "<imagen>"
python3 tools/imagen_arte.py cuadricula "<imagen>" "$S/cuadricula.png"
python3 tools/imagen_arte.py recortar "<imagen>" x0 y0 x1 y1 "$S/zona.png" --zoom 3
python3 tools/imagen_arte.py recortar "<imagen>" x0 y0 x1 y1 "$S/silueta.png" --aclarar 4
python3 tools/imagen_arte.py comparar "<antes>" "<después>" "$S/diferencia.png"
```

Mira la cuadrícula para dar con las coordenadas y amplía lo pequeño: caras lejanas, una ventana, las manos, el pelo, las botas. Usa Read con los PNG para verlos. En una silueta o una zona muy oscura, `--aclarar` enseña lo que esconde (piel, rasgos, un spoiler). Tras cada edición de Gemini, `comparar` con la versión anterior: lo negro no ha cambiado, y solo debería verse lo que se pidió.

Contesta al autor con:
1. **Qué funciona**: composición, a quién se reconoce, lo que pide la escena.
2. **Qué diverge de la ficha o del canon**, rasgo a rasgo, con su id: ropa y colores, pelo, ojos, edad y estatura relativas, accesorios, lo de la sección «Nunca», el lugar. Cuenta los dedos.
3. **Spoilers**, si es una imagen pública.
4. **Recomendación**: aprobarla tal cual (las divergencias pequeñas se aceptan y se apuntan), corregir **una** cosa con una edición, o regenerar de cero. Da la edición ya escrita en inglés, en un bloque de código.

Si el autor ya está contento, no le busques defectos menores para seguir editando: apúntalos como divergencias aceptadas.

## 4. Corregir

- **Una sola cosa por edición**, sobre la imagen que más se acerque: «Change only X. Keep everything else exactly the same.» Para añadir: «Add only X… Keep everything else exactly the same.»
- **Lo que una edición sí cambia:** un color, una prenda, un objeto, la postura de una mano, un degradado, añadir una figura pequeña.
- **Lo que una edición no cambia:** la edad, la complexión, las proporciones, el tamaño del lugar, el punto de vista o la escala de la escena. Gemini devuelve casi la misma imagen. Hay que regenerar de cero con el mismo prompt, poniendo ese rasgo en la primera frase de la escena.
- **Si una edición no surte efecto,** se puede intentar una vez más con otra redacción, describiendo el efecto visible («she raises her chin… her hair falls behind her shoulders»). Si tampoco funciona, no se insiste: se acepta como divergencia o se regenera. Cuidado: al tocar a un personaje, Gemini puede cambiar algo más; compara con la anterior.
- **Pequeño y sutil** cuando la figura no debe dominar: «Barely visible, small and shadowy, like something you are not sure you saw.»
- Lleva la lista de lo que se ha pedido (intentos, ediciones en orden, cuáles fallaron): va al registro.

## 5. Guardar la aprobada

Solo cuando el autor la aprueba de forma explícita.

```bash
python3 tools/imagen_arte.py guardar "<imagen de la conversación>" "Concept Art/<carpeta>/<nombre> v1.0.png"
```

- Convierte a PNG y **nunca sobrescribe**: si el nombre existe, sube la versión (`v1.1` para un retoque, `v2.0` para una imagen nueva).
- Carpetas: `Concept Art/Personajes/<Nombre>/` (hojas y referencias), `Concept Art/Escenas/` (escenas), `Concept Art/Posters/Capitulo N/` (pósters).
- Nombres como los existentes: `<Personaje> Anime Style v1.0.png`, `<Personaje> & <Personaje> - <Momento> v1.0.png`, `Poster Capitulo N v1.0.png` (sin título) y `Poster Capitulo N - <Título> v1.0.png` (con título).
- Nunca se borra ni se mueve una imagen existente de `Concept Art/` sin que lo pida el autor; `web/` no se toca (es de Jorge).
- Si la imagen es una referencia nueva de un personaje, añádela a «Referencias» de su ficha visual, con lo que el autor diga (si sustituye a la anterior o se suma).

## 6. Título del póster

```bash
python3 tools/titulo_poster.py "Concept Art/Posters/Capitulo N/Poster Capitulo N v1.0.png" "Concept Art/Posters/Capitulo N/Poster Capitulo N - <Título> v1.0.png" --capitulo N --titulo "<Título>"
```

Misma tipografía en todos los capítulos desde el 3 (Zilla Slab Bold, color hueso). Se guardan las dos versiones: sin título y con título. Revisa el resultado con un recorte de la franja inferior. Los pósters de los caps. 1 y 2 no se retocan (decidido por el autor, 2026-12-16).

**Avance de un capítulo sin publicar:** con `--avance` en lugar de `--titulo`, sobre el póster **sin título**, pone una franja con «COMING SOON» y «CAPÍTULO N». `--centro` es la altura de la franja en píxeles (mírala en la cuadrícula): que tape a los personajes sin que asome un trozo de cabeza por arriba. Se guarda como `Poster Capitulo N - Avance v1.0.png`.

```bash
python3 tools/titulo_poster.py "Concept Art/Posters/Capitulo 4/Poster Capitulo 4 v1.0.png" "$S/avance.png" --capitulo 4 --avance --centro 602
```

**Anuncio del estreno:** con `--franja "<línea grande>" "<línea pequeña>"`, sobre el póster **con título**; no lleva `--capitulo`. La fecha, con puntos (`01.01.2027`). Se guarda como `Poster Capitulo N - Estreno v1.0.png`.

```bash
python3 tools/titulo_poster.py "Concept Art/Posters/Capitulo 4/Poster Capitulo 4 - El Exterior v1.0.png" "$S/estreno.png" --franja "It's ready" "Release date 01.01.2027" --centro 602
```

## 7. Registro

En `diseno/arte/registro.md`, en la misma sesión:
- **Una fila por imagen** en la tabla: fichero, uso, estilo, «ver abajo», referencias adjuntas, fecha.
- **Una sección `### <nombre de la imagen>`** debajo con:
  - el **comando exacto** de `prompt_arte.py` (escena y encuadre completos; así se puede repetir);
  - los intentos descartados que enseñen algo («el primer intento dio un patio demasiado pequeño: se regeneró de cero»);
  - las **ediciones en orden**, con su texto exacto, marcando las que no surtieron efecto;
  - las **licencias** que aceptó el autor;
  - las **divergencias aceptadas**, con su id de canon;
  - formato y tamaño originales («Original de Gemini en WebP, 832×1248, guardado en PNG») y «Aprobada por el autor (AAAA-MM-DD)».

## 8. Lo aprendido

Si la sesión descubre algo del generador (una frase que funciona, una edición que nunca sale, un error que se repite con una referencia), escríbelo en `diseno/arte/README.md` o en «Divergencias en el arte actual» de la ficha visual que toque. Si un bloque de `estilo.md` se cambia, se anota en el registro desde qué imagen se usa la versión nueva.

## 9. Antes de terminar

```bash
python3 tools/comprobar_rol.py arte --contra <rama base>
tools/comprobar_flujo.sh
```

Commit con la imagen, el registro y lo que se haya tocado de `diseno/arte/`. Subida según T-132: a la rama de trabajo sin preguntar si pasan las comprobaciones; a `integration` o `master`, solo con aprobación explícita del autor. Al cerrar, `/cierre-sesion`.
