---
origen: ia
estado: pendiente_revision_humana
perfil: estudio
materia: bi-bigdata
tipo: observaciones
ejecucion: 20261126T134405-e22bcfd2
fuentes: ["Humano/Materias/Business Intelligence y Big Data/PRIMER PARCIAL/3.1. La minería de Datos Una visión Multidimensional.md", "Humano/Materias/Business Intelligence y Big Data/PRIMER PARCIAL/3.2.Evolucion de los sistemas de Bases de Datos.md", "Humano/Materias/Business Intelligence y Big Data/PRIMER PARCIAL/3.3. Procesos de Descubrimiento de Conocimientos.md", "Humano/Materias/Business Intelligence y Big Data/PRIMER PARCIAL/3.4. Tipos de Datos y Almacenamiento.md", "Humano/Materias/Business Intelligence y Big Data/PRIMER PARCIAL/3.5. Mineria de datos Multidimensionales.md", "Humano/Materias/Business Intelligence y Big Data/PRIMER PARCIAL/3.6. Tecnologías y Aplicaciones.md", "Humano/Materias/Business Intelligence y Big Data/PRIMER PARCIAL/3.7. Conceptos relacionados con la minería de datos.md", "Humano/Materias/Business Intelligence y Big Data/PRIMER PARCIAL/3.8. Desafíos y áreas de investigación.md", "Humano/Materias/Business Intelligence y Big Data/PRIMER PARCIAL/3.9. Etapas de la inteligencia de negocios.md", "Humano/Materias/Business Intelligence y Big Data/PRIMER PARCIAL/3.12. Relación BI y DM (Data Mining).md", "Humano/Materias/Business Intelligence y Big Data/PRIMER PARCIAL/3.13. BI+DM.md", "Humano/Materias/Business Intelligence y Big Data/PRIMER PARCIAL/3.14. Clasificación (segmentación Clientes f(Edad, Ingresos)).md"]
tags: [dos-cerebros, ia, observaciones, bi-bigdata]
---
# Business Intelligence y Big Data · 04 Minería de datos y descubrimiento de conocimiento · Observaciones

> [!warning] Propuesta de IA
> Pendiente de revisión humana. No sustituye las fuentes ni acredita dominio.

[[Humano/Estudio/bi-bigdata/BI y Big Data - Mapa de estudio|Mapa de estudio]] · [[Humano/Estudio/bi-bigdata/Apuntes/BI y Big Data - 04 Minería de datos y descubrimiento de conocimiento|Apunte]] · [[Humano/Estudio/bi-bigdata/Practicas/BI y Big Data - 04 Minería de datos y descubrimiento de conocimiento - Práctica|Práctica]] · [[Humano/Estudio/bi-bigdata/Soluciones/BI y Big Data - 04 Minería de datos y descubrimiento de conocimiento - Soluciones|Soluciones]]

## Ideas clave
- **Minería de datos:** descubrir patrones interesantes, útiles y no triviales en grandes volúmenes de datos. Es una etapa del **KDD**.
- KDD: limpieza → integración → selección → transformación → **minería** → evaluación de patrones → presentación del conocimiento.
- Funcionalidades: caracterización y discriminación, **reglas de asociación**, **clasificación** y predicción (supervisadas), **agrupamiento** (no supervisado), detección de **valores atípicos**, análisis de tendencias.
- Medidas de asociación `X → Y`: **soporte** = P(X ∪ Y), **confianza** = P(Y | X), **lift** = confianza / P(Y) (> 1 indica asociación positiva).

## Confusiones y errores frecuentes
- Confundir clasificación (clases conocidas) con agrupamiento (grupos por descubrir).
- Aceptar una regla por su confianza alta sin mirar el lift: si Y es muy frecuente, la regla puede no aportar nada.
- Creer que correlación implica causalidad.

## Lo que el original deja flojo
El material describe funcionalidades sin calcularlas; las medidas de asociación y el ejemplo de segmentación los añadió el apunte.

## Conexiones
- Tema 07: preprocesamiento = primeras etapas del KDD.
- Tema 06: minería sobre el data warehouse (OLAM).
- IA 2: los algoritmos de clasificación y agrupamiento.

## Autoevaluación rápida
1. ¿En qué etapa del KDD está la minería?
2. ¿Qué indica un lift menor que 1?
3. ¿Agrupar clientes por comportamiento es clasificación o agrupamiento?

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
