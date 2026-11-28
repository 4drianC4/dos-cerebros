---
origen: ia
estado: pendiente_revision_humana
perfil: estudio
materia: bi-bigdata
tipo: apunte
ejecucion: 20261126T094535-9606ec2e
fuentes: ["Humano/Materias/Business Intelligence y Big Data/SEGUNDO PARCIAL/8. Introducción a MapReduce.md"]
tags: [dos-cerebros, ia, apunte, bi-bigdata]
---
# Business Intelligence y Big Data · 09 MapReduce

> [!info] Apunte mejorado por IA
> Reescrito y ampliado a partir de tus apuntes originales (lista al final). Las secciones con ➕ añaden conocimiento que no estaba en clase. Pendiente de revisión humana.

[[Humano/Estudio/bi-bigdata/BI y Big Data - Mapa de estudio|Mapa de estudio]] · [[Humano/Estudio/bi-bigdata/Observaciones/BI y Big Data - Observaciones|Observaciones]] · [[Humano/Estudio/bi-bigdata/Practicas/BI y Big Data - Práctica|Práctica]] · [[Humano/Estudio/bi-bigdata/Simulacros/BI y Big Data - Simulacro|Simulacro]] · [[Humano/Estudio/bi-bigdata/Soluciones/BI y Big Data - Soluciones|Soluciones]]

## Qué es
**Modelo de programación y framework** para procesar grandes volúmenes en **paralelo** en un clúster: se divide la tarea en bloques pequeños que procesan muchos nodos a la vez. Lo propuso Google (2004) ➕ y Hadoop lo implementa en código abierto.

## Las dos funciones
- **Map:** recibe pares `<clave, valor>` de entrada y produce pares **intermedios** `<k', v'>`. Divide y paraleliza.
- **Reduce:** recibe cada clave intermedia con **todos sus valores** y los combina en un resultado conciso. Agrega y consolida.

Entre ambas, el framework hace el **shuffle y sort**: agrupa los pares intermedios por clave y los envía al reductor correspondiente.

```
entrada → [split] → map → (k', v') → shuffle/sort → (k', [v', v', …]) → reduce → salida
```

## Ejemplo: contar palabras en consultas de usuarios
La clase plantea la entrada `<queryID, QueryText>`.
```
map(queryID, texto):
    para cada palabra p en texto: emitir(p, 1)
reduce(palabra, lista_de_unos):
    emitir(palabra, suma(lista_de_unos))
```
```
Entrada:  <q1, "big data hadoop">  <q2, "big data spark">
Map:      (big,1) (data,1) (hadoop,1) (big,1) (data,1) (spark,1)
Shuffle:  big→[1,1]  data→[1,1]  hadoop→[1]  spark→[1]
Reduce:   (big,2) (data,2) (hadoop,1) (spark,1)
```

## ➕ Más ejemplos de diseño
| Problema | Map emite | Reduce |
|---|---|---|
| Ventas por ciudad | `(ciudad, monto)` | suma |
| Máxima temperatura por año | `(año, temp)` | máximo |
| Índice invertido | `(palabra, idDocumento)` | lista de documentos |
| Visitas por página en un log | `(página, 1)` | suma |

➕ **Combiner:** un mini-reduce en cada nodo mapeador (por ejemplo, sumar los 1 localmente) reduce el tráfico de red en el shuffle. Solo sirve para operaciones asociativas y conmutativas (suma, máximo).

## Arquitectura y ventajas
Los datos de entrada se dividen en fragmentos procesados en paralelo por varios nodos; cada uno aplica map a su fragmento.
1. **Escalabilidad:** añadir nodos para más datos.
2. **Tolerancia a fallos:** si un nodo falla, su tarea se reprograma en otro.
3. **Simplicidad:** el programador solo escribe map y reduce; el framework reparte, sincroniza y recupera fallos.
➕ 4. **Localidad de datos:** el cómputo se lleva a donde están los datos (en HDFS), no al revés.

## Casos de uso
Procesamiento por lotes a gran escala, análisis de datos y minería, entrenamiento de modelos, aplicaciones web de alto tráfico (logs), computación en la nube.

## Optimización
- Ajustar **tamaño de bloque**, número de **mappers y reducers**, memoria asignada.
- **Compresión** de datos: menos disco y red.
- **Particionamiento** inteligente para repartir el trabajo de forma equilibrada (➕ evitar claves «calientes» que sobrecargan un reductor).

## Seguridad y privacidad
Cifrado, control de acceso (autenticación y autorización), auditoría y monitoreo, cumplimiento de normas de protección de datos.

## ➕ Limitaciones y futuro
MapReduce escribe resultados intermedios a disco entre etapas: es lento para algoritmos **iterativos** (machine learning) y consultas interactivas. **Apache Spark** mantiene los datos en memoria y suele ser mucho más rápido; también hay procesamiento de **flujos** en tiempo real (Flink, Storm, Kafka Streams).

## Fuentes originales

- [[Humano/Materias/Business Intelligence y Big Data/SEGUNDO PARCIAL/8. Introducción a MapReduce]]

## Retroalimentación

Crea un comentario con `./estudiar.sh comentar`. Los comentarios se conservan fuera de esta nota para no perderlos al regenerar.
