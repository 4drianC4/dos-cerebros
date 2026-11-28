---
origen: ia
estado: pendiente_revision_humana
perfil: estudio
materia: algoritmos
tipo: soluciones
ejecucion: 20261126T132925-5463afde
fuentes: ["Humano/Materias/Algoritmos/Teoria/9.4 Programación Dinámica.md", "Humano/Materias/Algoritmos/Practica para parciales/Practica segundo parcial/Problemas Resueltos.md", "Humano/Materias/Algoritmos/Practica para parciales/Practica segundo parcial/Problema2.11.11.2025.excalidraw.md"]
tags: [dos-cerebros, ia, soluciones, algoritmos]
---
# Algoritmos Avanzados · 08 Programación dinámica · Soluciones

> [!warning] Propuesta de IA
> Pendiente de revisión humana. No sustituye las fuentes ni acredita dominio.

[[Humano/Estudio/algoritmos/Algoritmos - Mapa de estudio|Mapa de estudio]] · [[Humano/Estudio/algoritmos/Apuntes/Algoritmos - 08 Programación dinámica|Apunte]] · [[Humano/Estudio/algoritmos/Observaciones/Algoritmos - 08 Programación dinámica - Observaciones|Observaciones]] · [[Humano/Estudio/algoritmos/Practicas/Algoritmos - 08 Programación dinámica - Práctica|Práctica]]

### Solución P1
**Subestructura óptima** (la solución óptima contiene soluciones óptimas de subproblemas) y **subproblemas solapados** (se repiten).
Top-down: recursión con memoria, calcula bajo demanda. Bottom-up: tabla llenada desde los casos base, sin pila de recursión.

### Solución P2
`r[n] = max_{1≤i≤n} (pᵢ + r[n−i])`, `r[0] = 0`.
`r[1] = 1` · `r[2] = max(1+1, 5) = 5` · `r[3] = max(1+5, 5+1, 8) = 8` · `r[4] = max(1+8, 5+5, 8+1, 9) = 10`.
**10**, cortando en 2 + 2.

### Solución P3
`dp[i]` = longitud de la LIS que **termina** en `i`: `[1, 1, 1, 2, 2, 3, 4, 4]`.
Longitud **4**, por ejemplo `2, 3, 7, 18` (o `2, 5, 7, 101`). Costo Θ(n²); con búsqueda binaria, Θ(n log n).

### Solución P4
`dp[i][w] = max(dp[i−1][w], vᵢ + dp[i−1][w−wᵢ])`.

| obj \ w | 0 | 1 | 2 | 3 | 4 | 5 |
|---|---|---|---|---|---|---|
| 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| (2,3) | 0 | 0 | 3 | 3 | 3 | 3 |
| (3,4) | 0 | 0 | 3 | 4 | 4 | 7 |
| (4,5) | 0 | 0 | 3 | 4 | 5 | 7 |
| (5,6) | 0 | 0 | 3 | 4 | 5 | 7 |

Óptimo **7**. Reconstrucción: `dp[4][5] = dp[3][5]` → no se toma el 4.º ni el 3.º; `dp[2][5] ≠ dp[1][5]` → se toma (3,4) y queda `w = 2` → se toma (2,3). Objetos 1 y 2.

### Solución P5
`dp[m] = 1 + min(dp[m−c])` para las monedas `c ≤ m`.
`dp = [0, 1, 2, 1, 1, 2, 2]` → para 6: **2** monedas (3 + 3).

### Solución P6
**3**: `k→s` (sustitución), `e→i` (sustitución), insertar `g` al final.
La última celda de la tabla de 7×8 vale 3. No puede ser menos: la subsecuencia común más larga es `ittn` (4 letras), y `sitting` tiene 7, así que hacen falta al menos 7 − 4 = 3 operaciones.

## Fuentes originales

- [[Humano/Materias/Algoritmos/Teoria/9.4 Programación Dinámica]]
- [[Humano/Materias/Algoritmos/Practica para parciales/Practica segundo parcial/Problemas Resueltos]]
- [[Humano/Materias/Algoritmos/Practica para parciales/Practica segundo parcial/Problema2.11.11.2025.excalidraw]]

## Retroalimentación

Crea un comentario con `./estudiar.sh comentar`. Los comentarios se conservan fuera de esta nota para no perderlos al regenerar.
