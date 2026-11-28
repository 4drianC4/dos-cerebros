---
origen: ia
estado: pendiente_revision_humana
perfil: estudio
materia: bi-bigdata
tipo: apunte
ejecucion: 20261126T094535-9606ec2e
fuentes: ["Humano/Materias/Business Intelligence y Big Data/SEGUNDO PARCIAL/11. Hive para Big Data.md", "Humano/Materias/Business Intelligence y Big Data/SEGUNDO PARCIAL/12. Apache Pig.md"]
tags: [dos-cerebros, ia, apunte, bi-bigdata]
---
# Business Intelligence y Big Data · 11 Hive y Pig

> [!info] Apunte mejorado por IA
> Reescrito y ampliado a partir de tus apuntes originales (lista al final). Las secciones con ➕ añaden conocimiento que no estaba en clase. Pendiente de revisión humana.

[[Humano/Estudio/bi-bigdata/BI y Big Data - Mapa de estudio|Mapa de estudio]] · [[Humano/Estudio/bi-bigdata/Observaciones/BI y Big Data - Observaciones|Observaciones]] · [[Humano/Estudio/bi-bigdata/Practicas/BI y Big Data - Práctica|Práctica]] · [[Humano/Estudio/bi-bigdata/Simulacros/BI y Big Data - Simulacro|Simulacro]] · [[Humano/Estudio/bi-bigdata/Soluciones/BI y Big Data - Soluciones|Soluciones]]

Ambos evitan escribir MapReduce a mano: traducen consultas o scripts de alto nivel a trabajos que corren en el clúster Hadoop.

## Apache Hive
**Almacén de datos** de código abierto sobre Hadoop para leer, escribir y gestionar grandes conjuntos con un lenguaje tipo SQL: **HQL** (HiveQL).
- **Arquitectura:** datos en **HDFS**, ejecución con MapReduce (➕ o Tez/Spark) y un **metastore** con los metadatos de tablas (esquemas, particiones, ubicación).
- **Conceptos:** tipos numéricos, texto, fecha/hora y complejos (arrays, mapas, structs); **tablas** y **particiones** (dividir por fecha o región para leer solo lo necesario).
- **Uso:** cargar CSV, JSON, Parquet o datos de bases relacionales; uniones y agregaciones; análisis de series temporales, sentimiento, texto.
- **Optimización:** particiones, estadísticas, formato columnar (ORC, Parquet), compresión.
- **Seguridad y gobernanza:** Kerberos, LDAP, Active Directory; control de acceso por roles (RBAC); auditoría y metadatos.
- **Casos:** registros de servidores, clientes, fraude, redes sociales.

➕ Ejemplo:
```sql
CREATE TABLE ventas (producto STRING, monto DOUBLE)
PARTITIONED BY (anio INT) STORED AS PARQUET;

SELECT producto, SUM(monto) AS total
FROM ventas WHERE anio = 2024
GROUP BY producto ORDER BY total DESC LIMIT 10;
```
➕ Hive aplica **schema-on-read**: el esquema se impone al leer, no al guardar los archivos.

## Apache Pig
Plataforma de alto nivel con el lenguaje de scripts **Pig Latin** para describir **flujos de datos** (ETL) paso a paso.
- Maneja datos estructurados, semi y no estructurados; lee de HDFS, HBase y otras fuentes.
- Operadores: `LOAD`, `FILTER`, `FOREACH … GENERATE`, `GROUP`, `JOIN`, `ORDER`, `STORE`.
- Se integra con Hadoop, Spark, Hive y NoSQL (MongoDB, Cassandra, CouchDB, Neo4j).
- Casos: logs, clientes, fraude, redes sociales; series temporales, sentimiento, minería de texto.

➕ Ejemplo equivalente:
```
v = LOAD 'ventas' USING PigStorage(',') AS (producto:chararray, monto:double, anio:int);
f = FILTER v BY anio == 2024;
g = GROUP f BY producto;
r = FOREACH g GENERATE group AS producto, SUM(f.monto) AS total;
STORE r INTO 'totales';
```

## Hive frente a Pig
| | Hive | Pig |
|---|---|---|
| Lenguaje | HQL, declarativo tipo SQL | Pig Latin, flujo de datos procedimental |
| Usuario | analistas con SQL | desarrolladores e ingenieros de datos |
| Fuerte en | consultas e informes sobre tablas | transformaciones ETL complejas en varios pasos |
| Esquema | tablas en el metastore | opcional, se declara al cargar |

> [!warning] Corrección
> La nota dice que Pig Latin facilita el ETL «de manera declarativa». Pig Latin es más bien **procedimental** (se describe la secuencia de pasos); el lenguaje **declarativo** es HQL.

➕ Hoy Pig está en desuso frente a **Spark** (DataFrames, Spark SQL); Hive sigue muy usado como metastore y motor SQL.

## Fuentes originales

- [[Humano/Materias/Business Intelligence y Big Data/SEGUNDO PARCIAL/11. Hive para Big Data]]
- [[Humano/Materias/Business Intelligence y Big Data/SEGUNDO PARCIAL/12. Apache Pig]]

## Retroalimentación

Crea un comentario con `./estudiar.sh comentar`. Los comentarios se conservan fuera de esta nota para no perderlos al regenerar.
