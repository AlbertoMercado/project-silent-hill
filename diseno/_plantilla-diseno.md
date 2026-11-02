# Diseño del capítulo N — Título

> Plantilla de `diseno/capN/diseno.md`. La rellena el rol Diseño de capítulos. Las tablas «Pasajes» y
> «Transiciones» y el grafo se comprueban contra el código con `python3 tools/comprobar_grafo.py N`
> (la columna «condición» es texto libre). Si el capítulo ya existe en código, se puede partir de un
> borrador con `python3 tools/comprobar_grafo.py N --generar -o diseno/capN/diseno.md`.

## Objetivo del capítulo

Qué cambia en la historia y en Samantha entre el principio y el final (2-3 frases).

## Información que debe aparecer

- Dato o revelación que el lector debe recibir en este capítulo, y en qué pasaje(s).

## Decisiones importantes

- Decisión de diseño, con su porqué (qué se descartó y por qué).
- Dudas de canon: márcalas como **DUDA** y abre un pendiente para Diseño narrativo.

## Pasajes

| pasaje | tipo | ficha |
|---|---|---|
| Inicio | inicio | diseno/capN/fichas/inicio.md |
| Hall | escena | — |

## Grafo

```mermaid
flowchart TD
  p1["Inicio"]
  p2["Hall"]
  p1 --> p2
```

## Transiciones

| de | a | condición |
|---|---|---|
| Inicio | Hall | — |
