---
origen: ia
estado: pendiente_revision_humana
perfil: estudio
materia: bi-bigdata
tipo: apunte
ejecucion: 20261126T134405-e22bcfd2
fuentes: ["Humano/Materias/Business Intelligence y Big Data/PRIMER PARCIAL/4.1 Data Warehouse Una visión general.md", "Humano/Materias/Business Intelligence y Big Data/PRIMER PARCIAL/4.2 Niveles de Arquitectura en Data Warehouse.md", "Humano/Materias/Business Intelligence y Big Data/PRIMER PARCIAL/4.3. Metadatos en Data Warehouse.md", "Humano/Materias/Business Intelligence y Big Data/PRIMER PARCIAL/4.4. Modelos de Datos Multidimensionales.md", "Humano/Materias/Business Intelligence y Big Data/PRIMER PARCIAL/3.10. Data Warehouse Empresa Ventas Masivas.md"]
tags: [dos-cerebros, ia, apunte, bi-bigdata]
---
# Business Intelligence y Big Data · 05 Data warehouse - arquitectura y modelo multidimensional

> [!info] Apunte mejorado por IA
> Reescrito y ampliado a partir de tus apuntes originales (lista al final). Las secciones con ➕ añaden conocimiento que no estaba en clase. Pendiente de revisión humana.

[[Humano/Estudio/bi-bigdata/BI y Big Data - Mapa de estudio|Mapa de estudio]] · [[Humano/Estudio/bi-bigdata/Observaciones/BI y Big Data - 05 Data warehouse - arquitectura y modelo multidimensional - Observaciones|Observaciones]] · [[Humano/Estudio/bi-bigdata/Practicas/BI y Big Data - 05 Data warehouse - arquitectura y modelo multidimensional - Práctica|Práctica]] · [[Humano/Estudio/bi-bigdata/Soluciones/BI y Big Data - 05 Data warehouse - arquitectura y modelo multidimensional - Soluciones|Soluciones]]

## Qué es
Un **data warehouse (DW)** es un repositorio para **la toma de decisiones de gestión**. Según Inmon, sus datos son:

| Característica | Significado |
|---|---|
| **Orientado a temas** | organizado por temas del negocio (ventas, clientes), no por aplicaciones |
| **Integrado** | datos de muchas fuentes con nombres, unidades y códigos unificados |
| **Variable en el tiempo** | guarda historia (años), cada dato con su fecha |
| **No volátil** | lo cargado no se modifica ni borra en la operación diaria; se consulta y se añaden cargas |

Se mantiene con herramientas **back-end**: extracción, limpieza, transformación, carga, actualización y gestión de **metadatos**.

## OLTP frente a OLAP ➕

| | Base operativa (OLTP) | Data warehouse (OLAP) |
|---|---|---|
| Uso | registrar transacciones | analizar y decidir |
| Datos | actuales, detallados | históricos, resumidos |
| Operaciones | muchas inserciones y actualizaciones cortas | consultas largas de solo lectura |
| Diseño | normalizado (3FN) | dimensional (estrella) |
| Usuarios | cajeros, operadores | analistas, gerentes |

## Arquitectura en tres niveles
1. **Inferior:** servidor del **almacén** (normalmente relacional) alimentado por ETL desde las fuentes.
2. **Medio:** **servidor OLAP** (ROLAP o MOLAP, tema 06).
3. **Superior:** **clientes** con herramientas de consulta, informes, análisis y minería.

➕ **Data mart:** subconjunto del DW para un área (marketing, finanzas). Enfoques: **Inmon** (primero el DW corporativo, luego los marts) y **Kimball** (marts dimensionales integrados por dimensiones compartidas).

## Metadatos
Datos sobre los datos: definen los objetos del almacén, su **estructura**, el **historial** (de dónde viene cada dato y cómo se transformó) y los **algoritmos** de resumen. Son esenciales para los resúmenes, el mapeo de las fuentes, el rendimiento y la interpretación de negocio.

## Modelo multidimensional
Los datos se ven como un **cubo**: **hechos** (medidas numéricas: monto, cantidad) analizados según **dimensiones** (tiempo, producto, tienda, cliente), cada una con **jerarquías** (día → mes → trimestre → año).

| Esquema | Estructura | Ventaja |
|---|---|---|
| **Estrella** | una tabla de hechos al centro y una tabla por dimensión (desnormalizada) | consultas simples y rápidas |
| **Copo de nieve** | las dimensiones se normalizan en varias tablas (producto → categoría) | menos redundancia |
| **Constelación de hechos** | varias tablas de hechos comparten dimensiones (ventas y envíos) | modela varios procesos |

## ➕ Ejemplo: empresa de ventas masivas
(La nota 3.10 solo tiene el título.)
```
Hechos_Ventas(id_tiempo, id_producto, id_tienda, id_cliente, cantidad, monto, costo)
Dim_Tiempo(id_tiempo, fecha, dia, mes, trimestre, anio)
Dim_Producto(id_producto, nombre, marca, categoria)
Dim_Tienda(id_tienda, nombre, ciudad, departamento)
Dim_Cliente(id_cliente, nombre, edad, segmento)
```
Consulta típica: «monto total por categoría y trimestre en Cochabamba»:
```sql
SELECT p.categoria, t.trimestre, SUM(h.monto)
FROM Hechos_Ventas h JOIN Dim_Producto p USING (id_producto)
     JOIN Dim_Tiempo t USING (id_tiempo) JOIN Dim_Tienda s USING (id_tienda)
WHERE s.ciudad = 'Cochabamba' AND t.anio = 2024
GROUP BY p.categoria, t.trimestre;
```
**Granularidad:** decidir el nivel de detalle del hecho (una fila por ticket, por línea de ticket o por día) es la primera decisión de diseño.

## Fuentes originales

- [[Humano/Materias/Business Intelligence y Big Data/PRIMER PARCIAL/4.1 Data Warehouse Una visión general]]
- [[Humano/Materias/Business Intelligence y Big Data/PRIMER PARCIAL/4.2 Niveles de Arquitectura en Data Warehouse]]
- [[Humano/Materias/Business Intelligence y Big Data/PRIMER PARCIAL/4.3. Metadatos en Data Warehouse]]
- [[Humano/Materias/Business Intelligence y Big Data/PRIMER PARCIAL/4.4. Modelos de Datos Multidimensionales]]
- [[Humano/Materias/Business Intelligence y Big Data/PRIMER PARCIAL/3.10. Data Warehouse Empresa Ventas Masivas]]

## Retroalimentación

Crea un comentario con `./estudiar.sh comentar`. Los comentarios se conservan fuera de esta nota para no perderlos al regenerar.
