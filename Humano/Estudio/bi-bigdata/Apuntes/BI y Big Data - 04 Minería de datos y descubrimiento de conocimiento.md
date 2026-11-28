---
origen: ia
estado: pendiente_revision_humana
perfil: estudio
materia: bi-bigdata
tipo: apunte
ejecucion: 20261126T134405-e22bcfd2
fuentes: ["Humano/Materias/Business Intelligence y Big Data/PRIMER PARCIAL/3.1. La minería de Datos Una visión Multidimensional.md", "Humano/Materias/Business Intelligence y Big Data/PRIMER PARCIAL/3.2.Evolucion de los sistemas de Bases de Datos.md", "Humano/Materias/Business Intelligence y Big Data/PRIMER PARCIAL/3.3. Procesos de Descubrimiento de Conocimientos.md", "Humano/Materias/Business Intelligence y Big Data/PRIMER PARCIAL/3.4. Tipos de Datos y Almacenamiento.md", "Humano/Materias/Business Intelligence y Big Data/PRIMER PARCIAL/3.5. Mineria de datos Multidimensionales.md", "Humano/Materias/Business Intelligence y Big Data/PRIMER PARCIAL/3.6. Tecnologías y Aplicaciones.md", "Humano/Materias/Business Intelligence y Big Data/PRIMER PARCIAL/3.7. Conceptos relacionados con la minería de datos.md", "Humano/Materias/Business Intelligence y Big Data/PRIMER PARCIAL/3.8. Desafíos y áreas de investigación.md", "Humano/Materias/Business Intelligence y Big Data/PRIMER PARCIAL/3.9. Etapas de la inteligencia de negocios.md", "Humano/Materias/Business Intelligence y Big Data/PRIMER PARCIAL/3.12. Relación BI y DM (Data Mining).md", "Humano/Materias/Business Intelligence y Big Data/PRIMER PARCIAL/3.13. BI+DM.md", "Humano/Materias/Business Intelligence y Big Data/PRIMER PARCIAL/3.14. Clasificación (segmentación Clientes f(Edad, Ingresos)).md"]
tags: [dos-cerebros, ia, apunte, bi-bigdata]
---
# Business Intelligence y Big Data · 04 Minería de datos y descubrimiento de conocimiento

> [!info] Apunte mejorado por IA
> Reescrito y ampliado a partir de tus apuntes originales (lista al final). Las secciones con ➕ añaden conocimiento que no estaba en clase. Pendiente de revisión humana.

[[Humano/Estudio/bi-bigdata/BI y Big Data - Mapa de estudio|Mapa de estudio]] · [[Humano/Estudio/bi-bigdata/Observaciones/BI y Big Data - 04 Minería de datos y descubrimiento de conocimiento - Observaciones|Observaciones]] · [[Humano/Estudio/bi-bigdata/Practicas/BI y Big Data - 04 Minería de datos y descubrimiento de conocimiento - Práctica|Práctica]] · [[Humano/Estudio/bi-bigdata/Soluciones/BI y Big Data - 04 Minería de datos y descubrimiento de conocimiento - Soluciones|Soluciones]]

## Qué es
La **minería de datos (DM)** es el proceso de **descubrir patrones interesantes** (que representan conocimiento) en grandes volúmenes de datos. Surge de la confluencia de bases de datos, estadística, aprendizaje automático y recuperación de información. Se ve con una **visión multidimensional**: qué **datos**, qué **conocimiento**, qué **tecnologías** y qué **aplicaciones**.

## ➕ Evolución de los sistemas de bases de datos
(La nota 3.2 solo tiene el título.) Archivos (60s) → bases de datos relacionales y SQL (70–80s) → data warehouse y OLAP (90s) → minería de datos → Big Data y NoSQL (2000s) → analítica en la nube e IA. Cada etapa responde al aumento de volumen y a la necesidad de analizar, no solo guardar.

## Proceso KDD (descubrimiento de conocimiento)
1. **Limpieza** (ruido, inconsistencias).
2. **Integración** de fuentes.
3. **Selección** de los datos relevantes.
4. **Transformación** a formas adecuadas (agregación, normalización).
5. **Minería** (aplicar algoritmos).
6. **Evaluación de patrones** con **medidas de interés** objetivas (soporte, confianza, precisión) o subjetivas (inesperado, útil).
7. **Presentación** del conocimiento (visualización).

## Qué datos
Bases de datos, almacenes, transacciones y tipos avanzados (texto, web, series temporales, grafos, datos espaciales), siempre que sean significativos para la aplicación. Un **almacén de datos** guarda a largo plazo datos de múltiples fuentes organizados.

## Funcionalidades

| Tarea | Pregunta | Ejemplo / técnica |
|---|---|---|
| Caracterización | ¿cómo son los clientes de X? | resumen de atributos |
| Discriminación | ¿qué distingue a A de B? | compradores frecuentes vs ocasionales |
| Patrones frecuentes y asociaciones | ¿qué se compra junto? | Apriori: «pan → mantequilla» |
| Clasificación | ¿a qué clase pertenece? | árboles de decisión, k-NN |
| Regresión | ¿qué valor numérico tendrá? | regresión lineal |
| Agrupamiento (clustering) | ¿qué grupos naturales hay? | k-means |
| Detección de atípicos | ¿qué es anómalo? | fraude con tarjetas |

La **minería multidimensional** combina estas técnicas con OLAP para minar en distintos niveles de agregación.

### ➕ Medidas de reglas de asociación
Para `A → B`: **soporte** = P(A y B); **confianza** = P(B | A). Ejemplo: de 100 tickets, 20 tienen pan y mantequilla y 40 tienen pan → soporte 20 %, confianza 50 %.

## Tecnologías, aplicaciones y desafíos
- **Tecnologías:** estadística, aprendizaje automático, bases de datos, almacenes, recuperación de información.
- **Aplicaciones:** BI, web, bioinformática, salud, finanzas, bibliotecas digitales, gobierno.
- **Desafíos:** interacción con el usuario, eficiencia y escalabilidad, diversidad de tipos de datos, ➕ privacidad y sesgo.

## BI y minería de datos
- **BI:** extrae, transforma y visualiza datos **históricos y actuales** para entender el rendimiento (¿qué pasó?).
- **DM:** descubre **patrones ocultos** con estadística y aprendizaje automático (¿qué no sabíamos?).
**Juntos (BI + DM):** la DM **enriquece** los informes de BI, **predice** comportamientos, **descubre** relaciones inesperadas y **segmenta** clientes para marketing.

## ➕ Ejemplo: segmentación de clientes por edad e ingresos
(La nota 3.14 solo tiene el título.) Con k-means (k = 3) sobre (edad, ingreso mensual): grupo A jóvenes de ingreso bajo (promos de entrada), grupo B adultos de ingreso alto (productos premium), grupo C mayores de ingreso medio (fidelización). Pasos: normalizar ambas variables (tema 07), elegir k, asignar cada cliente al centroide más cercano, recalcular centroides y repetir hasta estabilizar.

## ➕ Etapas de la inteligencia de negocios
(La nota 3.9 solo tiene el título.) Recolección → integración (ETL) → almacenamiento (DW) → análisis (OLAP, DM) → presentación (tableros) → decisión y acción → medición de resultados.

## Fuentes originales

- [[Humano/Materias/Business Intelligence y Big Data/PRIMER PARCIAL/3.1. La minería de Datos Una visión Multidimensional]]
- [[Humano/Materias/Business Intelligence y Big Data/PRIMER PARCIAL/3.2.Evolucion de los sistemas de Bases de Datos]]
- [[Humano/Materias/Business Intelligence y Big Data/PRIMER PARCIAL/3.3. Procesos de Descubrimiento de Conocimientos]]
- [[Humano/Materias/Business Intelligence y Big Data/PRIMER PARCIAL/3.4. Tipos de Datos y Almacenamiento]]
- [[Humano/Materias/Business Intelligence y Big Data/PRIMER PARCIAL/3.5. Mineria de datos Multidimensionales]]
- [[Humano/Materias/Business Intelligence y Big Data/PRIMER PARCIAL/3.6. Tecnologías y Aplicaciones]]
- [[Humano/Materias/Business Intelligence y Big Data/PRIMER PARCIAL/3.7. Conceptos relacionados con la minería de datos]]
- [[Humano/Materias/Business Intelligence y Big Data/PRIMER PARCIAL/3.8. Desafíos y áreas de investigación]]
- [[Humano/Materias/Business Intelligence y Big Data/PRIMER PARCIAL/3.9. Etapas de la inteligencia de negocios]]
- [[Humano/Materias/Business Intelligence y Big Data/PRIMER PARCIAL/3.12. Relación BI y DM (Data Mining)]]
- [[Humano/Materias/Business Intelligence y Big Data/PRIMER PARCIAL/3.13. BI+DM]]
- [[Humano/Materias/Business Intelligence y Big Data/PRIMER PARCIAL/3.14. Clasificación (segmentación Clientes f(Edad, Ingresos))]]

## Retroalimentación

Crea un comentario con `./estudiar.sh comentar`. Los comentarios se conservan fuera de esta nota para no perderlos al regenerar.
