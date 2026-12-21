# Trampas de Harlowe 3.3.9

Lo que se aprendió al implementar los caps. 2 y 3. Cada entrada dice qué falla, cómo se escribe y dónde hay un ejemplo real. Complementa las reglas de Harlowe de `AGENTS.md`, sin sustituirlas. Si una implementación descubre una trampa nueva, se añade aquí, no en `pendientes.md`.

## Expresiones

### Paréntesis en las comparaciones combinadas
`a and b is not c` da error en Harlowe 3.3.9. Cada comparación va entre paréntesis:
```
(if: ($estado's inventario contains "Cuchillo") and ($estado's cap3's cuchillo is "guardado"))[…]
```
Ejemplo: `Capitulo 3/fuente/marta.twee` (opciones de Marta).

### Quitar un elemento de una lista
```
(set:$estado's inventario to it - (a:"Cuchillo"))
```
`it` es el valor actual. `contains` sirve para listas y, en un datamap, para sus claves.

### Un valor según el estado sin anidar `(if:)`
`(cond:)` devuelve el primer valor cuya condición se cumple, y el último es el valor por defecto:
```
(set:_delta to (cond: $estado's cap3's escalera is "visitada", -10, 0))
```
Úsalo también dentro de un `(for:)` o de un `(link:)`: un `(if:)` ahí suele pasar de los dos niveles de anidación (regla 3).

## Texto y espacios

### Huecos de las líneas que no muestran nada
Un `(if:)` falso deja su salto de línea, y la pantalla se llena de huecos. Con `\` al final de la línea, Harlowe la une con la siguiente:
```
(if: $estado's cap3's cola is "pendiente")[(link-goto: "Hacer cola", "Cafetería Cola")<br>]\
```
El `<br>` va **dentro** del hook, para que el salto solo exista si el enlace se ve. Ejemplos: `cafeteria.twee`, `biblioteca.twee`, `aseos.twee`.

### Opciones separadas por una línea en blanco
Un `<br>` al final de una línea suma su salto al de la propia línea: entre esa opción y la siguiente queda una línea en blanco (T-146). Una opción que siempre se ve no lleva `<br>`; basta el salto de línea:
```
(link: "Coger la hoja")[
(go-to: "Cafetería Dibujo")
]
(link: "Volver al hall")[
```
El `<br>` solo va con `\` detrás (la opción condicional de arriba) o dentro de un bloque `{ }`, donde los saltos del código no cuentan (el menú del hall, `hall.twee`). `python3 tools/lint_twee.py` lista en «Saltos dobles» las líneas que acaban en `<br>` fuera de `{ }`.

### Citas de documento
En la ficha, las líneas de un documento se marcan con «> ». En el pasaje van en `<blockquote>` o, si son un papel que lee el personaje, en `<div class="pagina-libro nota-papel">`, porque Harlowe 3.3.9 pinta el «>» tal cual. Ejemplos: el escritorio de la consulta (`consulta.twee`, D-48) y el acertijo (`biblioteca.twee`, D-47).

### Texto entre corchetes
Harlowe 3.3.9 lee `[texto]` suelto como un hook sin nombre y lo pinta **sin los corchetes**: la acotación *[clic]* de una transcripción saldría como *clic*. Se escapa con verbatim, entre comillas invertidas, dentro de la cursiva:
```
//`[clic; siseo de la cinta]`//
```
En la ficha se escribe sin escapar (`//[clic]//`); `tools/comprobar_pasaje.py` acepta el escape al comparar por líneas (T-176). Ejemplo: `shared/verdad/fragmento-2.twee`.

### Códigos con guion bajo
Un código como `HELP_UNARMED_4_SNOW` escrito con `(print:)`, o la variable suelta en el texto, se rompe: Harlowe lee `_UNARMED` como una variable temporal. Se muestra con `(verbatim-print:)`:
```
<h3>(verbatim-print:$codigo_final)</h3>
```
Ejemplo: `epilogo.twee`; contrato en `docs/CODIGO-ENCADENADO.md` §5.

## Variables

### Variables temporales en `(display:)`
Un fragmento mostrado con `(display:)` lee las variables temporales (`_x`) del pasaje que lo muestra, incluso con `(display:)` anidados. Si una no está definida, sale un error **en pantalla**, no en consola. Antes de cada `(display:)` hay que poner las que el fragmento lee (las dice su comentario `lee:`).

Al revés no es simétrico (T-191, cap. 4): una temporal **nueva** que el fragmento crea con `(set:)` no llega al pasaje que lo muestra (fuera del `(display:)` «no existe»), pero una que el pasaje **ya tenía** sí se modifica. Así devuelve un fragmento un resultado: el pasaje crea antes la temporal y el fragmento la cambia. Ejemplo: `_ir` en `_frag/cap4/caminos` (la crea con el destino del camino) y `_frag/cap4/mover` (la cambia a `Ataque` si se agota la cuenta). Cuidado con lo contrario: si el fragmento usa de paso un nombre que el pasaje también usa (`_c4`, `_delta`), se lo cambia.

### Campos de texto
`(input: bind $variable)` con una variable de historia suelta (`$combinacion`, `$codigo_capitulo_anterior`), creada vacía en `Estado inicial`. No se ha comprobado que `bind` acepte una propiedad de datamap, y el lector de Jorge no lee variables temporales. Lo escrito se pasa a `$estado` dentro del `(link:)` que comprueba. Ejemplos: `Candado` (`recepcion.twee`) y `Recapitulación`.

Los tests no escriben solos en un campo nuevo: hay que darlos de alta en `entradas()` de `tools/test_recorridos.py` (`docs/TESTS.md`, «Campos de texto»).

### Primera visita
Para distinguir la primera visita sin una clave nueva en `$estado`, sirve `visits` (las veces que se ha visto el pasaje actual, contando esta): `(if: visits is 1)[…]` en `inicio.twee`, y textos distintos en la primera visita y las siguientes en `Expediente` (`consulta.twee`). Si el estado ya tiene un enum para eso (por ejemplo `sin_visitar` → `visitada`), se usa el enum, y su cambio va en la guarda de primera vez (regla 4).

## Pasajes y navegación

### El pasaje de inicio no se cambia desde un script
Harlowe 3.3.9 elige el pasaje de arranque **antes** de ejecutar los scripts. El de cada capítulo es el `start` de `_historia.twee`, hoy `Aviso de contenido` (`docs/JUEGO.md` §6).

### No se puede redirigir todos los enlaces de un pasaje
Harlowe no tiene forma de cambiar el destino de todos los enlaces de un pasaje: `(click: ?Link)[(goto:)]` se probó, y gana el enlace original. Por eso el desvío al Game Over es un script (`docs/JUEGO.md` §3). Para el capítulo esto significa:
- la cordura y la afinidad solo se cambian con `_frag/cordura/cambiar` y `_frag/afinidad/cambiar`; a mano, el desvío no se entera;
- con cordura 0, lo que hiciera el enlace (un `(set:)`) no se ejecuta.

### Vaciar las opciones desde un enlace
Para que, al pulsar un enlace, desaparezcan los demás enlaces del pasaje sin volver a mostrarlo, las opciones van en un gancho con nombre y el enlace lo vacía con `(replace:)`:
```
|opciones>[(display:"_datos/cap4/caminos/lago")(display:"_frag/cap4/caminos")]
…
(link:"Hablar con Cheshire")[…(replace:?opciones)[](link:"Continuar")[…]]
```
`?opciones` toma **todos** los ganchos con ese nombre del pasaje, también los que están en otra línea, y funciona aunque el `(replace:)` esté en un fragmento mostrado con `(display:)`. El `(replace:)` tiene que ejecutarse después de que el gancho esté pintado: dentro de un enlace siempre lo está; al pintar el pasaje, solo si va más abajo que el gancho. Un cambiador delante del nombre lo hace condicional: `(if:_x)|opciones>[…]`. Ejemplo: `_frag/cap4/indicio` (el cuarto paso de la cuenta deja solo el enlace al ataque, D4-38).

### `(display:)` dentro de un contenedor flex
`(display:)` mete todo lo que pinta en un `tw-expression` (y, con `{}`, en un `tw-collapsed`), así que un `display:flex` del contenedor solo ve un hijo y `justify-content` no separa nada. Pasó con los enlaces del lector de la Verdad dentro de `.nav-libro`: «← Anterior Siguiente →» salían juntos. Se arregla en el CSS con `display:contents` en esos envoltorios (`shared/style/base.css`).

### Etiquetas que cambian la pantalla
- `no-hud`: el pasaje no muestra el HUD (cordura e inventario).
- `escena-sin-titulo`: margen y formato del rótulo (`<span class="titulo">`). Sin ella, el texto ocupa todo el ancho. Todo pasaje que el lector vea, también los comunes de `shared/` (`Game Over`, `Aviso de contenido`, `Comprobación del código`), lleva `escena-sin-titulo` o `escena-principal`; `no-hud` sola no da formato (T-136).
- `inicio-capitulo` y `pedir-codigo`: la pantalla que pide la clave del capítulo anterior (`docs/CODIGO-ENCADENADO.md` §5).
