---
origen: ia
estado: pendiente_revision_humana
perfil: estudio
materia: bi-bigdata
tipo: apunte
ejecucion: 20261126T134405-e22bcfd2
fuentes: ["Humano/Materias/Business Intelligence y Big Data/PRIMER PARCIAL/3.11. OLAP (Online Analytical Processing).md", "Humano/Materias/Business Intelligence y Big Data/PRIMER PARCIAL/4.5. Operaciones OLAP EN Data Warehouse.md", "Humano/Materias/Business Intelligence y Big Data/PRIMER PARCIAL/4.6. Mineria de datos en Data Warehouse.md", "Humano/Materias/Business Intelligence y Big Data/PRIMER PARCIAL/4.7. Servidores OLAP en Data Warehouse.md", "Humano/Materias/Business Intelligence y Big Data/PRIMER PARCIAL/4.8. Generalización de Datos en Data Warehouse.md"]
tags: [dos-cerebros, ia, apunte, bi-bigdata]
---
# Business Intelligence y Big Data · 06 OLAP - operaciones, servidores y generalización

> [!info] Apunte mejorado por IA
> Reescrito y ampliado a partir de tus apuntes originales (lista al final). Las secciones con ➕ añaden conocimiento que no estaba en clase. Pendiente de revisión humana.

[[Humano/Estudio/bi-bigdata/BI y Big Data - Mapa de estudio|Mapa de estudio]] · [[Humano/Estudio/bi-bigdata/Observaciones/BI y Big Data - 06 OLAP - operaciones, servidores y generalización - Observaciones|Observaciones]] · [[Humano/Estudio/bi-bigdata/Practicas/BI y Big Data - 06 OLAP - operaciones, servidores y generalización - Práctica|Práctica]] · [[Humano/Estudio/bi-bigdata/Soluciones/BI y Big Data - 06 OLAP - operaciones, servidores y generalización - Soluciones|Soluciones]]

## OLAP
**Procesamiento analítico en línea:** consultar el cubo multidimensional de forma interactiva y rápida, cambiando de nivel de detalle y de perspectiva.

## Operaciones

| Operación | Qué hace | Ejemplo sobre ventas |
|---|---|---|
| **Roll-up** (subir) | agrega a un nivel superior de la jerarquía o quita una dimensión | de ventas por día a ventas por mes |
| **Drill-down** (descender, desglosar) | pasa a mayor detalle | de año a trimestre a mes |
| **Slice** (cortar) | fija **un** valor de una dimensión → subcubo de una dimensión menos | solo el año 2024 |
| **Dice** | selecciona un rango en **varias** dimensiones | 2023–2024, Cochabamba y La Paz, categoría bebidas |
| **Pivot** (rotar) | reorienta los ejes para ver otra perspectiva | productos en filas y meses en columnas, o al revés |
| ➕ Drill-across / drill-through | cruzar a otra tabla de hechos / bajar hasta los registros fuente | |

➕ Ejemplo numérico: ventas mensuales de enero 100, febrero 120, marzo 80 → **roll-up** a trimestre: 300. **Drill-down** de Q1 devuelve los tres meses.

## Servidores OLAP

| Tipo | Almacenamiento | Ventaja | Desventaja |
|---|---|---|---|
| **ROLAP** | base relacional extendida (tablas estrella) | escala a grandes volúmenes, usa SQL | consultas más lentas |
| **MOLAP** | matrices multidimensionales precalculadas | consultas muy rápidas | más espacio, problemas con cubos dispersos |
| ➕ **HOLAP** | detalle en relacional, agregados en multidimensional | equilibrio | más complejo |

## Indexación
- **Índices de mapa de bits:** un vector de bits por valor de un atributo (por ejemplo, ciudad). Las uniones, agregaciones y comparaciones se reducen a operaciones de bits (AND, OR), muy rápidas en atributos con pocos valores.
- **Índices de unión (join index):** registran qué filas de dos o más tablas se combinan (hecho ↔ dimensión), evitando calcular la unión en cada consulta.

➕ Ejemplo de mapa de bits para ciudad en 5 filas: Cbba = 10010, LPZ = 01001, SCZ = 00100. «Cbba o SCZ» = 10110.

## ➕ Materialización de cubos
Precalcular **agregados** (cuboides) acelera las consultas. Con n dimensiones sin jerarquías hay **2ⁿ cuboides** posibles (con 3 dimensiones: 8, desde el total general hasta el detalle completo). Se elige materializar solo los más usados.

## Minería en el data warehouse
El DW se usa para **procesamiento de información** (consultas, informes), **análisis** OLAP y **minería de datos** multidimensional (OLAM): minar sobre el cubo en distintos niveles.

## Generalización de datos
Resumir datos de bajo nivel en conceptos de alto nivel:
- **Agregación basada en cubos** (roll-up precalculado).
- **Inducción orientada a atributos** (la nota dice «introducción»): reemplazar valores por conceptos superiores (edad 23 → «joven»; ciudad → país) y fusionar registros iguales, contando cuántos representa cada uno.
- **Descripción de conceptos:** presentar las propiedades generales de un grupo (caracterización) o sus diferencias con otro (discriminación).

## Fuentes originales

- [[Humano/Materias/Business Intelligence y Big Data/PRIMER PARCIAL/3.11. OLAP (Online Analytical Processing)]]
- [[Humano/Materias/Business Intelligence y Big Data/PRIMER PARCIAL/4.5. Operaciones OLAP EN Data Warehouse]]
- [[Humano/Materias/Business Intelligence y Big Data/PRIMER PARCIAL/4.6. Mineria de datos en Data Warehouse]]
- [[Humano/Materias/Business Intelligence y Big Data/PRIMER PARCIAL/4.7. Servidores OLAP en Data Warehouse]]
- [[Humano/Materias/Business Intelligence y Big Data/PRIMER PARCIAL/4.8. Generalización de Datos en Data Warehouse]]

## Retroalimentación

Crea un comentario con `./estudiar.sh comentar`. Los comentarios se conservan fuera de esta nota para no perderlos al regenerar.
