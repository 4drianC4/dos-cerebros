---
origen: ia
estado: pendiente_revision_humana
perfil: estudio
materia: bi-bigdata
tipo: soluciones
ejecucion: 20261126T134405-e22bcfd2
fuentes: ["Humano/Materias/Business Intelligence y Big Data/PRIMER PARCIAL/1.1. Componentes del Business Intelligence.md", "Humano/Materias/Business Intelligence y Big Data/PRIMER PARCIAL/1.3. Implementación del Business Intelligence.md", "Humano/Materias/Business Intelligence y Big Data/PRIMER PARCIAL/1.7. Herramienta de Business Intelligence.md", "Humano/Materias/Business Intelligence y Big Data/PRIMER PARCIAL/1.8. Tendencias en Business Intelligence.md", "Humano/Materias/Business Intelligence y Big Data/PRIMER PARCIAL/2.6. Componentes del Business Intelligence.md", "Humano/Materias/Business Intelligence y Big Data/PRIMER PARCIAL/2.7. Procesos de Implementación de Business Intelligence.md", "Humano/Materias/Business Intelligence y Big Data/PRIMER PARCIAL/2.8. Herramientas de Business Intelligence.md"]
tags: [dos-cerebros, ia, soluciones, bi-bigdata]
---
# Business Intelligence y Big Data · 02 Componentes, implementación y herramientas de BI · Soluciones

> [!warning] Propuesta de IA
> Pendiente de revisión humana. No sustituye las fuentes ni acredita dominio.

[[Humano/Estudio/bi-bigdata/BI y Big Data - Mapa de estudio|Mapa de estudio]] · [[Humano/Estudio/bi-bigdata/Apuntes/BI y Big Data - 02 Componentes, implementación y herramientas de BI|Apunte]] · [[Humano/Estudio/bi-bigdata/Observaciones/BI y Big Data - 02 Componentes, implementación y herramientas de BI - Observaciones|Observaciones]] · [[Humano/Estudio/bi-bigdata/Practicas/BI y Big Data - 02 Componentes, implementación y herramientas de BI - Práctica|Práctica]]

### Solución P1
Fuentes (ERP, Excel, web) → **ETL** (integra y limpia) → **data warehouse** (histórico integrado) y **data marts** (por área) → **OLAP / minería** (análisis) → **presentación** (tableros, reportes, alertas). Los **metadatos** describen todo el flujo.

### Solución P2
- Unificar fechas a un formato (por ejemplo, ISO `aaaa-mm-dd`).
- Convertir monedas a una sola usando el tipo de cambio **de la fecha** de cada venta.
- Homologar códigos de productos y sucursales; eliminar duplicados.
- Añadir la columna de origen y calcular campos derivados (mes, trimestre).
- Cargar primero el histórico y luego incrementos diarios.

### Solución P3
a) No medible → «aumentar las ventas netas 10 % respecto de 2025 hasta diciembre de 2026».
b) Métrica sin meta → «clientes activos (con compra en 90 días): meta 5 000 al cierre del semestre».
c) Falta meta → «95 % de reclamos respondidos en menos de 24 h cada mes».

### Solución P4
1. Objetivos y preguntas (ocupación, tiempos de espera, ingresos por servicio) → documento de requisitos.
2. Inventario de fuentes y calidad → diagnóstico de datos.
3. Modelo dimensional → esquema estrella de atenciones.
4. ETL → procesos de carga probados.
5. Tableros → tablero de dirección y de recepción.
6. Capacitación y seguimiento → manual y plan de mejora.

## Fuentes originales

- [[Humano/Materias/Business Intelligence y Big Data/PRIMER PARCIAL/1.1. Componentes del Business Intelligence]]
- [[Humano/Materias/Business Intelligence y Big Data/PRIMER PARCIAL/1.3. Implementación del Business Intelligence]]
- [[Humano/Materias/Business Intelligence y Big Data/PRIMER PARCIAL/1.7. Herramienta de Business Intelligence]]
- [[Humano/Materias/Business Intelligence y Big Data/PRIMER PARCIAL/1.8. Tendencias en Business Intelligence]]
- [[Humano/Materias/Business Intelligence y Big Data/PRIMER PARCIAL/2.6. Componentes del Business Intelligence]]
- [[Humano/Materias/Business Intelligence y Big Data/PRIMER PARCIAL/2.7. Procesos de Implementación de Business Intelligence]]
- [[Humano/Materias/Business Intelligence y Big Data/PRIMER PARCIAL/2.8. Herramientas de Business Intelligence]]

## Retroalimentación

Crea un comentario con `./estudiar.sh comentar`. Los comentarios se conservan fuera de esta nota para no perderlos al regenerar.
