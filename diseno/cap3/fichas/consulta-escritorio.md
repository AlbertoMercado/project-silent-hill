---
id: cap3/consulta/escritorio
capitulo: 3
estado: implementada
pasaje: Consulta Escritorio
aprobacion: 2026-12-13
tipo: escena
personajes: [samantha]
lugares: [hospital]
lee_estado: [$estado's cap3's expedientes]
escribe_estado: [$estado's cap3's expedientes = leidos (guarda de primera vez)]
salidas: [cap3/consulta/archivador, cap3/hall]
longitud: media
---
<!--
Esqueleto de diseno-capitulos (T-002, 2026-11-27). Pasaje: «Consulta Escritorio». Decisiones: D-31, D-48; H-09 (diseno/cap3/diseno.md).
Lo que sale de una variable de estado se nombra con su clave de D-34. Siguiente paso: preparacion-pasaje («Narración»).
Comprobar: python3 tools/comprobar_ficha.py <ficha.md>
-->
## Objetivo narrativo (una frase)
En el escritorio de Hartmann, tres expedientes llaman la atención de Samantha.

## Hechos obligatorios (lista; la IA no puede quitar ni cambiar ninguno)
- Varios expedientes sobre la mesa; tres le llaman la atención (esquema, H-09).
- Uno, de una joven idílica que guarda un secreto que la atormenta; otro, de un deportista obsesionado con el rendimiento (los dos siguen el `.twee`, D-31).
- El tercero, de un joven con conducta depresiva, es claramente el más incompleto: una sola hoja; sin fecha de ingreso, sesiones, tratamiento ni firma; notas sueltas a mano, frases sin terminar e interrogantes; solo impresiones (introvertido, dificultades para relacionarse, conducta depresiva) (D-31).
- En sus márgenes, dibujos de figuras de cuerpos caídos y paisajes derruidos, sin calificar el trazo ni decir de quién son (D-31).
- Samantha puede notar que es más pobre que los otros, sin sacar conclusiones (D-31).
- Marca que ha visto los expedientes: `expedientes` pasa a leidos, con guarda de primera vez (D-34; registro, posición 12; T-157). El texto no cambia.
- Salidas: revisar el archivador (va a `Consulta Archivador`) o volver al hall (va a `Hall`). Decidido por el autor (2026-12-03, T-060), como en las subescenas de la cafetería y la biblioteca; antes: volver a `Sala de Consulta`.

## Detalles permitidos (opcional: si no se listan, solo detalles neutros)
- Base: «Escritorio» del `.twee`, con lo que quita D-31.
- **Presentación de las citas (D-48; autor, 2026-12-15):** las líneas de los expedientes («> ») se ven sobre notas de papel pequeñas, con el estilo de los documentos (`.pagina-libro nota-papel`, como el acertijo de D-47). El texto no cambia.

## Prohibido
- Nombrar a Justin, Valerie o Derek: ningún nombre aparece en el cap. 3 (JUS-02, VAL-04, DER-03); el de Derek, tachado como en el `.twee` (D-31)
- «Expresión de la autodestrucción mediante ilustraciones…», «Riesgo elevado de conducta autolesiva» y «trazos torpes» (D-31).
- Insinuar que Justin no fue paciente de Hartmann (JUS-06) o que los dibujos son de la misma mano que el de la cafetería.

## Tono
Clínico, frío, a través de los ojos de Samantha.

## Variantes (opcional: texto que cambia según el estado; qué variable y qué cambia)
Ninguna.

## Narración
<!-- Texto del autor (T-060): base, «Escritorio» del .twee, en presente, con lo que quita D-31; el tercer expediente, reescrito según D-31 (una hoja, sin datos, notas sueltas, dibujos sin calificar). Aprobado por el autor (2026-12-03).
Texto plano: la implementación lo traduce a Harlowe (las citas, en el estilo de página del .twee: `pagina-libro normas-juego`). -->
Samantha se acerca al escritorio.
El olor a papel viejo y a tinta seca impregna el aire, mezclado con un leve aroma a tabaco que no sabe de dónde procede.
Los documentos están esparcidos, algunos abiertos, otros apenas sujetos por clips oxidados. Entre el desorden destacan tres expedientes.
El primero es grueso, de varias páginas grapadas, con la fecha de ingreso en la cabecera y una firma al pie. Habla de una joven de buena presencia, descrita con palabras pulidas:
> *Porte elegante, conducta envidiable, modelo de perfección ante los demás.*
Pero, conforme avanza la lectura, las frases se tuercen:
> *Oculto secreto que genera vergüenza persistente.*
> *Doble vida que amenaza con destruir su autoimagen.*
Samantha traga saliva. Una punzada incómoda le recorre el pecho.
El segundo, igual de completo, está encabezado por un nombre tachado con bolígrafo. Habla de un muchacho deportista, obsesionado con su rendimiento físico:
> *Entrenamientos compulsivos, obsesión con la imagen corporal, dependencia creciente de sustancias dopantes. Conducta asociada a cuadros de drogadicción.*
Las últimas líneas parecen escritas con más prisa:
> *Pérdida de control, agresividad en aumento, riesgo para sí mismo y para otros.*
El tercero es apenas una hoja suelta, metida entre los otros dos casi como por descuido. No tiene fecha de ingreso, ni registro de sesiones, ni tratamiento, ni firma. Solo notas a mano, apuntadas con prisa:
> *Adolescente. Introvertido.*
> *Le cuesta relacionarse con…*
> *¿Conducta depresiva? ¿Desde cuándo?*
> *No habla de…*
En los márgenes hay dibujos de tinta negra: figuras de cuerpos caídos, paisajes derruidos.
Samantha le da la vuelta a la hoja. Por detrás no hay nada más. Es mucho más pobre que los otros dos. Frunce el ceño, sin saber muy bien qué pensar de eso.
Deja escapar un leve suspiro. No sabe por qué… pero cada expediente parece resonar con algo en su memoria, como si esas personas a las que nunca ha visto fueran más cercanas de lo que debería admitir.
De pronto, un leve ruido en el pasillo le hace levantar la cabeza. Nada. Solo el silencio de la sala.

**Enlaces**
- «Revisar el archivador»: va a `Consulta Archivador`.
- «Volver al hall»: va a `Hall`.

## Narración enriquecida
<!-- Lo rellena generacion-pasaje a partir de "Narración". Lo aprueba el autor. -->
Samantha se acerca al escritorio.
El olor a papel viejo y a tinta seca impregna el aire, mezclado con un leve aroma a tabaco que no sabe de dónde procede.
Los documentos están esparcidos, algunos abiertos, otros apenas sujetos por clips oxidados. Entre el desorden destacan tres expedientes.
El primero es grueso, de varias páginas grapadas, con la fecha de ingreso en la cabecera y una firma al pie. Habla de una joven de buena presencia, descrita con palabras pulidas:
> *Porte elegante, conducta envidiable, modelo de perfección ante los demás.*
Pero, conforme avanza la lectura, las frases se tuercen:
> *Oculto secreto que genera vergüenza persistente.*
> *Doble vida que amenaza con destruir su autoimagen.*
Samantha traga saliva. Una punzada incómoda le recorre el pecho.
El segundo, igual de completo, está encabezado por un nombre tachado con bolígrafo. Habla de un muchacho deportista, obsesionado con su rendimiento físico:
> *Entrenamientos compulsivos, obsesión con la imagen corporal, dependencia creciente de sustancias dopantes. Conducta asociada a cuadros de drogadicción.*
Las últimas líneas parecen escritas con más prisa:
> *Pérdida de control, agresividad en aumento, riesgo para sí mismo y para otros.*
El tercero es apenas una hoja suelta, metida entre los otros dos casi como por descuido. No tiene fecha de ingreso, ni registro de sesiones, ni tratamiento, ni firma. Solo notas a mano, apuntadas con prisa:
> *Adolescente. Introvertido.*
> *Le cuesta relacionarse con…*
> *¿Conducta depresiva? ¿Desde cuándo?*
> *No habla de…*
En los márgenes hay dibujos de tinta negra: figuras de cuerpos caídos, paisajes derruidos.
Samantha le da la vuelta a la hoja. Está fría al tacto. Por detrás no hay nada más. Es mucho más pobre que los otros dos. Frunce el ceño, sin saber muy bien qué pensar de eso.
Deja escapar un leve suspiro. No sabe por qué… pero cada expediente parece resonar con algo en su memoria, como si esas personas a las que nunca ha visto fueran más cercanas de lo que debería admitir.
De pronto, un leve ruido en el pasillo le hace levantar la cabeza. Nada. Solo el silencio de la sala.

**Enlaces**
- «Revisar el archivador»: va a `Consulta Archivador`.
- «Volver al hall»: va a `Hall`.

## AÑADIDOS
<!-- Cada detalle sensorial nuevo de la narración enriquecida, uno por línea. "Ninguno" si no hay. -->
- «Está fría al tacto» (temperatura de la hoja del tercer expediente; no califica los dibujos, D-31).

## DUDAS
<!-- Dudas de diseño abiertas (diseno-capitulos); generacion-pasaje añade las suyas, con 2-3 opciones. -->
Ninguna.
