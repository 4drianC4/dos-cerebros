---
origen: ia
estado: pendiente_revision_humana
perfil: estudio
materia: bi-bigdata
tipo: observaciones
ejecucion: 20261126T134405-e22bcfd2
fuentes: ["Humano/Materias/Business Intelligence y Big Data/PRIMER PARCIAL/4.1 Data Warehouse Una visión general.md", "Humano/Materias/Business Intelligence y Big Data/PRIMER PARCIAL/4.2 Niveles de Arquitectura en Data Warehouse.md", "Humano/Materias/Business Intelligence y Big Data/PRIMER PARCIAL/4.3. Metadatos en Data Warehouse.md", "Humano/Materias/Business Intelligence y Big Data/PRIMER PARCIAL/4.4. Modelos de Datos Multidimensionales.md", "Humano/Materias/Business Intelligence y Big Data/PRIMER PARCIAL/3.10. Data Warehouse Empresa Ventas Masivas.md"]
tags: [dos-cerebros, ia, observaciones, bi-bigdata]
---
# Business Intelligence y Big Data · 05 Data warehouse - arquitectura y modelo multidimensional · Observaciones

> [!warning] Propuesta de IA
> Pendiente de revisión humana. No sustituye las fuentes ni acredita dominio.

[[Humano/Estudio/bi-bigdata/BI y Big Data - Mapa de estudio|Mapa de estudio]] · [[Humano/Estudio/bi-bigdata/Apuntes/BI y Big Data - 05 Data warehouse - arquitectura y modelo multidimensional|Apunte]] · [[Humano/Estudio/bi-bigdata/Practicas/BI y Big Data - 05 Data warehouse - arquitectura y modelo multidimensional - Práctica|Práctica]] · [[Humano/Estudio/bi-bigdata/Soluciones/BI y Big Data - 05 Data warehouse - arquitectura y modelo multidimensional - Soluciones|Soluciones]]

## Ideas clave
- Un **data warehouse** (Inmon) es una colección de datos **orientada a temas**, **integrada**, **no volátil** y **variante en el tiempo**, que da soporte a las decisiones.
- **OLTP** (transacciones diarias, normalizado, muchas escrituras cortas) frente a **OLAP** (análisis, desnormalizado, lecturas masivas de histórico).
- Arquitectura en tres niveles: servidor del almacén (con ETL) → servidor OLAP → herramientas cliente.
- **Modelo multidimensional:** **hechos** (medidas numéricas: monto, cantidad) analizados por **dimensiones** (tiempo, producto, lugar, cliente). Esquemas: **estrella** (dimensiones desnormalizadas), **copo de nieve** (dimensiones normalizadas), **constelación** (varias tablas de hechos).

## Confusiones y errores frecuentes
- Poner atributos descriptivos en la tabla de hechos o medidas en las dimensiones.
- Olvidar definir el **grano** (qué representa una fila de hechos).
- Pensar que el DW reemplaza a la base de datos operacional.

## Lo que el original deja flojo
La tabla OLTP/OLAP y el ejemplo de la empresa de ventas los añadió el apunte. Practica el diseño de una estrella desde cero.

## Conexiones
- Tema 06: OLAP opera sobre el modelo multidimensional.
- Tema 12: data lake frente a DW.

## Autoevaluación rápida
1. ¿Qué significa que el DW sea no volátil?
2. ¿Qué es el grano de una tabla de hechos?
3. ¿Qué diferencia hay entre estrella y copo de nieve?

## Fuentes originales

- [[Humano/Materias/Business Intelligence y Big Data/PRIMER PARCIAL/4.1 Data Warehouse Una visión general]]
- [[Humano/Materias/Business Intelligence y Big Data/PRIMER PARCIAL/4.2 Niveles de Arquitectura en Data Warehouse]]
- [[Humano/Materias/Business Intelligence y Big Data/PRIMER PARCIAL/4.3. Metadatos en Data Warehouse]]
- [[Humano/Materias/Business Intelligence y Big Data/PRIMER PARCIAL/4.4. Modelos de Datos Multidimensionales]]
- [[Humano/Materias/Business Intelligence y Big Data/PRIMER PARCIAL/3.10. Data Warehouse Empresa Ventas Masivas]]

## Retroalimentación

Crea un comentario con `./estudiar.sh comentar`. Los comentarios se conservan fuera de esta nota para no perderlos al regenerar.
