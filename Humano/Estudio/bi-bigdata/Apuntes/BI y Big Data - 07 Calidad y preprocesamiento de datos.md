---
origen: ia
estado: pendiente_revision_humana
perfil: estudio
materia: bi-bigdata
tipo: apunte
ejecucion: 20261126T134405-e22bcfd2
fuentes: ["Humano/Materias/Business Intelligence y Big Data/PRIMER PARCIAL/5.1 La calidad de los datos.md", "Humano/Materias/Business Intelligence y Big Data/PRIMER PARCIAL/5.2. Rutinas de Limpieza de Datos.md", "Humano/Materias/Business Intelligence y Big Data/PRIMER PARCIAL/5.3. Interacción de Datos.md", "Humano/Materias/Business Intelligence y Big Data/PRIMER PARCIAL/5.4. Técnicas de Reducción de Datos.md", "Humano/Materias/Business Intelligence y Big Data/PRIMER PARCIAL/5.5. Rutinas de Transformación de Datos.md", "Humano/Materias/Business Intelligence y Big Data/PRIMER PARCIAL/5.6. Rutinas de Limpieza de Datos.md", "Humano/Materias/Business Intelligence y Big Data/PRIMER PARCIAL/5.7. Métodos de Preprocesamiento de Datos.md", "Humano/Materias/Business Intelligence y Big Data/PRIMER PARCIAL/5.8. Redefinición continua.md", "Humano/Materias/Business Intelligence y Big Data/PRIMER PARCIAL/5.9. Avanzando hacia el futuro.md", "Humano/Materias/Business Intelligence y Big Data/PRIMER PARCIAL/5.10. Desafíos futuros.md"]
tags: [dos-cerebros, ia, apunte, bi-bigdata]
---
# Business Intelligence y Big Data · 07 Calidad y preprocesamiento de datos

> [!info] Apunte mejorado por IA
> Reescrito y ampliado a partir de tus apuntes originales (lista al final). Las secciones con ➕ añaden conocimiento que no estaba en clase. Pendiente de revisión humana.

[[Humano/Estudio/bi-bigdata/BI y Big Data - Mapa de estudio|Mapa de estudio]] · [[Humano/Estudio/bi-bigdata/Observaciones/BI y Big Data - 07 Calidad y preprocesamiento de datos - Observaciones|Observaciones]] · [[Humano/Estudio/bi-bigdata/Practicas/BI y Big Data - 07 Calidad y preprocesamiento de datos - Práctica|Práctica]] · [[Humano/Estudio/bi-bigdata/Soluciones/BI y Big Data - 07 Calidad y preprocesamiento de datos - Soluciones|Soluciones]]

## Calidad de datos
Se mide en función del **uso previsto**:

| Dimensión | Pregunta | Problema típico |
|---|---|---|
| Precisión | ¿es correcto? | edad = 250 |
| Integridad (completitud) | ¿falta algo? | teléfono vacío |
| Coherencia | ¿coincide entre fuentes? | dos direcciones distintas del mismo cliente |
| Puntualidad | ¿está actualizado? | stock de la semana pasada |
| Credibilidad | ¿los usuarios confían? | |
| Interpretabilidad | ¿se entiende? | códigos sin documentar |

El **preprocesamiento** (limpieza, integración, reducción, transformación) se hace **antes de cargar** y suele consumir la mayor parte del tiempo de un proyecto de análisis.

## Limpieza
Proceso **iterativo** de dos pasos: **detectar discrepancias** y **transformar** los datos. Objetivos:
- **Valores faltantes:** ignorar el registro, completar con un valor constante, con la **media/mediana**, con la media de su clase, o predecirlo.
- **Ruido:** suavizar con **binning** (agrupar en intervalos y reemplazar por la media o los límites), regresión o detección de atípicos.
- **Atípicos:** detectar (por ejemplo, fuera de `Q1 − 1.5·IQR` a `Q3 + 1.5·IQR`) y decidir si son errores o casos reales.
- **Inconsistencias:** corregir con reglas y referencias.

➕ Ejemplo de binning por profundidad igual: precios 4, 8, 15, 21, 21, 24, 25, 28, 34 → tres bins (4, 8, 15), (21, 21, 24), (25, 28, 34) → suavizado por media: 9, 9, 9 · 22, 22, 22 · 29, 29, 29.

## Integración
Combinar fuentes en un conjunto **coherente** (la nota se titula «Interacción», errata):
- **Heterogeneidad semántica:** el mismo concepto con nombres distintos (`id_cliente` vs `cod_cli`) o el mismo nombre con significados distintos; se resuelve con **metadatos**.
- **Redundancia:** atributos derivables de otros; se detecta con **análisis de correlación** (Pearson para numéricos, χ² para categóricos).
- **Tuplas duplicadas** y **conflictos de valores** (precio en Bs y en USD).

## Reducción
Obtener una representación más pequeña que conserve la información:
1. **De dimensionalidad:** menos atributos: **PCA** (componentes principales), transformadas wavelet, selección de atributos.
2. **De numerosidad:** menos registros o representaciones compactas: modelos paramétricos (regresión), histogramas, clustering, **muestreo**.
3. **Compresión:** con o sin pérdida.

## Transformación
- **Normalización:** escalar a un rango. **Min-max:** `v' = (v − min) / (max − min)` → [0, 1]. **Z-score:** `v' = (v − μ) / σ`. **Escalado decimal:** `v / 10ʲ`.
  ➕ Ingreso 2000 con min 1000 y max 5000 → 0.25.
- **Discretización:** convertir numéricos en intervalos o conceptos (edad → joven/adulto/mayor).
- **Jerarquías de conceptos:** calle → ciudad → departamento → país; permite minar en varios niveles.

## Futuro del preprocesamiento
Área activa de investigación por el volumen y la **contaminación** de los datos; se espera mejora continua de técnicas, adopción de **buenas prácticas**, automatización e impacto en muchas industrias. Desafíos: datos inconsistentes masivos, **granularidad** adecuada, interpretación precisa.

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
