---
origen: ia
estado: pendiente_revision_humana
perfil: estudio
materia: bi-bigdata
tipo: practica
ejecucion: 20261126T134405-e22bcfd2
fuentes: ["Humano/Materias/Business Intelligence y Big Data/PRIMER PARCIAL/3.11. OLAP (Online Analytical Processing).md", "Humano/Materias/Business Intelligence y Big Data/PRIMER PARCIAL/4.5. Operaciones OLAP EN Data Warehouse.md", "Humano/Materias/Business Intelligence y Big Data/PRIMER PARCIAL/4.6. Mineria de datos en Data Warehouse.md", "Humano/Materias/Business Intelligence y Big Data/PRIMER PARCIAL/4.7. Servidores OLAP en Data Warehouse.md", "Humano/Materias/Business Intelligence y Big Data/PRIMER PARCIAL/4.8. Generalización de Datos en Data Warehouse.md"]
tags: [dos-cerebros, ia, practica, bi-bigdata]
---
# Business Intelligence y Big Data · 06 OLAP - operaciones, servidores y generalización · Práctica

> [!warning] Propuesta de IA
> Pendiente de revisión humana. No sustituye las fuentes ni acredita dominio.

[[Humano/Estudio/bi-bigdata/BI y Big Data - Mapa de estudio|Mapa de estudio]] · [[Humano/Estudio/bi-bigdata/Apuntes/BI y Big Data - 06 OLAP - operaciones, servidores y generalización|Apunte]] · [[Humano/Estudio/bi-bigdata/Observaciones/BI y Big Data - 06 OLAP - operaciones, servidores y generalización - Observaciones|Observaciones]] · [[Humano/Estudio/bi-bigdata/Soluciones/BI y Big Data - 06 OLAP - operaciones, servidores y generalización - Soluciones|Soluciones]]

Resuelve sin mirar el apunte. Niveles: ● recordar · ●● aplicar · ●●● analizar.

### P1 · ●● Operaciones
Cubo de ventas con dimensiones tiempo (día < mes < trimestre < año), producto (producto < categoría) y lugar (sucursal < ciudad). Nombra la operación: (a) de ventas por mes a ventas por año; (b) solo las ventas de 2025; (c) ventas de bebidas y lácteos en La Paz y Cochabamba durante el primer trimestre; (d) de ventas por ciudad a ventas por sucursal; (e) poner productos en filas y ciudades en columnas.
[[Humano/Estudio/bi-bigdata/Soluciones/BI y Big Data - 06 OLAP - operaciones, servidores y generalización - Soluciones#Solución P1|Ver solución]]

### P2 · ●● Cuboides
Calcula el número de cuboides (a) de un cubo de 4 dimensiones sin jerarquías; (b) del cubo de P1 (tiempo con 4 niveles, producto con 2, lugar con 2).
[[Humano/Estudio/bi-bigdata/Soluciones/BI y Big Data - 06 OLAP - operaciones, servidores y generalización - Soluciones#Solución P2|Ver solución]]

### P3 · ●● Servidores
Compara ROLAP, MOLAP y HOLAP en velocidad, espacio y escalabilidad. ¿Cuál elegirías para 20 años de transacciones de un banco grande?
[[Humano/Estudio/bi-bigdata/Soluciones/BI y Big Data - 06 OLAP - operaciones, servidores y generalización - Soluciones#Solución P3|Ver solución]]

### P4 · ●●● Índice de mapa de bits
Para la columna `ciudad` con valores [LP, CB, LP, SC, CB, LP], construye el índice de mapa de bits y muestra cómo responde «ciudad = LP o ciudad = SC».
[[Humano/Estudio/bi-bigdata/Soluciones/BI y Big Data - 06 OLAP - operaciones, servidores y generalización - Soluciones#Solución P4|Ver solución]]

## Fuentes originales

- [[Humano/Materias/Business Intelligence y Big Data/PRIMER PARCIAL/3.11. OLAP (Online Analytical Processing)]]
- [[Humano/Materias/Business Intelligence y Big Data/PRIMER PARCIAL/4.5. Operaciones OLAP EN Data Warehouse]]
- [[Humano/Materias/Business Intelligence y Big Data/PRIMER PARCIAL/4.6. Mineria de datos en Data Warehouse]]
- [[Humano/Materias/Business Intelligence y Big Data/PRIMER PARCIAL/4.7. Servidores OLAP en Data Warehouse]]
- [[Humano/Materias/Business Intelligence y Big Data/PRIMER PARCIAL/4.8. Generalización de Datos en Data Warehouse]]

## Retroalimentación

Crea un comentario con `./estudiar.sh comentar`. Los comentarios se conservan fuera de esta nota para no perderlos al regenerar.
