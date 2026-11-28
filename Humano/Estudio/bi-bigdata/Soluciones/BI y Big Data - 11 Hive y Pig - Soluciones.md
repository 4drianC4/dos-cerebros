---
origen: ia
estado: pendiente_revision_humana
perfil: estudio
materia: bi-bigdata
tipo: soluciones
ejecucion: 20261126T134405-e22bcfd2
fuentes: ["Humano/Materias/Business Intelligence y Big Data/SEGUNDO PARCIAL/11. Hive para Big Data.md", "Humano/Materias/Business Intelligence y Big Data/SEGUNDO PARCIAL/12. Apache Pig.md"]
tags: [dos-cerebros, ia, soluciones, bi-bigdata]
---
# Business Intelligence y Big Data · 11 Hive y Pig · Soluciones

> [!warning] Propuesta de IA
> Pendiente de revisión humana. No sustituye las fuentes ni acredita dominio.

[[Humano/Estudio/bi-bigdata/BI y Big Data - Mapa de estudio|Mapa de estudio]] · [[Humano/Estudio/bi-bigdata/Apuntes/BI y Big Data - 11 Hive y Pig|Apunte]] · [[Humano/Estudio/bi-bigdata/Observaciones/BI y Big Data - 11 Hive y Pig - Observaciones|Observaciones]] · [[Humano/Estudio/bi-bigdata/Practicas/BI y Big Data - 11 Hive y Pig - Práctica|Práctica]]

### Solución P1
```sql
SELECT categoria, SUM(monto) AS total
FROM ventas
WHERE substr(fecha, 1, 4) = '2025'
GROUP BY categoria
ORDER BY total DESC;
```

### Solución P2
```pig
v  = LOAD 'ventas.csv' USING PigStorage(',') AS (fecha:chararray, categoria:chararray, monto:double);
v5 = FILTER v BY SUBSTRING(fecha, 0, 4) == '2025';
g  = GROUP v5 BY categoria;
t  = FOREACH g GENERATE group AS categoria, SUM(v5.monto) AS total;
o  = ORDER t BY total DESC;
DUMP o;
```

### Solución P3
a) Hive · b) Pig (flujo de transformación) · c) ninguno: necesita una base de datos operacional o NoSQL de baja latencia.

### Solución P4
Los archivos se guardan tal como llegan; el esquema se aplica al consultarlos (`CREATE EXTERNAL TABLE` sobre archivos de bitácora).
Ventaja: la carga es inmediata y se pueden definir varios esquemas sobre los mismos datos. Desventaja: los errores de formato aparecen recién al consultar (filas con nulos).

## Fuentes originales

- [[Humano/Materias/Business Intelligence y Big Data/SEGUNDO PARCIAL/11. Hive para Big Data]]
- [[Humano/Materias/Business Intelligence y Big Data/SEGUNDO PARCIAL/12. Apache Pig]]

## Retroalimentación

Crea un comentario con `./estudiar.sh comentar`. Los comentarios se conservan fuera de esta nota para no perderlos al regenerar.
