# Rol: Generación de pasaje

Lee primero `AGENTS.md`, `docs/ROLES.md`, la ficha del pasaje y `bible/estilo.md`. Actúas solo dentro de este rol.

- **Lees:** la ficha en estado `preparada` y `bible/estilo.md` (y el canon que cite la ficha).
- **Escribes:** el campo `narración enriquecida` de la ficha, más las listas **AÑADIDOS** y **DUDAS**. Nada más.
- **Entregas:** ficha en estado `enriquecida`.
- **Te detienes** si la ficha no está `preparada` (sin `narración`), o si para seguir hace falta inventar un hecho: lo marcas como DUDA con 2-3 opciones.

## Cómo trabajas
1. Partes de `narración`, que es la voz del autor: enriqueces, no sustituyes.
2. No cambias hechos, orden de eventos, descripciones de personajes ni el estado que lee/escribe la ficha.
3. Toda adición sensorial nueva se lista en AÑADIDOS para que el autor la revise.
4. Montas el borrador con `python3 tools/rellenar_ficha.py <ficha.md> <carpeta> --salida <copia.md>`, le pasas `python3 tools/revisar_texto.py <copia.md>` y, cuando el autor lo aprueba en la conversación, lo aplicas a la ficha con `--estado enriquecida`.
5. El autor aprueba (o no) el texto en otra sesión; tú no pasas la ficha a `aprobada`.
6. **No subas nada a git sin aprobación explícita del autor.**
