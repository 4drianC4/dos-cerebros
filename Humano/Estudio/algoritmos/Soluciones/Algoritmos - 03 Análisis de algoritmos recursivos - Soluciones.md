---
origen: ia
estado: pendiente_revision_humana
perfil: estudio
materia: algoritmos
tipo: soluciones
ejecucion: 20261126T133726-e8e45184
fuentes: ["Humano/Materias/Algoritmos/examenesPasados/PP/Algoritmos Avanzados/Ejercicio Recursivo.md", "Humano/Materias/Algoritmos/Draws/analisis de algoritmos.excalidraw.md"]
tags: [dos-cerebros, ia, soluciones, algoritmos]
---
# Algoritmos Avanzados · 03 Análisis de algoritmos recursivos · Soluciones

> [!warning] Propuesta de IA
> Pendiente de revisión humana. No sustituye las fuentes ni acredita dominio.

[[Humano/Estudio/algoritmos/Algoritmos - Mapa de estudio|Mapa de estudio]] · [[Humano/Estudio/algoritmos/Apuntes/Algoritmos - 03 Análisis de algoritmos recursivos|Apunte]] · [[Humano/Estudio/algoritmos/Observaciones/Algoritmos - 03 Análisis de algoritmos recursivos - Observaciones|Observaciones]] · [[Humano/Estudio/algoritmos/Practicas/Algoritmos - 03 Análisis de algoritmos recursivos - Práctica|Práctica]]

### Solución P1

| | `a, b` | `n^{log_b a}` | `f(n)` | Caso | Resultado |
|---|---|---|---|---|---|
| a | 2, 2 | `n` | `n` | igual | **Θ(n log n)** |
| b | 1, 2 | `1` | `1` | igual | **Θ(log n)** |
| c | 4, 2 | `n²` | `n` | `f` menor | **Θ(n²)** |
| d | 3, 4 | `n^{0,79}` | `n²` | `f` mayor (regular: `3(n/4)² ≤ ¾ n²`) | **Θ(n²)** |
| e | 8, 2 | `n³` | `n²` | `f` menor | **Θ(n³)** |

### Solución P2
`T(n) = T(n−1) + n = T(n−2) + (n−1) + n = … = T(1) + 2 + 3 + … + n = n(n+1)/2`. Orden **Θ(n²)**.

### Solución P3
`T(n) = 2T(n−1) + 1 = 4T(n−2) + 2 + 1 = … = 2^k T(n−k) + (2^{k} − 1)`. Con `k = n`: `T(n) = 2ⁿ − 1` → **Θ(2ⁿ)**.

### Solución P4
`T(1) = c`, `T(n) = T(n/2) + c`.
- Expansión: `T(n) = T(n/2^k) + kc`; con `k = log₂ n`, `T(n) = c + c log₂ n`.
- Maestro: `a = 1, b = 2`, `n⁰ = 1 = f(n)` → caso igual → **Θ(log n)**.

### Solución P5
a) El tamaño se reduce **restando** 1, no dividiendo por `b > 1`. Por expansión: `T(n) = T(1) + (n−1)` → **Θ(n)**.
b) `n^{log₂2} = n` y `f(n) = n/log n` es menor que `n`, pero **no polinomialmente** menor (no existe `ε > 0` con `n/log n = O(n^{1−ε})`). Cae en el hueco entre los casos. (Con la extensión de Akra-Bazzi se obtiene `Θ(n log log n)`.)

## Fuentes originales

- [[Humano/Materias/Algoritmos/examenesPasados/PP/Algoritmos Avanzados/Ejercicio Recursivo]]
- [[Humano/Materias/Algoritmos/Draws/analisis de algoritmos.excalidraw]]

## Retroalimentación

Crea un comentario con `./estudiar.sh comentar`. Los comentarios se conservan fuera de esta nota para no perderlos al regenerar.
