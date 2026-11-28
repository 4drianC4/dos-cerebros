---
origen: ia
estado: pendiente_revision_humana
perfil: estudio
materia: bi-bigdata
tipo: observaciones
ejecucion: 20261126T134405-e22bcfd2
fuentes: ["Humano/Materias/Business Intelligence y Big Data/SEGUNDO PARCIAL/8. Introducción a MapReduce.md"]
tags: [dos-cerebros, ia, observaciones, bi-bigdata]
---
# Business Intelligence y Big Data · 09 MapReduce · Observaciones

> [!warning] Propuesta de IA
> Pendiente de revisión humana. No sustituye las fuentes ni acredita dominio.

[[Humano/Estudio/bi-bigdata/BI y Big Data - Mapa de estudio|Mapa de estudio]] · [[Humano/Estudio/bi-bigdata/Apuntes/BI y Big Data - 09 MapReduce|Apunte]] · [[Humano/Estudio/bi-bigdata/Practicas/BI y Big Data - 09 MapReduce - Práctica|Práctica]] · [[Humano/Estudio/bi-bigdata/Soluciones/BI y Big Data - 09 MapReduce - Soluciones|Soluciones]]

## Ideas clave
- Modelo de programación para procesar datos masivos **en paralelo** sobre un clúster.
- **Map:** recibe un registro y emite pares `(clave, valor)`. **Shuffle y sort:** agrupa todos los valores con la misma clave. **Reduce:** combina los valores de cada clave en un resultado.
- **Combiner:** reduce local (en el nodo del map) para disminuir el tráfico de red; solo vale si la operación es asociativa y conmutativa (suma, máximo).
- Ventajas: escalabilidad, tolerancia a fallos (las tareas fallidas se reejecutan), localidad de datos (el cómputo va a donde están los datos).
- Limitaciones: mucha escritura a disco entre etapas; poco adecuado para algoritmos iterativos y tiempo real (Spark lo mejora con procesamiento en memoria).

## Confusiones y errores frecuentes
- Usar un combiner para calcular promedios directamente (el promedio de promedios no es el promedio); hay que emitir (suma, conteo).
- Pensar que map y reduce se ejecutan en una sola máquina.
- Olvidar que la clave intermedia decide qué se agrupa.

## Lo que el original deja flojo
El ejemplo de contar palabras está en el material; el apunte añadió más diseños. Practica diseñando funciones map y reduce.

## Conexiones
- Tema 10: Hadoop ejecuta MapReduce sobre HDFS con YARN.
- Tema 11: Hive y Pig traducen consultas a trabajos MapReduce (o Tez/Spark).

## Autoevaluación rápida
1. ¿Qué hace la fase shuffle?
2. ¿Cuándo se puede usar un combiner?
3. ¿Por qué MapReduce es lento para algoritmos iterativos?

## Fuentes originales

- [[Humano/Materias/Business Intelligence y Big Data/SEGUNDO PARCIAL/8. Introducción a MapReduce]]

## Retroalimentación

Crea un comentario con `./estudiar.sh comentar`. Los comentarios se conservan fuera de esta nota para no perderlos al regenerar.
