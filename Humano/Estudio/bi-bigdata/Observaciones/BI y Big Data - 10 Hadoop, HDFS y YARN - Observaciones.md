---
origen: ia
estado: pendiente_revision_humana
perfil: estudio
materia: bi-bigdata
tipo: observaciones
ejecucion: 20261126T134405-e22bcfd2
fuentes: ["Humano/Materias/Business Intelligence y Big Data/SEGUNDO PARCIAL/9. HADOOP.md", "Humano/Materias/Business Intelligence y Big Data/SEGUNDO PARCIAL/14. El sistema de Archivos distribuidos de Hadoop (HDFS).md", "Humano/Materias/Business Intelligence y Big Data/SEGUNDO PARCIAL/13. Big Data con YARN.md"]
tags: [dos-cerebros, ia, observaciones, bi-bigdata]
---
# Business Intelligence y Big Data · 10 Hadoop, HDFS y YARN · Observaciones

> [!warning] Propuesta de IA
> Pendiente de revisión humana. No sustituye las fuentes ni acredita dominio.

[[Humano/Estudio/bi-bigdata/BI y Big Data - Mapa de estudio|Mapa de estudio]] · [[Humano/Estudio/bi-bigdata/Apuntes/BI y Big Data - 10 Hadoop, HDFS y YARN|Apunte]] · [[Humano/Estudio/bi-bigdata/Practicas/BI y Big Data - 10 Hadoop, HDFS y YARN - Práctica|Práctica]] · [[Humano/Estudio/bi-bigdata/Soluciones/BI y Big Data - 10 Hadoop, HDFS y YARN - Soluciones|Soluciones]]

## Ideas clave
- **Hadoop:** plataforma de código abierto para almacenar y procesar Big Data en clústeres de máquinas comunes. Núcleo: **HDFS** (almacenamiento), **YARN** (recursos) y **MapReduce** (procesamiento).
- **HDFS:** divide los archivos en **bloques** grandes (128 MB por defecto) y los **replica** (3 copias por defecto) en distintos nodos. **NameNode** guarda los metadatos (qué bloques forman cada archivo y dónde están); los **DataNodes** guardan los bloques y envían latidos.
- Patrón de acceso: **escribir una vez, leer muchas**; optimizado para lecturas secuenciales grandes, no para muchos archivos pequeños.
- **YARN:** **ResourceManager** (asigna recursos del clúster), **NodeManager** (en cada nodo), **ApplicationMaster** (uno por aplicación) y **contenedores**.

## Confusiones y errores frecuentes
- Creer que el NameNode guarda los datos.
- Calcular el espacio ocupado sin la replicación (×3).
- Pensar que un bloque de 128 MB ocupa siempre 128 MB: el último bloque ocupa solo lo que tiene.

## Lo que el original deja flojo
El material describe componentes; faltan cálculos de bloques y escenarios de falla. La práctica los incluye.

## Conexiones
- Tema 09: MapReduce corre sobre YARN. Tema 11: Hive y Pig sobre Hadoop.
- Tema 12: data lake sobre HDFS o almacenamiento en la nube.

## Autoevaluación rápida
1. ¿Qué guarda el NameNode?
2. ¿Cuántos bloques ocupa un archivo de 300 MB?
3. ¿Qué hace el ApplicationMaster?

## Fuentes originales

- [[Humano/Materias/Business Intelligence y Big Data/SEGUNDO PARCIAL/9. HADOOP]]
- [[Humano/Materias/Business Intelligence y Big Data/SEGUNDO PARCIAL/14. El sistema de Archivos distribuidos de Hadoop (HDFS)]]
- [[Humano/Materias/Business Intelligence y Big Data/SEGUNDO PARCIAL/13. Big Data con YARN]]

## Retroalimentación

Crea un comentario con `./estudiar.sh comentar`. Los comentarios se conservan fuera de esta nota para no perderlos al regenerar.
