---
origen: ia
estado: pendiente_revision_humana
perfil: estudio
materia: bi-bigdata
tipo: observaciones
ejecucion: 20261126T134405-e22bcfd2
fuentes: ["Humano/Materias/Business Intelligence y Big Data/SEGUNDO PARCIAL/11. Hive para Big Data.md", "Humano/Materias/Business Intelligence y Big Data/SEGUNDO PARCIAL/12. Apache Pig.md"]
tags: [dos-cerebros, ia, observaciones, bi-bigdata]
---
# Business Intelligence y Big Data · 11 Hive y Pig · Observaciones

> [!warning] Propuesta de IA
> Pendiente de revisión humana. No sustituye las fuentes ni acredita dominio.

[[Humano/Estudio/bi-bigdata/BI y Big Data - Mapa de estudio|Mapa de estudio]] · [[Humano/Estudio/bi-bigdata/Apuntes/BI y Big Data - 11 Hive y Pig|Apunte]] · [[Humano/Estudio/bi-bigdata/Practicas/BI y Big Data - 11 Hive y Pig - Práctica|Práctica]] · [[Humano/Estudio/bi-bigdata/Soluciones/BI y Big Data - 11 Hive y Pig - Soluciones|Soluciones]]

## Ideas clave
- **Hive:** almacén de datos sobre Hadoop con un lenguaje parecido a SQL (**HiveQL**). Aplica **esquema al leer** (schema-on-read) y traduce las consultas a trabajos MapReduce, Tez o Spark. Ideal para analistas que conocen SQL y consultas por lotes.
- **Pig:** lenguaje de flujo de datos (**Pig Latin**) para describir transformaciones paso a paso (`LOAD`, `FILTER`, `GROUP`, `FOREACH … GENERATE`, `STORE`). Ideal para ETL y datos semiestructurados.
- Ninguno de los dos es para transacciones ni consultas de baja latencia.

## Confusiones y errores frecuentes
- Pensar que Hive es una base de datos relacional transaccional.
- Confundir esquema al leer (Hive valida cuando consulta) con esquema al escribir (las bases relacionales validan al insertar).
- En Pig, olvidar que nada se ejecuta hasta un `DUMP` o `STORE`.

## Lo que el original deja flojo
El material compara ambos en una tabla; faltan ejemplos de código. La práctica los pide.

## Conexiones
- Tema 09: ambos generan trabajos de procesamiento distribuido. Tema 05: Hive cumple el papel de un DW sobre Hadoop.

## Autoevaluación rápida
1. ¿Qué significa schema-on-read?
2. ¿Cuándo prefieres Pig a Hive?
3. ¿Qué instrucción de Pig dispara la ejecución?

## Fuentes originales

- [[Humano/Materias/Business Intelligence y Big Data/SEGUNDO PARCIAL/11. Hive para Big Data]]
- [[Humano/Materias/Business Intelligence y Big Data/SEGUNDO PARCIAL/12. Apache Pig]]

## Retroalimentación

Crea un comentario con `./estudiar.sh comentar`. Los comentarios se conservan fuera de esta nota para no perderlos al regenerar.
