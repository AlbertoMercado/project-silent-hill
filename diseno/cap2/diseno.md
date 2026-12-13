# Diseño del capítulo 2 — Capitulo 2 - ¿Qué es este lugar?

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
| "207" Planta 2 | escena | — |
| "207" Planta 3 | escena | — |
| 207 | escena | — |
| 207 Cheshire | escena | — |
| 207 Cheshire Charla Previa | escena | — |
| 207 Comun | escena | — |
| 207 Nota Cheshire | escena | — |
| 207 Refugio | escena | — |
| 207 Sin Charla Previa | escena | — |
| Aceptar Cuchillo | escena | — |
| Andar Puerta Principal | escena | — |
| Arrepentirse | escena | — |
| Bajar Planta 1 | escena | — |
| Baño | escena | — |
| Cama | escena | — |
| Cerrar | escena | — |
| Cheshire Charla Previa | escena | — |
| Cheshire Sin Charla | escena | — |
| Con Cuchillo | escena | — |
| Consulta | escena | — |
| Consulta - Cuchillo Utilizado | escena | — |
| Consulta - Intento Huir | escena | — |
| Consulta - Samantha Herida | escena | — |
| Consulta - Sesión Sin Incidentes | escena | — |
| Correr Planta 1 | escena | — |
| Correr Puerta Principal | escena | — |
| Distraccion Cheshire | escena | — |
| Enfrentamiento Cuchillo | escena | — |
| Enfrentamiento Habitación | escena | — |
| Enfrentamiento Mujer | escena | — |
| Enfrentamiento Pasillo | escena | — |
| Enfrentamiento Sin Cuchillo | escena | — |
| Enfrentar | escena | — |
| Entregar | escena | — |
| Escaleras | escena | — |
| Escritorio | escena | — |
| Final | escena | — |
| Habitación Ruido | escena | — |
| Ignorar Cheshire | escena | — |
| Inicio | inicio | — |
| Libro | escena | — |
| Negarse | escena | — |
| Pasillo Ataque | escena | — |
| Pasillo Derecho | escena | — |
| Pasillo Derecho, Planta 3 | escena | — |
| Pasillo Izquierdo, Planta 3 | escena | — |
| Pasillo Ruido | escena | — |
| Planta 1 | escena | — |
| Planta 3 | escena | — |
| Puerta Consulta | escena | — |
| Puerta Principal | escena | — |
| Página 1 | escena | — |
| Página 2 | escena | — |
| Página 3 | escena | — |
| Página 4 | escena | — |
| Página 5 | escena | — |
| Rechazar Cuchillo | escena | — |
| Ruido | escena | — |
| Ruido Enfermera | escena | — |
| Salir | escena | — |
| Salir 207, Planta 3 | escena | — |
| Sin Cuchillo | escena | — |

## Grafo

```mermaid
flowchart TD
  p1["#quot;207#quot; Planta 2"]
  p2["#quot;207#quot; Planta 3"]
  p3["207"]
  p4["207 Cheshire"]
  p5["207 Cheshire Charla Previa"]
  p6["207 Comun"]
  p7["207 Nota Cheshire"]
  p8["207 Refugio"]
  p9["207 Sin Charla Previa"]
  p10["Aceptar Cuchillo"]
  p11["Andar Puerta Principal"]
  p12["Arrepentirse"]
  p13["Bajar Planta 1"]
  p14["Baño"]
  p15["Cama"]
  p16["Cerrar"]
  p17["Cheshire Charla Previa"]
  p18["Cheshire Sin Charla"]
  p19["Con Cuchillo"]
  p20["Consulta"]
  p21["Consulta - Cuchillo Utilizado"]
  p22["Consulta - Intento Huir"]
  p23["Consulta - Samantha Herida"]
  p24["Consulta - Sesión Sin Incidentes"]
  p25["Correr Planta 1"]
  p26["Correr Puerta Principal"]
  p27["Distraccion Cheshire"]
  p28["Enfrentamiento Cuchillo"]
  p29["Enfrentamiento Habitación"]
  p30["Enfrentamiento Mujer"]
  p31["Enfrentamiento Pasillo"]
  p32["Enfrentamiento Sin Cuchillo"]
  p33["Enfrentar"]
  p34["Entregar"]
  p35["Escaleras"]
  p36["Escritorio"]
  p37["Final"]
  p38["Habitación Ruido"]
  p39["Ignorar Cheshire"]
  p40["Inicio"]
  p41["Libro"]
  p42["Negarse"]
  p43["Pasillo Ataque"]
  p44["Pasillo Derecho"]
  p45["Pasillo Derecho, Planta 3"]
  p46["Pasillo Izquierdo, Planta 3"]
  p47["Pasillo Ruido"]
  p48["Planta 1"]
  p49["Planta 3"]
  p50["Puerta Consulta"]
  p51["Puerta Principal"]
  p52["Página 1"]
  p53["Página 2"]
  p54["Página 3"]
  p55["Página 4"]
  p56["Página 5"]
  p57["Rechazar Cuchillo"]
  p58["Ruido"]
  p59["Ruido Enfermera"]
  p60["Salir"]
  p61["Salir 207, Planta 3"]
  p62["Sin Cuchillo"]
  p63["_frag/codigo/generar"]
  p1 --> p14
  p1 --> p15
  p1 --> p36
  p1 --> p60
  p2 --> p6
  p2 --> p8
  p2 --> p61
  p3 --> p4
  p3 --> p7
  p3 --> p44
  p3 --> p48
  p3 --> p49
  p6 --> p5
  p6 --> p9
  p12 --> p20
  p14 --> p15
  p14 --> p36
  p14 --> p60
  p15 --> p14
  p15 --> p36
  p15 --> p60
  p16 --> p14
  p16 --> p15
  p16 --> p41
  p16 --> p60
  p20 --> p21
  p20 --> p22
  p20 --> p23
  p20 --> p24
  p20 --> p34
  p20 --> p37
  p20 --> p42
  p27 --> p12
  p27 --> p51
  p33 --> p28
  p33 --> p29
  p33 --> p30
  p33 --> p31
  p33 --> p32
  p33 --> p48
  p34 --> p37
  p35 --> p20
  p36 --> p14
  p36 --> p15
  p36 --> p41
  p36 --> p60
  p37 --> p63
  p39 --> p20
  p40 --> p3
  p40 --> p44
  p40 --> p48
  p40 --> p49
  p41 --> p16
  p41 --> p41
  p41 --> p52
  p41 --> p53
  p41 --> p54
  p41 --> p55
  p41 --> p56
  p42 --> p37
  p44 --> p1
  p44 --> p3
  p44 --> p48
  p44 --> p49
  p45 --> p46
  p45 --> p48
  p46 --> p2
  p46 --> p48
  p46 --> p58
  p46 --> p59
  p47 --> p19
  p47 --> p38
  p47 --> p59
  p47 --> p62
  p48 --> p13
  p48 --> p20
  p48 --> p25
  p48 --> p35
  p48 --> p50
  p48 --> p51
  p49 --> p45
  p49 --> p46
  p49 --> p48
  p50 --> p17
  p50 --> p18
  p50 --> p27
  p50 --> p39
  p51 --> p11
  p51 --> p20
  p51 --> p26
  p58 --> p2
  p58 --> p33
  p58 --> p48
  p60 --> p1
  p60 --> p3
  p60 --> p48
  p60 --> p49
  p61 --> p10
  p61 --> p33
  p61 --> p43
  p61 --> p47
  p61 --> p48
  p61 --> p57
  p61 --> p58
```

## Transiciones

| de | a | condición |
|---|---|---|
| "207" Planta 2 | Baño | — |
| "207" Planta 2 | Cama | — |
| "207" Planta 2 | Escritorio | — |
| "207" Planta 2 | Salir | — |
| "207" Planta 3 | 207 Comun | — |
| "207" Planta 3 | 207 Refugio | — |
| "207" Planta 3 | Salir 207, Planta 3 | — |
| 207 | 207 Cheshire | — |
| 207 | 207 Nota Cheshire | — |
| 207 | Pasillo Derecho | — |
| 207 | Planta 1 | — |
| 207 | Planta 3 | — |
| 207 Comun | 207 Cheshire Charla Previa | — |
| 207 Comun | 207 Sin Charla Previa | — |
| Arrepentirse | Consulta | — |
| Baño | Cama | — |
| Baño | Escritorio | — |
| Baño | Salir | — |
| Cama | Baño | — |
| Cama | Escritorio | — |
| Cama | Salir | — |
| Cerrar | Baño | — |
| Cerrar | Cama | — |
| Cerrar | Libro | — |
| Cerrar | Salir | — |
| Consulta | Consulta - Cuchillo Utilizado | — |
| Consulta | Consulta - Intento Huir | — |
| Consulta | Consulta - Samantha Herida | — |
| Consulta | Consulta - Sesión Sin Incidentes | — |
| Consulta | Entregar | — |
| Consulta | Final | — |
| Consulta | Negarse | — |
| Distraccion Cheshire | Arrepentirse | — |
| Distraccion Cheshire | Puerta Principal | — |
| Enfrentar | Enfrentamiento Cuchillo | — |
| Enfrentar | Enfrentamiento Habitación | — |
| Enfrentar | Enfrentamiento Mujer | — |
| Enfrentar | Enfrentamiento Pasillo | — |
| Enfrentar | Enfrentamiento Sin Cuchillo | — |
| Enfrentar | Planta 1 | — |
| Entregar | Final | — |
| Escaleras | Consulta | — |
| Escritorio | Baño | — |
| Escritorio | Cama | — |
| Escritorio | Libro | — |
| Escritorio | Salir | — |
| Final | _frag/codigo/generar | palabra del cap. 2 (fragmento común de `shared/logic`, T-035) |
| Ignorar Cheshire | Consulta | — |
| Inicio | 207 | — |
| Inicio | Pasillo Derecho | — |
| Inicio | Planta 1 | — |
| Inicio | Planta 3 | — |
| Libro | Cerrar | — |
| Libro | Libro | — |
| Libro | Página 1 | — |
| Libro | Página 2 | — |
| Libro | Página 3 | — |
| Libro | Página 4 | — |
| Libro | Página 5 | — |
| Negarse | Final | — |
| Pasillo Derecho | "207" Planta 2 | — |
| Pasillo Derecho | 207 | — |
| Pasillo Derecho | Planta 1 | — |
| Pasillo Derecho | Planta 3 | — |
| Pasillo Derecho, Planta 3 | Pasillo Izquierdo, Planta 3 | — |
| Pasillo Derecho, Planta 3 | Planta 1 | — |
| Pasillo Izquierdo, Planta 3 | "207" Planta 3 | — |
| Pasillo Izquierdo, Planta 3 | Planta 1 | — |
| Pasillo Izquierdo, Planta 3 | Ruido | — |
| Pasillo Izquierdo, Planta 3 | Ruido Enfermera | — |
| Pasillo Ruido | Con Cuchillo | — |
| Pasillo Ruido | Habitación Ruido | — |
| Pasillo Ruido | Ruido Enfermera | — |
| Pasillo Ruido | Sin Cuchillo | — |
| Planta 1 | Bajar Planta 1 | — |
| Planta 1 | Consulta | — |
| Planta 1 | Correr Planta 1 | — |
| Planta 1 | Escaleras | — |
| Planta 1 | Puerta Consulta | — |
| Planta 1 | Puerta Principal | — |
| Planta 3 | Pasillo Derecho, Planta 3 | — |
| Planta 3 | Pasillo Izquierdo, Planta 3 | — |
| Planta 3 | Planta 1 | — |
| Puerta Consulta | Cheshire Charla Previa | — |
| Puerta Consulta | Cheshire Sin Charla | — |
| Puerta Consulta | Distraccion Cheshire | — |
| Puerta Consulta | Ignorar Cheshire | — |
| Puerta Principal | Andar Puerta Principal | — |
| Puerta Principal | Consulta | — |
| Puerta Principal | Correr Puerta Principal | — |
| Ruido | "207" Planta 3 | — |
| Ruido | Enfrentar | — |
| Ruido | Planta 1 | — |
| Salir | "207" Planta 2 | — |
| Salir | 207 | — |
| Salir | Planta 1 | — |
| Salir | Planta 3 | — |
| Salir 207, Planta 3 | Aceptar Cuchillo | — |
| Salir 207, Planta 3 | Enfrentar | — |
| Salir 207, Planta 3 | Pasillo Ataque | — |
| Salir 207, Planta 3 | Pasillo Ruido | — |
| Salir 207, Planta 3 | Planta 1 | — |
| Salir 207, Planta 3 | Rechazar Cuchillo | — |
| Salir 207, Planta 3 | Ruido | — |
