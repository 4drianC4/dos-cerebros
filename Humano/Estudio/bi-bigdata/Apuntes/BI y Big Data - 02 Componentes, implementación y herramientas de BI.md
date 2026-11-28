---
origen: ia
estado: pendiente_revision_humana
perfil: estudio
materia: bi-bigdata
tipo: apunte
ejecucion: 20261126T134405-e22bcfd2
fuentes: ["Humano/Materias/Business Intelligence y Big Data/PRIMER PARCIAL/1.1. Componentes del Business Intelligence.md", "Humano/Materias/Business Intelligence y Big Data/PRIMER PARCIAL/1.3. Implementación del Business Intelligence.md", "Humano/Materias/Business Intelligence y Big Data/PRIMER PARCIAL/1.7. Herramienta de Business Intelligence.md", "Humano/Materias/Business Intelligence y Big Data/PRIMER PARCIAL/1.8. Tendencias en Business Intelligence.md", "Humano/Materias/Business Intelligence y Big Data/PRIMER PARCIAL/2.6. Componentes del Business Intelligence.md", "Humano/Materias/Business Intelligence y Big Data/PRIMER PARCIAL/2.7. Procesos de Implementación de Business Intelligence.md", "Humano/Materias/Business Intelligence y Big Data/PRIMER PARCIAL/2.8. Herramientas de Business Intelligence.md"]
tags: [dos-cerebros, ia, apunte, bi-bigdata]
---
# Business Intelligence y Big Data · 02 Componentes, implementación y herramientas de BI

> [!info] Apunte mejorado por IA
> Reescrito y ampliado a partir de tus apuntes originales (lista al final). Las secciones con ➕ añaden conocimiento que no estaba en clase. Pendiente de revisión humana.

[[Humano/Estudio/bi-bigdata/BI y Big Data - Mapa de estudio|Mapa de estudio]] · [[Humano/Estudio/bi-bigdata/Observaciones/BI y Big Data - 02 Componentes, implementación y herramientas de BI - Observaciones|Observaciones]] · [[Humano/Estudio/bi-bigdata/Practicas/BI y Big Data - 02 Componentes, implementación y herramientas de BI - Práctica|Práctica]] · [[Humano/Estudio/bi-bigdata/Soluciones/BI y Big Data - 02 Componentes, implementación y herramientas de BI - Soluciones|Soluciones]]

## Componentes

| Componente | Función |
|---|---|
| **ETL** | Extraer de las fuentes, **transformar** (limpiar, unificar formatos) y **cargar** en el almacén. «Solo subir lo que se necesita.» |
| **Data warehouse** | Repositorio central de datos integrados y estructurados para análisis; de él se derivan **data marts** por área |
| **Herramientas de análisis / Business Analytics** | Exploración iterativa con énfasis estadístico; descubrir patrones y relaciones |
| **Visualización y tableros (dashboards)** | Presentar indicadores clave (KPI) en gráficos y métricas |
| **Análisis predictivo** | Modelos y algoritmos para anticipar tendencias |

### ➕ ETL en detalle
1. **Extracción:** de bases transaccionales, hojas de cálculo, sistemas ERP/CRM, archivos.
2. **Transformación:** limpiar errores y duplicados, convertir unidades y monedas, unificar códigos («Cbba», «Cochabamba» → un solo valor), calcular campos derivados, agregar.
3. **Carga:** inicial completa y luego **incremental** (solo cambios).
➕ Variante moderna **ELT**: cargar primero los datos crudos (en un data lake o warehouse en la nube) y transformar dentro.

### ➕ KPI: buenos indicadores
Un KPI debe ser **SMART**: específico, medible, alcanzable, relevante y con plazo. Ejemplos: margen bruto mensual, tasa de rotación de inventario, tiempo medio de atención, tasa de retención de clientes.

## Implementación
1. **Planificar:** objetivos de negocio, requisitos y alcance.
2. **Extraer y organizar** las fuentes; limpiar datos.
3. **Diseñar el almacén** (modelo multidimensional, tema 05) y **transformar** los datos.
4. **Seleccionar e integrar herramientas**.
➕ 5. **Capacitar** y desplegar por fases. 6. **Medir** el uso y el impacto.

## Herramientas

| Herramienta | Rasgos |
|---|---|
| Tableau | visualización interactiva muy flexible |
| Power BI | integración con Excel y Microsoft 365; lenguaje DAX |
| QlikView / Qlik Sense | motor asociativo en memoria |
| Looker (Google) | modelado semántico con LookML (la nota dice «Google Locker») |
| SAP BusinessObjects | informes empresariales |
➕ Alternativas libres: Metabase, Apache Superset, Pentaho.

Tipos de herramientas: tableros interactivos en tiempo real, analítica predictiva con IA, plataformas de exploración y descubrimiento de datos.

## Tendencias
- **Inteligencia artificial:** automatizar tareas, extraer información relevante, preguntas en lenguaje natural.
- **Big Data:** volúmenes que los sistemas tradicionales no pueden procesar (temas 08–12).
- **Machine learning:** sistemas que mejoran con la experiencia sin programarse explícitamente.
- ➕ BI de autoservicio, BI en la nube, análisis en tiempo real (*streaming*), *data storytelling*.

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
