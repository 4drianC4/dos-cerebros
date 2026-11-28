---
origen: ia
estado: pendiente_revision_humana
perfil: estudio
materia: auditoria
tipo: apunte
ejecucion: 20261126T134049-551dd109
fuentes: ["Humano/Materias/Apuntes Evaluación y Auditoría/Evaluación y Auditoría.md", "Humano/Materias/Apuntes Evaluación y Auditoría/1. Introducción.md", "Humano/Materias/Apuntes Evaluación y Auditoría/1.2 Introducción.md"]
tags: [dos-cerebros, ia, apunte, auditoria]
---
# Evaluación y Auditoría de Sistemas · 01 Evaluación de sistemas, métricas y calidad

> [!info] Apunte mejorado por IA
> Reescrito y ampliado a partir de tus apuntes originales (lista al final). Las secciones con ➕ añaden conocimiento que no estaba en clase. Pendiente de revisión humana.

[[Humano/Estudio/auditoria/Auditoría - Mapa de estudio|Mapa de estudio]] · [[Humano/Estudio/auditoria/Observaciones/Auditoría - 01 Evaluación de sistemas, métricas y calidad - Observaciones|Observaciones]] · [[Humano/Estudio/auditoria/Practicas/Auditoría - 01 Evaluación de sistemas, métricas y calidad - Práctica|Práctica]] · [[Humano/Estudio/auditoria/Soluciones/Auditoría - 01 Evaluación de sistemas, métricas y calidad - Soluciones|Soluciones]]

## La materia en dos partes
- **Evaluación de sistemas:** pruebas (testing), estrategias de evaluación, diseño, ejecución y documentación de pruebas, automatización.
- **Auditoría de sistemas de información (ASI):** normas y regulaciones, metodología (planificación, ejecución, dictamen), control interno informático, COBIT, técnicas y herramientas (tema 07).

## Objetividad
La actividad principal es desarrollar software que **cubra los requerimientos** del usuario. Para evaluarlo hay que evitar palabras **subjetivas** («mejor», «bueno»): la pregunta «¿qué tan bueno es?» no se puede responder. Se reemplaza por preguntas medibles: «¿qué porcentaje de transacciones termina sin error?», «¿cuál es el tiempo medio de respuesta?», «¿cuántos defectos por cada mil líneas?».

## Evaluación
**Evaluar** es calcular o valorar algo; emitir un juicio exige **conocimiento e información** del objeto evaluado.

**Objetivos al evaluar sistemas informáticos:**
1. Identificar fallos.
2. Comparar sistemas de información entre sí.
3. Determinar el impacto de una nueva característica.

**Elementos clave** (para no tener problemas en una auditoría):
1. **Objetivos:** qué se quiere evaluar.
2. **Producto o subproducto** evaluado.
3. **Herramientas y criterios:** los parámetros que rigen la evaluación.
4. **Resultados.**
5. **Solución** o recomendaciones.

## Métricas y medición
- **Métrica de software:** medida que permite ver el progreso y ajustar planes.
- **Medición:** asignar símbolos (números) a un **atributo** de una **entidad** mediante **reglas**.

| Entidad | Atributo | Regla |
|---|---|---|
| programa en C++ (código fuente) | complejidad | complejidad ciclomática de McCabe (tema 04) |
| ➕ API | tiempo de respuesta | milisegundos desde la petición hasta la respuesta (percentil 95) |
| ➕ proceso de pruebas | eficacia | defectos encontrados en pruebas / defectos totales |

> [!warning] Corrección
> El apunte pone como regla para medir complejidad la notación Big O. Big O mide la **complejidad computacional** (cómo crece el tiempo con la entrada); la complejidad **estructural** de un programa se mide con métricas como **McCabe** o líneas de código.

➕ **Tipos de métricas:** de **producto** (tamaño, complejidad, defectos), de **proceso** (tiempo de corrección, productividad) y de **proyecto** (costo, cronograma). ➕ El enfoque **GQM** (*goal–question–metric*) parte de un objetivo, formula preguntas y solo entonces elige métricas.

## Calidad de software
**ISO/IEC 9126:** la totalidad de características de un producto de software que le confieren la aptitud de **satisfacer necesidades explícitas e implícitas**.

➕ La norma vigente es **ISO/IEC 25010** (familia SQuaRE), con ocho características: adecuación funcional, eficiencia de desempeño, compatibilidad, **usabilidad**, fiabilidad, seguridad, mantenibilidad y portabilidad (y un modelo de **calidad en uso**: efectividad, eficiencia, satisfacción, ausencia de riesgo, cobertura de contexto).

## Organización histórica de la materia
Primer parcial: examen escrito 80 % + prácticas 20 % (testing, automatización). Segundo parcial: examen 70 % + prácticas 30 % (auditoría de control interno informático). Referencia profesional: **ISACA** (certificación CISA, marco COBIT).

## Fuentes originales

- [[Humano/Materias/Apuntes Evaluación y Auditoría/Evaluación y Auditoría]]
- [[Humano/Materias/Apuntes Evaluación y Auditoría/1. Introducción]]
- [[Humano/Materias/Apuntes Evaluación y Auditoría/1.2 Introducción]]

## Retroalimentación

Crea un comentario con `./estudiar.sh comentar`. Los comentarios se conservan fuera de esta nota para no perderlos al regenerar.
