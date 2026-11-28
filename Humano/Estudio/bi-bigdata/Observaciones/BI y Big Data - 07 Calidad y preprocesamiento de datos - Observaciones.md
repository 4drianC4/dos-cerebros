---
origen: ia
estado: pendiente_revision_humana
perfil: estudio
materia: bi-bigdata
tipo: observaciones
ejecucion: 20261126T134405-e22bcfd2
fuentes: ["Humano/Materias/Business Intelligence y Big Data/PRIMER PARCIAL/5.1 La calidad de los datos.md", "Humano/Materias/Business Intelligence y Big Data/PRIMER PARCIAL/5.2. Rutinas de Limpieza de Datos.md", "Humano/Materias/Business Intelligence y Big Data/PRIMER PARCIAL/5.3. Interacción de Datos.md", "Humano/Materias/Business Intelligence y Big Data/PRIMER PARCIAL/5.4. Técnicas de Reducción de Datos.md", "Humano/Materias/Business Intelligence y Big Data/PRIMER PARCIAL/5.5. Rutinas de Transformación de Datos.md", "Humano/Materias/Business Intelligence y Big Data/PRIMER PARCIAL/5.6. Rutinas de Limpieza de Datos.md", "Humano/Materias/Business Intelligence y Big Data/PRIMER PARCIAL/5.7. Métodos de Preprocesamiento de Datos.md", "Humano/Materias/Business Intelligence y Big Data/PRIMER PARCIAL/5.8. Redefinición continua.md", "Humano/Materias/Business Intelligence y Big Data/PRIMER PARCIAL/5.9. Avanzando hacia el futuro.md", "Humano/Materias/Business Intelligence y Big Data/PRIMER PARCIAL/5.10. Desafíos futuros.md"]
tags: [dos-cerebros, ia, observaciones, bi-bigdata]
---
# Business Intelligence y Big Data · 07 Calidad y preprocesamiento de datos · Observaciones

> [!warning] Propuesta de IA
> Pendiente de revisión humana. No sustituye las fuentes ni acredita dominio.

[[Humano/Estudio/bi-bigdata/BI y Big Data - Mapa de estudio|Mapa de estudio]] · [[Humano/Estudio/bi-bigdata/Apuntes/BI y Big Data - 07 Calidad y preprocesamiento de datos|Apunte]] · [[Humano/Estudio/bi-bigdata/Practicas/BI y Big Data - 07 Calidad y preprocesamiento de datos - Práctica|Práctica]] · [[Humano/Estudio/bi-bigdata/Soluciones/BI y Big Data - 07 Calidad y preprocesamiento de datos - Soluciones|Soluciones]]

## Ideas clave
- Dimensiones de calidad: **exactitud**, **completitud**, **consistencia**, **actualidad**, credibilidad e interpretabilidad.
- **Limpieza:** valores faltantes (ignorar la fila, imputar media/mediana/moda, predecir), ruido (binning, regresión, atípicos) e inconsistencias.
- **Integración:** unir fuentes resolviendo conflictos de esquema, identidad de entidades y **redundancia** (detectada con correlación o χ²).
- **Reducción:** menos atributos (selección, PCA) o menos filas (muestreo, agregación) conservando la información.
- **Transformación:** normalización (min-max, z-score, escalado decimal), discretización y construcción de atributos.

## Confusiones y errores frecuentes
- Imputar con la media una variable muy asimétrica (mejor la mediana).
- Normalizar con min-max cuando hay atípicos extremos (comprimen el resto de los valores).
- Eliminar filas con faltantes sin revisar si el faltante tiene un patrón.

## Lo que el original deja flojo
El material describe las tareas; faltan cálculos. La práctica incluye normalización y binning numéricos.

## Conexiones
- Tema 04: primeras etapas del KDD. Tema 02: la T de ETL.

## Autoevaluación rápida
1. ¿Cuándo conviene imputar con la mediana?
2. ¿Qué rango produce la normalización min-max?
3. ¿Qué es la redundancia en la integración?

## Fuentes originales

- [[Humano/Materias/Business Intelligence y Big Data/PRIMER PARCIAL/5.1 La calidad de los datos]]
- [[Humano/Materias/Business Intelligence y Big Data/PRIMER PARCIAL/5.2. Rutinas de Limpieza de Datos]]
- [[Humano/Materias/Business Intelligence y Big Data/PRIMER PARCIAL/5.3. Interacción de Datos]]
- [[Humano/Materias/Business Intelligence y Big Data/PRIMER PARCIAL/5.4. Técnicas de Reducción de Datos]]
- [[Humano/Materias/Business Intelligence y Big Data/PRIMER PARCIAL/5.5. Rutinas de Transformación de Datos]]
- [[Humano/Materias/Business Intelligence y Big Data/PRIMER PARCIAL/5.6. Rutinas de Limpieza de Datos]]
- [[Humano/Materias/Business Intelligence y Big Data/PRIMER PARCIAL/5.7. Métodos de Preprocesamiento de Datos]]
- [[Humano/Materias/Business Intelligence y Big Data/PRIMER PARCIAL/5.8. Redefinición continua]]
- [[Humano/Materias/Business Intelligence y Big Data/PRIMER PARCIAL/5.9. Avanzando hacia el futuro]]
- [[Humano/Materias/Business Intelligence y Big Data/PRIMER PARCIAL/5.10. Desafíos futuros]]

## Retroalimentación

Crea un comentario con `./estudiar.sh comentar`. Los comentarios se conservan fuera de esta nota para no perderlos al regenerar.
