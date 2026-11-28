---
origen: ia
estado: pendiente_revision_humana
perfil: estudio
materia: bi-bigdata
tipo: soluciones
ejecucion: 20261126T134405-e22bcfd2
fuentes: ["Humano/Materias/Business Intelligence y Big Data/PRIMER PARCIAL/4.1 Data Warehouse Una visión general.md", "Humano/Materias/Business Intelligence y Big Data/PRIMER PARCIAL/4.2 Niveles de Arquitectura en Data Warehouse.md", "Humano/Materias/Business Intelligence y Big Data/PRIMER PARCIAL/4.3. Metadatos en Data Warehouse.md", "Humano/Materias/Business Intelligence y Big Data/PRIMER PARCIAL/4.4. Modelos de Datos Multidimensionales.md", "Humano/Materias/Business Intelligence y Big Data/PRIMER PARCIAL/3.10. Data Warehouse Empresa Ventas Masivas.md"]
tags: [dos-cerebros, ia, soluciones, bi-bigdata]
---
# Business Intelligence y Big Data · 05 Data warehouse - arquitectura y modelo multidimensional · Soluciones

> [!warning] Propuesta de IA
> Pendiente de revisión humana. No sustituye las fuentes ni acredita dominio.

[[Humano/Estudio/bi-bigdata/BI y Big Data - Mapa de estudio|Mapa de estudio]] · [[Humano/Estudio/bi-bigdata/Apuntes/BI y Big Data - 05 Data warehouse - arquitectura y modelo multidimensional|Apunte]] · [[Humano/Estudio/bi-bigdata/Observaciones/BI y Big Data - 05 Data warehouse - arquitectura y modelo multidimensional - Observaciones|Observaciones]] · [[Humano/Estudio/bi-bigdata/Practicas/BI y Big Data - 05 Data warehouse - arquitectura y modelo multidimensional - Práctica|Práctica]]

### Solución P1
- **Orientado a temas:** se organiza por clientes, créditos, cuentas, no por aplicaciones.
- **Integrado:** el código de cliente es el mismo aunque venga del sistema de tarjetas o del de préstamos.
- **No volátil:** los datos se cargan y consultan; no se modifican ni borran en el día a día.
- **Variante en el tiempo:** guarda la historia (saldo mensual de los últimos 10 años).

### Solución P2
a) OLTP · b) OLAP · c) OLTP · d) OLAP.

### Solución P3
- **Grano:** una entrada vendida (o una venta por función y tipo de cliente).
- **Hechos_Entradas:** `id_fecha, id_horario, id_pelicula, id_sala, id_cliente_tipo` + medidas `cantidad`, `monto`, `descuento`.
- **Dim_Fecha:** fecha, día, semana, mes, trimestre, año, feriado.
- **Dim_Horario:** hora, franja (matiné, tarde, noche).
- **Dim_Pelicula:** título, género, clasificación, duración, distribuidora.
- **Dim_Sala:** número, tipo (2D, 3D), capacidad, cine, ciudad.
- **Dim_TipoCliente:** general, estudiante, tercera edad.

### Solución P4
`Dim_Producto(id, nombre, id_marca, id_categoria)`, `Dim_Marca(id_marca, marca)`, `Dim_Categoria(id_categoria, categoria, id_departamento)`, `Dim_Departamento(id_departamento, departamento)`.
Se gana: menos redundancia y mantenimiento más simple. Se pierde: más uniones en cada consulta (más lenta y más compleja).

## Fuentes originales

- [[Humano/Materias/Business Intelligence y Big Data/PRIMER PARCIAL/4.1 Data Warehouse Una visión general]]
- [[Humano/Materias/Business Intelligence y Big Data/PRIMER PARCIAL/4.2 Niveles de Arquitectura en Data Warehouse]]
- [[Humano/Materias/Business Intelligence y Big Data/PRIMER PARCIAL/4.3. Metadatos en Data Warehouse]]
- [[Humano/Materias/Business Intelligence y Big Data/PRIMER PARCIAL/4.4. Modelos de Datos Multidimensionales]]
- [[Humano/Materias/Business Intelligence y Big Data/PRIMER PARCIAL/3.10. Data Warehouse Empresa Ventas Masivas]]

## Retroalimentación

Crea un comentario con `./estudiar.sh comentar`. Los comentarios se conservan fuera de esta nota para no perderlos al regenerar.
