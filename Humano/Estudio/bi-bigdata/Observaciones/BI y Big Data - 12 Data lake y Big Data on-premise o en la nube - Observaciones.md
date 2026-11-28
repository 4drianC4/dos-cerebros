---
origen: ia
estado: pendiente_revision_humana
perfil: estudio
materia: bi-bigdata
tipo: observaciones
ejecucion: 20261126T134405-e22bcfd2
fuentes: ["Humano/Materias/Business Intelligence y Big Data/SEGUNDO PARCIAL/10. Data Lake.md"]
tags: [dos-cerebros, ia, observaciones, bi-bigdata]
---
# Business Intelligence y Big Data · 12 Data lake y Big Data on-premise o en la nube · Observaciones

> [!warning] Propuesta de IA
> Pendiente de revisión humana. No sustituye las fuentes ni acredita dominio.

[[Humano/Estudio/bi-bigdata/BI y Big Data - Mapa de estudio|Mapa de estudio]] · [[Humano/Estudio/bi-bigdata/Apuntes/BI y Big Data - 12 Data lake y Big Data on-premise o en la nube|Apunte]] · [[Humano/Estudio/bi-bigdata/Practicas/BI y Big Data - 12 Data lake y Big Data on-premise o en la nube - Práctica|Práctica]] · [[Humano/Estudio/bi-bigdata/Soluciones/BI y Big Data - 12 Data lake y Big Data on-premise o en la nube - Soluciones|Soluciones]]

## Ideas clave
- **Data lake:** repositorio que guarda datos en su **formato original** (estructurados, semi y no estructurados), a bajo costo, con esquema al leer.
- **DW frente a data lake:** el DW guarda datos limpios, modelados y estructurados para preguntas conocidas; el lago guarda todo, para exploración y ciencia de datos. Sin gobierno, el lago se vuelve un **pantano de datos**.
- Capas típicas: **cruda** (bronce), **limpia/estandarizada** (plata), **curada/de negocio** (oro).
- **On-premise:** control total, inversión inicial alta, mantenimiento propio. **Nube:** pago por uso, elasticidad, servicios gestionados; dependencia del proveedor y cuidado con la soberanía de los datos.

## Confusiones y errores frecuentes
- Creer que un data lake no necesita gobierno ni metadatos.
- Comparar costos de nube sin incluir la transferencia de datos y el uso continuo.
- Pensar que el data lake reemplaza al DW; en la práctica conviven (arquitectura lakehouse).

## Lo que el original deja flojo
El material describe usos y capas; faltan criterios de decisión entre nube y on-premise. La práctica los pide.

## Conexiones
- Tema 05: DW. Tema 10: HDFS como almacenamiento del lago. Tema 08: las 5 V justifican el lago.

## Autoevaluación rápida
1. ¿Qué diferencia hay entre data lake y DW?
2. ¿Qué es un pantano de datos?
3. Nombra una ventaja y un riesgo de la nube.

## Fuentes originales

- [[Humano/Materias/Business Intelligence y Big Data/SEGUNDO PARCIAL/10. Data Lake]]

## Retroalimentación

Crea un comentario con `./estudiar.sh comentar`. Los comentarios se conservan fuera de esta nota para no perderlos al regenerar.
