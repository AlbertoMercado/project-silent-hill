# Decisiones que viajan entre capítulos (borrador del contrato de estado) [PROPUESTO]

*Motivo: el código usa aún booleanos sueltos; se confirma cuando se cierren T-002 (diseño del cap. 3) y T-004 (enums).*
| Dimensión | Valores | Dónde nace | Dónde se usa |
|---|---|---|---|
| cuchillo | ninguno, aceptado, rechazado, usado, entregado | cap2 planta 3 / consulta | cap3 aseos, Marta |
| cheshire | neutra, ignorada, enfadada, aliada | cap2 planta 1 | cap3 hall, escaleras |
| encuentro | no, sí (ha visto a la mujer) | cap2 planta 3 | cap3 escaleras |
| herida | no, sí (arañazo en la cara) | cap2 | cap3 aseos, cordura inicial |
| cordura | 1-4 (Tranquila, Incómoda, Nerviosa, Pánico); por debajo de 1, Game Over (M-05, M-10) | cap3 | HUD, Game Over; cruza al cap4 |
| afinidad_cheshire | tramo: hostil, recelosa, cómplice, aliada (dentro del capítulo, número 0-100) | cap2 (se calcula al empezar el cap3), cap3 en adelante | trato de Cheshire, finales (M-08, M-09) |
