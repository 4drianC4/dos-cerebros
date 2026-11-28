---
origen: ia
estado: pendiente_revision_humana
perfil: estudio
materia: bi-bigdata
tipo: soluciones
ejecucion: 20261126T134405-e22bcfd2
fuentes: ["Humano/Materias/Business Intelligence y Big Data/SEGUNDO PARCIAL/9. HADOOP.md", "Humano/Materias/Business Intelligence y Big Data/SEGUNDO PARCIAL/14. El sistema de Archivos distribuidos de Hadoop (HDFS).md", "Humano/Materias/Business Intelligence y Big Data/SEGUNDO PARCIAL/13. Big Data con YARN.md"]
tags: [dos-cerebros, ia, soluciones, bi-bigdata]
---
# Business Intelligence y Big Data · 10 Hadoop, HDFS y YARN · Soluciones

> [!warning] Propuesta de IA
> Pendiente de revisión humana. No sustituye las fuentes ni acredita dominio.

[[Humano/Estudio/bi-bigdata/BI y Big Data - Mapa de estudio|Mapa de estudio]] · [[Humano/Estudio/bi-bigdata/Apuntes/BI y Big Data - 10 Hadoop, HDFS y YARN|Apunte]] · [[Humano/Estudio/bi-bigdata/Observaciones/BI y Big Data - 10 Hadoop, HDFS y YARN - Observaciones|Observaciones]] · [[Humano/Estudio/bi-bigdata/Practicas/BI y Big Data - 10 Hadoop, HDFS y YARN - Práctica|Práctica]]

### Solución P1
a) `1024 / 128 = 8` bloques → `8 · 3 = 24` réplicas.
b) `3 GB` de espacio bruto.
c) 3 bloques (128 + 128 + 44 MB); el último ocupa **44 MB** (por réplica).

### Solución P2
El NameNode marca el nodo como muerto (tras unos minutos sin latidos) y ordena **volver a replicar** sus bloques desde las copias sobrevivientes en otros nodos, hasta recuperar el factor 3.
Si falla el NameNode sin alta disponibilidad, el sistema de archivos queda **inaccesible** (los datos siguen en los DataNodes, pero nadie sabe cómo reconstruir los archivos). Por eso se usan NameNode en espera y copias de los metadatos.

### Solución P3
1. El cliente envía la aplicación al **ResourceManager**.
2. El ResourceManager reserva un contenedor y lanza el **ApplicationMaster** del trabajo.
3. El ApplicationMaster pide contenedores para las tareas map y reduce, preferentemente en los nodos donde están los bloques.
4. Los **NodeManagers** lanzan los contenedores y reportan su estado.
5. Al terminar, el ApplicationMaster informa y libera recursos.

### Solución P4
Cada archivo y bloque ocupa memoria en el NameNode (unos 150 bytes por objeto): millones de archivos saturan su memoria, y cada archivo genera una tarea map, lo que vuelve lentos los trabajos.
Solución: agrupar los archivos pequeños en archivos grandes (SequenceFile, Avro, Parquet, HAR) o combinarlos en la ingesta.

## Fuentes originales

- [[Humano/Materias/Business Intelligence y Big Data/SEGUNDO PARCIAL/9. HADOOP]]
- [[Humano/Materias/Business Intelligence y Big Data/SEGUNDO PARCIAL/14. El sistema de Archivos distribuidos de Hadoop (HDFS)]]
- [[Humano/Materias/Business Intelligence y Big Data/SEGUNDO PARCIAL/13. Big Data con YARN]]

## Retroalimentación

Crea un comentario con `./estudiar.sh comentar`. Los comentarios se conservan fuera de esta nota para no perderlos al regenerar.
