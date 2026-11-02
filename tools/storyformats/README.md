# Formatos de historia para Tweego
`harlowe-3.3.9/format.js` se reconstruyó a partir del HTML publicado de `Capitulo 2/build/index.html` (Twine 2.10.0, Harlowe 3.3.9), sustituyendo el título por `{{STORY_NAME}}` y los datos por `{{STORY_DATA}}`.
Compilar los capítulos 1 y 2 con este formato reproduce los pasajes y el CSS de los builds publicados; además el test de recorridos (`docs/TESTS.md`) confirma que el juego se comporta igual.
Una diferencia conocida: Tweego recorta los saltos de línea al final de cada pasaje. Donde el original los tenía (cuatro pasajes del cap 2 y uno del cap 1), el `.twee` termina con los saltos reales seguidos de un comentario `<!-- -->` para que no se recorten.
Si algún día se actualiza Harlowe, se puede sustituir por el `format.js` oficial de la nueva versión y regrabar los dorados.
