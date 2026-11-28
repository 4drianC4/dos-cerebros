---
origen: ia
estado: pendiente_revision_humana
perfil: estudio
materia: bi-bigdata
tipo: soluciones
ejecucion: 20261126T134405-e22bcfd2
fuentes: ["Humano/Materias/Business Intelligence y Big Data/PRIMER PARCIAL/3.11. OLAP (Online Analytical Processing).md", "Humano/Materias/Business Intelligence y Big Data/PRIMER PARCIAL/4.5. Operaciones OLAP EN Data Warehouse.md", "Humano/Materias/Business Intelligence y Big Data/PRIMER PARCIAL/4.6. Mineria de datos en Data Warehouse.md", "Humano/Materias/Business Intelligence y Big Data/PRIMER PARCIAL/4.7. Servidores OLAP en Data Warehouse.md", "Humano/Materias/Business Intelligence y Big Data/PRIMER PARCIAL/4.8. Generalización de Datos en Data Warehouse.md"]
tags: [dos-cerebros, ia, soluciones, bi-bigdata]
---
# Business Intelligence y Big Data · 06 OLAP - operaciones, servidores y generalización · Soluciones

> [!warning] Propuesta de IA
> Pendiente de revisión humana. No sustituye las fuentes ni acredita dominio.

[[Humano/Estudio/bi-bigdata/BI y Big Data - Mapa de estudio|Mapa de estudio]] · [[Humano/Estudio/bi-bigdata/Apuntes/BI y Big Data - 06 OLAP - operaciones, servidores y generalización|Apunte]] · [[Humano/Estudio/bi-bigdata/Observaciones/BI y Big Data - 06 OLAP - operaciones, servidores y generalización - Observaciones|Observaciones]] · [[Humano/Estudio/bi-bigdata/Practicas/BI y Big Data - 06 OLAP - operaciones, servidores y generalización - Práctica|Práctica]]

### Solución P1
a) roll-up · b) slice · c) dice · d) drill-down · e) pivot.

### Solución P2
a) `2⁴ = 16`.
b) `(4 + 1)(2 + 1)(2 + 1) = 5 · 3 · 3 = 45`.

### Solución P3

| | ROLAP | MOLAP | HOLAP |
|---|---|---|---|
| Velocidad | menor | mayor (precalculado) | alta en agregados |
| Espacio | eficiente | alto (cubos dispersos) | intermedio |
| Escalabilidad | muy alta | limitada | alta |
Para 20 años de un banco grande: **HOLAP** (detalle en relacional, agregados frecuentes en MOLAP) o ROLAP si el volumen es enorme.

### Solución P4

| Fila | LP | CB | SC |
|---|---|---|---|
| 1 | 1 | 0 | 0 |
| 2 | 0 | 1 | 0 |
| 3 | 1 | 0 | 0 |
| 4 | 0 | 0 | 1 |
| 5 | 0 | 1 | 0 |
| 6 | 1 | 0 | 0 |
`LP OR SC = 101101` → filas 1, 3, 4 y 6. La operación es un OR de bits, muy rápida.

## Fuentes originales

- [[Humano/Materias/Business Intelligence y Big Data/PRIMER PARCIAL/3.11. OLAP (Online Analytical Processing)]]
- [[Humano/Materias/Business Intelligence y Big Data/PRIMER PARCIAL/4.5. Operaciones OLAP EN Data Warehouse]]
- [[Humano/Materias/Business Intelligence y Big Data/PRIMER PARCIAL/4.6. Mineria de datos en Data Warehouse]]
- [[Humano/Materias/Business Intelligence y Big Data/PRIMER PARCIAL/4.7. Servidores OLAP en Data Warehouse]]
- [[Humano/Materias/Business Intelligence y Big Data/PRIMER PARCIAL/4.8. Generalización de Datos en Data Warehouse]]

## Retroalimentación

Crea un comentario con `./estudiar.sh comentar`. Los comentarios se conservan fuera de esta nota para no perderlos al regenerar.
