---
origen: ia
estado: pendiente_revision_humana
perfil: estudio
materia: npl
tipo: soluciones
ejecucion: 20261126T134833-09fdfbf6
fuentes: ["Humano/Materias/NPL/Teoría.md"]
tags: [dos-cerebros, ia, soluciones, npl]
---
# Procesamiento de Lenguaje Natural · 01 Representar texto con vectores · Soluciones

> [!warning] Propuesta de IA
> Pendiente de revisión humana. No sustituye las fuentes ni acredita dominio.

[[Humano/Estudio/npl/PLN - Mapa de estudio|Mapa de estudio]] · [[Humano/Estudio/npl/Apuntes/PLN - 01 Representar texto con vectores|Apunte]] · [[Humano/Estudio/npl/Observaciones/PLN - 01 Representar texto con vectores - Observaciones|Observaciones]] · [[Humano/Estudio/npl/Practicas/PLN - 01 Representar texto con vectores - Práctica|Práctica]]

### Solución P1
gato `(1,0,0,0)`, perro `(0,1,0,0)`, come `(0,0,1,0)`, duerme `(0,0,0,1)`. Coseno(gato, perro) = **0**: one-hot no captura que ambos son animales.

### Solución P2
`a·b = 2 + 2 + 0 = 4`; `‖a‖ = √5`, `‖b‖ = √6` → `4 / √30 ≈` **0,730**.
`c = 2a` → coseno **1** (misma dirección).

### Solución P3
Euclidiana: `√(81 + 81) ≈ 12,7` (parecen muy distintos). Coseno: **1** (misma proporción). El coseno refleja mejor el tema; la euclidiana castiga la longitud.

### Solución P4

| | Conteos (50 000) | Embedding (300) |
|---|---|---|
| Tamaño | enorme y disperso | compacto y denso |
| Significado | solo coincidencia exacta de palabras | palabras similares quedan cerca |
| Fuera del vocabulario | no se representan | tampoco con word2vec; sí con subpalabras (fastText, transformers) |

## Fuentes originales

- [[Humano/Materias/NPL/Teoría]]

## Retroalimentación

Crea un comentario con `./estudiar.sh comentar`. Los comentarios se conservan fuera de esta nota para no perderlos al regenerar.
