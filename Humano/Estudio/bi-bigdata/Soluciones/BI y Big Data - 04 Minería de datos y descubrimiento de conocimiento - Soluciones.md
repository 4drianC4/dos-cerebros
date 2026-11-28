---
origen: ia
estado: pendiente_revision_humana
perfil: estudio
materia: bi-bigdata
tipo: soluciones
ejecucion: 20261126T134405-e22bcfd2
fuentes: ["Humano/Materias/Business Intelligence y Big Data/PRIMER PARCIAL/3.1. La minería de Datos Una visión Multidimensional.md", "Humano/Materias/Business Intelligence y Big Data/PRIMER PARCIAL/3.2.Evolucion de los sistemas de Bases de Datos.md", "Humano/Materias/Business Intelligence y Big Data/PRIMER PARCIAL/3.3. Procesos de Descubrimiento de Conocimientos.md", "Humano/Materias/Business Intelligence y Big Data/PRIMER PARCIAL/3.4. Tipos de Datos y Almacenamiento.md", "Humano/Materias/Business Intelligence y Big Data/PRIMER PARCIAL/3.5. Mineria de datos Multidimensionales.md", "Humano/Materias/Business Intelligence y Big Data/PRIMER PARCIAL/3.6. Tecnologías y Aplicaciones.md", "Humano/Materias/Business Intelligence y Big Data/PRIMER PARCIAL/3.7. Conceptos relacionados con la minería de datos.md", "Humano/Materias/Business Intelligence y Big Data/PRIMER PARCIAL/3.8. Desafíos y áreas de investigación.md", "Humano/Materias/Business Intelligence y Big Data/PRIMER PARCIAL/3.9. Etapas de la inteligencia de negocios.md", "Humano/Materias/Business Intelligence y Big Data/PRIMER PARCIAL/3.12. Relación BI y DM (Data Mining).md", "Humano/Materias/Business Intelligence y Big Data/PRIMER PARCIAL/3.13. BI+DM.md", "Humano/Materias/Business Intelligence y Big Data/PRIMER PARCIAL/3.14. Clasificación (segmentación Clientes f(Edad, Ingresos)).md"]
tags: [dos-cerebros, ia, soluciones, bi-bigdata]
---
# Business Intelligence y Big Data · 04 Minería de datos y descubrimiento de conocimiento · Soluciones

> [!warning] Propuesta de IA
> Pendiente de revisión humana. No sustituye las fuentes ni acredita dominio.

[[Humano/Estudio/bi-bigdata/BI y Big Data - Mapa de estudio|Mapa de estudio]] · [[Humano/Estudio/bi-bigdata/Apuntes/BI y Big Data - 04 Minería de datos y descubrimiento de conocimiento|Apunte]] · [[Humano/Estudio/bi-bigdata/Observaciones/BI y Big Data - 04 Minería de datos y descubrimiento de conocimiento - Observaciones|Observaciones]] · [[Humano/Estudio/bi-bigdata/Practicas/BI y Big Data - 04 Minería de datos y descubrimiento de conocimiento - Práctica|Práctica]]

### Solución P1
1. **Limpieza:** ruido e inconsistencias. 2. **Integración:** unir fuentes. 3. **Selección:** datos relevantes para la tarea. 4. **Transformación:** agregación, normalización. 5. **Minería:** aplicar algoritmos. 6. **Evaluación:** quedarse con los patrones interesantes. 7. **Presentación:** visualizar y comunicar.

### Solución P2
a) clasificación · b) agrupamiento · c) reglas de asociación · d) detección de atípicos (o clasificación si hay casos etiquetados) · e) predicción numérica (regresión).

### Solución P3
a) `{pañales, cerveza}` aparece en T2, T3, T4 → soporte **3/5 = 0,6**. Pañales aparece en 4 → confianza **3/4 = 0,75**. P(cerveza) = 3/5 → lift **0,75 / 0,6 = 1,25** (asociación positiva).
b) `{leche, pañales, cerveza}` en T3, T4 → soporte **0,4**. `{leche, pañales}` en T3, T4, T5 → confianza **2/3 ≈ 0,67**. Lift **0,67 / 0,6 ≈ 1,11**.

### Solución P4
Lift = `0,9 / 0,92 ≈ 0,98` < 1: comprar café **no aumenta** la probabilidad de comprar azúcar (incluso la reduce un poco). La confianza alta solo refleja que casi todos compran azúcar. No es útil.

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
