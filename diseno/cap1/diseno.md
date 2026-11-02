# Diseño del capítulo 1 — Capitulo 1 - El Despertar

> Borrador **generado desde el código** (`tools/comprobar_grafo.py --generar`). Las tablas «Pasajes» y
> «Transiciones» y el grafo reflejan lo que hay en `fuente/`. Las demás secciones las completa el rol
> Diseño de capítulos. La columna «condición» es texto libre y no se comprueba.

## Objetivo del capítulo

(por completar)

## Información que debe aparecer

(por completar)

## Decisiones importantes

(por completar)

## Pasajes

| pasaje | tipo | ficha |
|---|---|---|
| Baño | escena | — |
| Cama | escena | — |
| Cheshire | escena | — |
| Escritorio | escena | — |
| Espejo | escena | — |
| Fin | escena | — |
| Habitacion | escena | — |
| Inicio | inicio | — |
| Libro | escena | — |
| Puerta | escena | — |
| Salir | escena | — |
| Ventana | escena | — |

## Grafo

```mermaid
flowchart TD
  p1["Baño"]
  p2["Cama"]
  p3["Cheshire"]
  p4["Escritorio"]
  p5["Espejo"]
  p6["Fin"]
  p7["Habitacion"]
  p8["Inicio"]
  p9["Libro"]
  p10["Puerta"]
  p11["Salir"]
  p12["Ventana"]
  p1 --> p5
  p1 --> p7
  p2 --> p4
  p2 --> p10
  p2 --> p12
  p3 --> p11
  p4 --> p2
  p4 --> p9
  p4 --> p10
  p4 --> p12
  p5 --> p7
  p7 --> p3
  p7 --> p11
  p8 --> p2
  p8 --> p4
  p8 --> p10
  p8 --> p12
  p9 --> p2
  p9 --> p10
  p9 --> p12
  p10 --> p1
  p10 --> p2
  p10 --> p4
  p10 --> p12
  p11 --> p6
  p12 --> p2
  p12 --> p4
  p12 --> p10
```

## Transiciones

| de | a | condición |
|---|---|---|
| Baño | Espejo | — |
| Baño | Habitacion | — |
| Cama | Escritorio | — |
| Cama | Puerta | — |
| Cama | Ventana | — |
| Cheshire | Salir | — |
| Escritorio | Cama | — |
| Escritorio | Libro | — |
| Escritorio | Puerta | — |
| Escritorio | Ventana | — |
| Espejo | Habitacion | — |
| Habitacion | Cheshire | — |
| Habitacion | Salir | — |
| Inicio | Cama | — |
| Inicio | Escritorio | — |
| Inicio | Puerta | — |
| Inicio | Ventana | — |
| Libro | Cama | — |
| Libro | Puerta | — |
| Libro | Ventana | — |
| Puerta | Baño | — |
| Puerta | Cama | — |
| Puerta | Escritorio | — |
| Puerta | Ventana | — |
| Salir | Fin | — |
| Ventana | Cama | — |
| Ventana | Escritorio | — |
| Ventana | Puerta | — |
