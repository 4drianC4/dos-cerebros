---
origen: ia
estado: pendiente_revision_humana
perfil: estudio
materia: bi-bigdata
tipo: observaciones
ejecucion: 20261126T134405-e22bcfd2
fuentes: ["Humano/Materias/Business Intelligence y Big Data/PRIMER PARCIAL/3.11. OLAP (Online Analytical Processing).md", "Humano/Materias/Business Intelligence y Big Data/PRIMER PARCIAL/4.5. Operaciones OLAP EN Data Warehouse.md", "Humano/Materias/Business Intelligence y Big Data/PRIMER PARCIAL/4.6. Mineria de datos en Data Warehouse.md", "Humano/Materias/Business Intelligence y Big Data/PRIMER PARCIAL/4.7. Servidores OLAP en Data Warehouse.md", "Humano/Materias/Business Intelligence y Big Data/PRIMER PARCIAL/4.8. Generalización de Datos en Data Warehouse.md"]
tags: [dos-cerebros, ia, observaciones, bi-bigdata]
---
# Business Intelligence y Big Data · 06 OLAP - operaciones, servidores y generalización · Observaciones

> [!warning] Propuesta de IA
> Pendiente de revisión humana. No sustituye las fuentes ni acredita dominio.

[[Humano/Estudio/bi-bigdata/BI y Big Data - Mapa de estudio|Mapa de estudio]] · [[Humano/Estudio/bi-bigdata/Apuntes/BI y Big Data - 06 OLAP - operaciones, servidores y generalización|Apunte]] · [[Humano/Estudio/bi-bigdata/Practicas/BI y Big Data - 06 OLAP - operaciones, servidores y generalización - Práctica|Práctica]] · [[Humano/Estudio/bi-bigdata/Soluciones/BI y Big Data - 06 OLAP - operaciones, servidores y generalización - Soluciones|Soluciones]]

## Ideas clave
- El **cubo** organiza las medidas por dimensiones. Operaciones: **roll-up** (subir en la jerarquía o quitar una dimensión), **drill-down** (bajar), **slice** (fijar una dimensión en un valor), **dice** (subcubo con condiciones en varias dimensiones), **pivot** (rotar ejes).
- Servidores: **ROLAP** (sobre tablas relacionales), **MOLAP** (arreglos multidimensionales, más rápidos, más espacio), **HOLAP** (híbrido).
- Con `n` dimensiones sin jerarquías hay `2ⁿ` **cuboides**; con jerarquías de `Lᵢ` niveles, `∏ (Lᵢ + 1)`. **Materializar** todos es costoso: se eligen algunos.
- Índices de **mapa de bits** e índices de unión aceleran las consultas.
- **Generalización:** resumir datos subiendo a conceptos más altos (inducción orientada a atributos).

## Confusiones y errores frecuentes
- Confundir slice (una dimensión fija) con dice (rango en varias).
- Creer que roll-up solo «suma»: agrega con la función de la medida (suma, promedio, conteo).
- Olvidar el «+1» del nivel «todo» al contar cuboides.

## Lo que el original deja flojo
La materialización de cubos la añadió el apunte. Practica las operaciones sobre un cubo concreto.

## Conexiones
- Tema 05: el modelo multidimensional. Tema 04: minería sobre el cubo.

## Autoevaluación rápida
1. ¿Qué operación pasa de ventas por mes a ventas por trimestre?
2. ¿Cuántos cuboides tiene un cubo de 3 dimensiones sin jerarquías?
3. ¿Qué ventaja tiene MOLAP sobre ROLAP?

## Fuentes originales

- [[Humano/Materias/Business Intelligence y Big Data/PRIMER PARCIAL/3.11. OLAP (Online Analytical Processing)]]
- [[Humano/Materias/Business Intelligence y Big Data/PRIMER PARCIAL/4.5. Operaciones OLAP EN Data Warehouse]]
- [[Humano/Materias/Business Intelligence y Big Data/PRIMER PARCIAL/4.6. Mineria de datos en Data Warehouse]]
- [[Humano/Materias/Business Intelligence y Big Data/PRIMER PARCIAL/4.7. Servidores OLAP en Data Warehouse]]
- [[Humano/Materias/Business Intelligence y Big Data/PRIMER PARCIAL/4.8. Generalización de Datos en Data Warehouse]]

## Retroalimentación

Crea un comentario con `./estudiar.sh comentar`. Los comentarios se conservan fuera de esta nota para no perderlos al regenerar.
