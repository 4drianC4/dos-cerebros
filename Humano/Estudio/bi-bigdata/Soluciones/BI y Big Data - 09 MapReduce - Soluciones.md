---
origen: ia
estado: pendiente_revision_humana
perfil: estudio
materia: bi-bigdata
tipo: soluciones
ejecucion: 20261126T134405-e22bcfd2
fuentes: ["Humano/Materias/Business Intelligence y Big Data/SEGUNDO PARCIAL/8. Introducción a MapReduce.md"]
tags: [dos-cerebros, ia, soluciones, bi-bigdata]
---
# Business Intelligence y Big Data · 09 MapReduce · Soluciones

> [!warning] Propuesta de IA
> Pendiente de revisión humana. No sustituye las fuentes ni acredita dominio.

[[Humano/Estudio/bi-bigdata/BI y Big Data - Mapa de estudio|Mapa de estudio]] · [[Humano/Estudio/bi-bigdata/Apuntes/BI y Big Data - 09 MapReduce|Apunte]] · [[Humano/Estudio/bi-bigdata/Observaciones/BI y Big Data - 09 MapReduce - Observaciones|Observaciones]] · [[Humano/Estudio/bi-bigdata/Practicas/BI y Big Data - 09 MapReduce - Práctica|Práctica]]

### Solución P1
- **Map:** (big,1) (data,1) (big,1) · (data,1) (science,1) · (big,1) (science,1).
- **Shuffle:** big → [1,1,1]; data → [1,1]; science → [1,1].
- **Reduce:** **big 3, data 2, science 2**.

### Solución P2
- `map(registro)`: emitir `(año, temperatura)`.
- `reduce(año, temps)`: emitir `(año, max(temps))`.
Sí: el máximo es asociativo y conmutativo, así que el combiner puede ser la misma función reduce.

### Solución P3
- `map(compra)`: emitir `(cliente, (monto, 1))`.
- `combiner(cliente, pares)`: emitir `(cliente, (Σ montos, Σ conteos))`.
- `reduce(cliente, pares)`: `S = Σ montos`, `C = Σ conteos` → emitir `(cliente, S / C)`.
No se promedian promedios: se acumulan sumas y conteos.

### Solución P4
- `map(doc_id, texto)`: por cada palabra distinta, emitir `(palabra, doc_id)`.
- `reduce(palabra, docs)`: emitir `(palabra, lista ordenada sin repetidos de docs)`.

## Fuentes originales

- [[Humano/Materias/Business Intelligence y Big Data/SEGUNDO PARCIAL/8. Introducción a MapReduce]]

## Retroalimentación

Crea un comentario con `./estudiar.sh comentar`. Los comentarios se conservan fuera de esta nota para no perderlos al regenerar.
