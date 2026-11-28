---
origen: ia
estado: pendiente_revision_humana
perfil: estudio
materia: bi-bigdata
tipo: apunte
ejecucion: 20261126T134405-e22bcfd2
fuentes: ["Humano/Materias/Business Intelligence y Big Data/SEGUNDO PARCIAL/10. Data Lake.md"]
tags: [dos-cerebros, ia, apunte, bi-bigdata]
---
# Business Intelligence y Big Data · 12 Data lake y Big Data on-premise o en la nube

> [!info] Apunte mejorado por IA
> Reescrito y ampliado a partir de tus apuntes originales (lista al final). Las secciones con ➕ añaden conocimiento que no estaba en clase. Pendiente de revisión humana.

[[Humano/Estudio/bi-bigdata/BI y Big Data - Mapa de estudio|Mapa de estudio]] · [[Humano/Estudio/bi-bigdata/Observaciones/BI y Big Data - 12 Data lake y Big Data on-premise o en la nube - Observaciones|Observaciones]] · [[Humano/Estudio/bi-bigdata/Practicas/BI y Big Data - 12 Data lake y Big Data on-premise o en la nube - Práctica|Práctica]] · [[Humano/Estudio/bi-bigdata/Soluciones/BI y Big Data - 12 Data lake y Big Data on-premise o en la nube - Soluciones|Soluciones]]

## Usos de Hadoop
Como **data lake** (datos crudos de todo formato), **caja de arena** para innovación e investigación (probar algoritmos sobre mucho dato) y **almacén** de bajo costo y seguro para el futuro.

## Data lake
Repositorio **central** con **toda** la información de la organización, sin importar formato u origen. Surge porque Social Data, IoT y otras fuentes generan volúmenes inviables para el almacenamiento tradicional.

| | Data warehouse | Data lake |
|---|---|---|
| Datos | depurados, validados, integrados | crudos, en su formato original |
| Esquema | **schema-on-write** (definido antes de cargar) | **schema-on-read** (se aplica al usarlos) ➕ |
| Propósito | preguntas conocidas | guardar todo para necesidades futuras |
| Usuarios | analistas de negocio | científicos de datos (y luego negocio) |
| Tecnología | base relacional | HDFS o almacenamiento de objetos (S3) |

Ventajas tecnológicas: entornos **distribuidos**, **escalabilidad horizontal**, flexibilidad, tiempo real y **menor costo**.

## Capas

| Capa | Función |
|---|---|
| **Ingesta (ingestion)** | carga temporal con controles básicos: filtrar orígenes desconocidos, **cifrar** si hace falta, registrar **metadatos y trazabilidad** (origen, fecha, formato, privacidad, nivel de seguridad) |
| **Almacenamiento (raw)** | todos los datos sin esquema ni cambios; *data discovery* con Hive, Spark, MapReduce |
| **Procesamiento** | sets ya explorados se procesan con **calidad e integridad** en una capa de confianza |
| **Acceso** | datos listos para analistas de negocio: informes y decisiones |

Las capas son opcionales, pero la estrategia común es: **guardar todos los datos aunque hoy no tengan uso**; al surgir necesidades, pasan de la capa cruda a las avanzadas. Es un repositorio **vivo**. ➕ Sin gobierno (catálogo, metadatos, calidad) se convierte en un **data swamp** (pantano de datos) inutilizable.

➕ Tendencia actual: **lakehouse** (Delta Lake, Apache Iceberg), que combina el almacenamiento barato del lago con transacciones y esquemas de un warehouse.

## On-premise frente a nube
**On-premise:** infraestructura propia en las instalaciones de la empresa (hardware propio o alquilado, *in house*).

| | On-premise | Nube |
|---|---|---|
| Ventajas | datos bajo control propio; posible nube híbrida; con experiencia se desarrolla bien | inicio barato, casi sin inversión en hardware, nodos se añaden y quitan fácilmente, alta velocidad, migración sin perder datos |
| Desventajas | hardware muy costoso; requiere amplio conocimiento; riesgo de caídas por causas externas; **infrautilización**; escalar implica comprar más; si el proyecto se abandona se pierde la inversión; riesgo de obsolescencia en pocos años | control de datos por terceros, costo de salida, **dependencia del proveedor** (*vendor lock-in*) |

> [!warning] Matiz
> La nota afirma que la nube «es 100 % segura» y que «si las extensiones son correctas, nunca fallan». Ningún sistema es 100 % seguro ni infalible; los proveedores ofrecen **acuerdos de nivel de servicio** (por ejemplo 99,9 % de disponibilidad) y un **modelo de responsabilidad compartida** (el cliente sigue siendo responsable de configurar bien el acceso y cifrar sus datos).

## Casos de plataforma
- **Hortonworks Data Platform (HDP):** distribución on-premise de Hadoop: HDFS, MapReduce, HBase (base NoSQL), HCatalog (metadatos), Pig, Hive, Oozie (flujos de trabajo), ZooKeeper (coordinación), Ambari (gestión y monitoreo), Sqoop y Flume (integración e ingesta), Mahout (machine learning).
- **AWS S3:** almacenamiento de objetos en la nube, escalable, de pago por uso; base común de data lakes en la nube, sitios estáticos y copias de seguridad.
- **Cloudera:** distribución empresarial de Hadoop con seguridad, control y gestión.

> [!warning] Corrección
> La nota fecha la fusión Cloudera–Hortonworks el 30 de noviembre de 2021. Se **anunció en octubre de 2018** y se **completó en enero de 2019**.

## Fuentes originales

- [[Humano/Materias/Business Intelligence y Big Data/SEGUNDO PARCIAL/10. Data Lake]]

## Retroalimentación

Crea un comentario con `./estudiar.sh comentar`. Los comentarios se conservan fuera de esta nota para no perderlos al regenerar.
