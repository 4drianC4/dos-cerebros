---
origen: ia
estado: pendiente_revision_humana
perfil: estudio
materia: bi-bigdata
tipo: apunte
ejecucion: 20261126T094535-9606ec2e
fuentes: ["Humano/Materias/Business Intelligence y Big Data/SEGUNDO PARCIAL/9. HADOOP.md", "Humano/Materias/Business Intelligence y Big Data/SEGUNDO PARCIAL/14. El sistema de Archivos distribuidos de Hadoop (HDFS).md", "Humano/Materias/Business Intelligence y Big Data/SEGUNDO PARCIAL/13. Big Data con YARN.md"]
tags: [dos-cerebros, ia, apunte, bi-bigdata]
---
# Business Intelligence y Big Data · 10 Hadoop, HDFS y YARN

> [!info] Apunte mejorado por IA
> Reescrito y ampliado a partir de tus apuntes originales (lista al final). Las secciones con ➕ añaden conocimiento que no estaba en clase. Pendiente de revisión humana.

[[Humano/Estudio/bi-bigdata/BI y Big Data - Mapa de estudio|Mapa de estudio]] · [[Humano/Estudio/bi-bigdata/Observaciones/BI y Big Data - Observaciones|Observaciones]] · [[Humano/Estudio/bi-bigdata/Practicas/BI y Big Data - Práctica|Práctica]] · [[Humano/Estudio/bi-bigdata/Simulacros/BI y Big Data - Simulacro|Simulacro]] · [[Humano/Estudio/bi-bigdata/Soluciones/BI y Big Data - Soluciones|Soluciones]]

## Hadoop
**Framework de código abierto** para almacenar datos y ejecutar aplicaciones en **clústeres de hardware común**. Ofrece almacenamiento masivo para cualquier tipo de dato, gran poder de procesamiento y capacidad de ejecutar muchas tareas concurrentes.

Núcleo:
| Módulo | Función |
|---|---|
| **HDFS** | almacenamiento distribuido |
| **YARN** | gestión de recursos del clúster |
| **MapReduce** | modelo de procesamiento (tema 09) |
| Hadoop Common | utilidades comunes |

## HDFS (Hadoop Distributed File System)
Sistema de archivos distribuido para **archivos muy grandes**, escalable a **petabytes**, que divide cada archivo en **bloques** (➕ 128 MB por defecto en Hadoop 2+) repartidos entre nodos.

### Componentes
- **NameNode:** nodo maestro; mantiene el **espacio de nombres** (directorios, archivos) y los **metadatos**: en qué DataNodes está cada bloque. No guarda los datos.
- **DataNodes:** almacenan los bloques reales y los sirven.
- **Cliente:** pide al NameNode la ubicación de los bloques y luego **lee/escribe directamente** con los DataNodes.

### Replicación y tolerancia a fallos
- Cada bloque se replica (por defecto **3 copias**, configurable) en distintos nodos (➕ y racks).
- El NameNode recibe **latidos** (*heartbeats*) de los DataNodes; si uno deja de responder, ordena **re-replicar** sus bloques en otros nodos.
- **Balanceo:** distribuye los bloques de forma uniforme.

➕ Ejemplo: un archivo de 1 GB con bloques de 128 MB ocupa 8 bloques × 3 réplicas = **24 bloques** almacenados (3 GB en disco).

### Patrones de acceso
Optimizado para **acceso secuencial** a archivos grandes («escribir una vez, leer muchas»): logs, imágenes, video. **No** es bueno con muchos archivos pequeños ni acceso aleatorio (cada archivo consume memoria del NameNode); se mitiga con índices y tamaños de bloque adecuados.

### Integración, operación y seguridad
- Base de MapReduce, Spark y Hive.
- Administración: supervisar el NameNode, gestionar DataNodes, copias de seguridad, ajustar bloque y replicación.
- Seguridad: **Kerberos**, control de acceso por roles, auditoría, **cifrado** en tránsito y en reposo, recuperación ante desastres.
➕ **NameNode de alta disponibilidad:** un NameNode activo y otro en espera para evitar el punto único de fallo.

### Sistema de archivos local frente a distribuido
| Local (LFS) | Distribuido (DFS) |
|---|---|
| una sola copia, en árbol | archivo dividido en bloques entre varias máquinas |
| sin replicación | replicado |
| para datos pequeños, uso personal | para archivos grandes (≥ 1 TB) y procesamiento paralelo |

## YARN (Yet Another Resource Negotiator)
**Gestor de recursos** del clúster (desde Hadoop 2): separa la **gestión de recursos** del **procesamiento**, para que en el mismo clúster corran MapReduce, Spark y otros.

| Componente | Rol |
|---|---|
| **ResourceManager** | maestro: asigna y planifica los recursos del clúster |
| **NodeManager** | en cada nodo: monitorea CPU, memoria y disco y lo reporta |
| **ApplicationMaster** | uno por aplicación: negocia recursos y coordina sus tareas |
| **Contenedor** | unidad de recursos (CPU + memoria) asignada a una tarea |

**Flujo:** 1) el ApplicationMaster solicita recursos al ResourceManager; 2) este asigna **contenedores** según disponibilidad; 3) el ApplicationMaster lanza las tareas en ellos y monitorea su progreso.

**Ventajas:** escalabilidad horizontal, abstracción de recursos, mejor utilización, **diversidad de aplicaciones**: lotes (MapReduce, Spark), streaming (Storm, Flink), machine learning (TensorFlow, Spark MLlib, con GPU).
**Administración:** interfaz web, línea de comandos, monitoreo (Ganglia, Nagios), registros. **Configuración:** definir recursos por nodo, **colas** de recursos por grupo, parámetros del planificador (➕ Capacity Scheduler, Fair Scheduler). **Seguridad:** Kerberos, aislamiento por contenedores, cuotas y auditoría.

## Fuentes originales

- [[Humano/Materias/Business Intelligence y Big Data/SEGUNDO PARCIAL/9. HADOOP]]
- [[Humano/Materias/Business Intelligence y Big Data/SEGUNDO PARCIAL/14. El sistema de Archivos distribuidos de Hadoop (HDFS)]]
- [[Humano/Materias/Business Intelligence y Big Data/SEGUNDO PARCIAL/13. Big Data con YARN]]

## Retroalimentación

Crea un comentario con `./estudiar.sh comentar`. Los comentarios se conservan fuera de esta nota para no perderlos al regenerar.
