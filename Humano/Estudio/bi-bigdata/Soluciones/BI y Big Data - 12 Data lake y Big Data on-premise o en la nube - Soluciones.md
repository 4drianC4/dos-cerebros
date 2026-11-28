---
origen: ia
estado: pendiente_revision_humana
perfil: estudio
materia: bi-bigdata
tipo: soluciones
ejecucion: 20261126T134405-e22bcfd2
fuentes: ["Humano/Materias/Business Intelligence y Big Data/SEGUNDO PARCIAL/10. Data Lake.md"]
tags: [dos-cerebros, ia, soluciones, bi-bigdata]
---
# Business Intelligence y Big Data · 12 Data lake y Big Data on-premise o en la nube · Soluciones

> [!warning] Propuesta de IA
> Pendiente de revisión humana. No sustituye las fuentes ni acredita dominio.

[[Humano/Estudio/bi-bigdata/BI y Big Data - Mapa de estudio|Mapa de estudio]] · [[Humano/Estudio/bi-bigdata/Apuntes/BI y Big Data - 12 Data lake y Big Data on-premise o en la nube|Apunte]] · [[Humano/Estudio/bi-bigdata/Observaciones/BI y Big Data - 12 Data lake y Big Data on-premise o en la nube - Observaciones|Observaciones]] · [[Humano/Estudio/bi-bigdata/Practicas/BI y Big Data - 12 Data lake y Big Data on-premise o en la nube - Práctica|Práctica]]

### Solución P1

| | Data warehouse | Data lake |
|---|---|---|
| Datos | estructurados, limpios | todos, en formato original |
| Esquema | al escribir | al leer |
| Usuarios | analistas de negocio | científicos e ingenieros de datos |
| Costo | más alto por TB | bajo por TB |

### Solución P2
- **Bronce:** los CSV, JSON y fotos tal como llegan, con fecha de ingesta.
- **Plata:** ventas con formatos unificados y sin duplicados; registros web parseados a tablas; fotos con metadatos (producto, tamaño).
- **Oro:** tablas listas para el negocio (ventas diarias por producto, embudo de conversión web).

### Solución P3
- **Hospital público:** probablemente **on-premise** (o nube con datos en el país): datos sensibles de salud, regulación y soberanía, presupuesto de inversión y no de gasto mensual, conectividad variable.
- **Startup:** **nube**: sin inversión inicial, escala con la demanda, servicios gestionados con poco personal.
Criterios: sensibilidad de los datos, costo (CAPEX/OPEX), elasticidad, personal disponible, latencia y conectividad.

### Solución P4
Catálogo de datos con metadatos y responsables; control de acceso y clasificación de sensibilidad; capas definidas con reglas de calidad para pasar de una a otra; políticas de retención y linaje (de dónde viene cada dato).

## Fuentes originales

- [[Humano/Materias/Business Intelligence y Big Data/SEGUNDO PARCIAL/10. Data Lake]]

## Retroalimentación

Crea un comentario con `./estudiar.sh comentar`. Los comentarios se conservan fuera de esta nota para no perderlos al regenerar.
