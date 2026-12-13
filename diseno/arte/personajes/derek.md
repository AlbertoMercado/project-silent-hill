---
id: derek
estado: aprobada   # aprobada por el autor, 2026-12-13
---
# Derek: ficha visual

## Descripción
```
Derek: a young male athlete in his twenties. Short, messy black hair. Strong, muscular, well-defined build. Dark eyes. A green athletic tracksuit with a few white decorative stripes.
```

## De dónde sale cada rasgo
| rasgo | fuente |
|---|---|
| deportista; corre alrededor del patio, cae, agotado | DER-01 |
| obsesionado con el rendimiento, no un «loco peligroso» | DER-02 (N8) |
| joven atleta, pelo corto y desordenado, físico fornido y definido, ojos oscuros | autor, 2026-12-13 |
| chándal verde con líneas blancas de decoración | autor, 2026-12-13 |
| chaqueta con cremallera y cuello alto, camiseta gris debajo, zapatillas deportivas grises, cara | solo arte: `Derek Anime Style v1.0.png` (autor, 2026-12-13) |
| pelo negro; veintitantos años, como Valerie | autor, 2026-12-13 (en la realidad no es adolescente, DER-04) |

## Referencias
- Concept Art/Personajes/Derek/Derek Anime Style v1.0.png

## Nunca
- Aspecto de loco o de amenaza (DER-02, N8): su furia es la de alguien obsesionado, no la de un monstruo.
- Chándal de otro color.

## Hoja de personaje sugerida
```bash
python3 tools/prompt_arte.py --estilo hoja --personajes derek --escena "second pose: running, fists clenched, out of breath; third pose: on his hands and knees on concrete, exhausted and sweating"
```

## Divergencias en el arte actual
- `Derek Anime Style v1.0.png`: con el chándal puesto se ve menos fornido de lo que dice la ficha. Si en una escena importa que se note (por ejemplo, en camiseta), hay que pedirlo en la línea «Scene».
