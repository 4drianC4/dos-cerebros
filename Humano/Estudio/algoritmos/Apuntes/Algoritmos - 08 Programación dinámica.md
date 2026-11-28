---
origen: ia
estado: pendiente_revision_humana
perfil: estudio
materia: algoritmos
tipo: apunte
ejecucion: 20261126T133726-e8e45184
fuentes: ["Humano/Materias/Algoritmos/Teoria/9.4 Programación Dinámica.md", "Humano/Materias/Algoritmos/Practica para parciales/Practica segundo parcial/Problemas Resueltos.md", "Humano/Materias/Algoritmos/Practica para parciales/Practica segundo parcial/Problema2.11.11.2025.excalidraw.md"]
tags: [dos-cerebros, ia, apunte, algoritmos]
---
# Algoritmos Avanzados · 08 Programación dinámica

> [!info] Apunte mejorado por IA
> Reescrito y ampliado a partir de tus apuntes originales (lista al final). Las secciones con ➕ añaden conocimiento que no estaba en clase. Pendiente de revisión humana.

[[Humano/Estudio/algoritmos/Algoritmos - Mapa de estudio|Mapa de estudio]] · [[Humano/Estudio/algoritmos/Observaciones/Algoritmos - 08 Programación dinámica - Observaciones|Observaciones]] · [[Humano/Estudio/algoritmos/Practicas/Algoritmos - 08 Programación dinámica - Práctica|Práctica]] · [[Humano/Estudio/algoritmos/Soluciones/Algoritmos - 08 Programación dinámica - Soluciones|Soluciones]]

## Idea
Es «divide y vencerás **con memoria**». Se usa cuando los subproblemas **se repiten** (subproblemas superpuestos): cada uno se resuelve **una sola vez** y su respuesta se guarda en una tabla para consultarla después.

Condiciones:
1. **Subestructura óptima:** la solución óptima se arma con soluciones óptimas de subproblemas.
2. **Subproblemas superpuestos.**

## Fibonacci: por qué hace falta memoria
`F(n) = F(n−1) + F(n−2)`. La recursión ingenua recalcula los mismos valores una y otra vez: `F(50)` hace del orden de 2·10¹⁰ llamadas (crecimiento Θ(φⁿ)). Con memoria se calcula cada F(i) una vez → **O(n)**.

## Top-down frente a bottom-up (examen)

| | Top-down (memoización) | Bottom-up (tabulación) |
|---|---|---|
| Forma | recursiva, guarda resultados al volver | iterativa, llena la tabla desde los casos base |
| Calcula | solo los subproblemas necesarios | todos los de la tabla |
| Costo extra | pila de recursión | ninguno; a veces se puede reducir memoria |
```
fib_td(n): si n ≤ 1: retornar n
           si memo[n] existe: retornar memo[n]
           memo[n] = fib_td(n−1) + fib_td(n−2); retornar memo[n]

fib_bu(n): a, b = 0, 1
           repetir n veces: a, b = b, a + b
           retornar a
```

## ➕ Receta para diseñar una PD
1. Definir el **estado**: qué representa `dp[i]` o `dp[i][j]`.
2. Escribir la **recurrencia** (decisión en el estado).
3. Fijar **casos base**.
4. Elegir el **orden** de cálculo.
5. Recuperar la respuesta (y, si se pide, la solución reconstruyendo decisiones).

## Problemas clásicos

### Corte de barras
Precio `p[i]` para cada longitud i. `r[n] = max_{1≤i≤n}(p[i] + r[n−i])`, `r[0] = 0`. O(n²).
➕ Ejemplo (barra de 4 m): p = 1, 5, 8, 9 → r1 = 1, r2 = 5, r3 = 8, r4 = max(9, 1+8, 5+5, 8+1) = **10** (dos piezas de 2 m).

### Subsecuencia incremental más larga (LIS)
`L[i] = 1 + max{L[j] : j < i, A[j] < A[i]}` (o 1). O(n²); ➕ con búsqueda binaria, O(n log n).
Ejemplo de clase: `{4,6,2,8,3,9,4,5}` → `{4,6,8,9}` (longitud 4).
**Variante en matriz (examen):** buscar el camino creciente más largo moviéndose a celdas vecinas. ➕ `dp[i][j] = 1 + max(dp[vecino])` sobre vecinos con valor mayor, calculado con memoización (DFS) o procesando celdas en orden creciente de valor; cada celda se calcula una vez: O(filas · columnas).

### Mochila 0/1
`dp[i][w] = max(dp[i−1][w], v_i + dp[i−1][w − p_i])` si `p_i ≤ w`. O(n·W).
**Observación del examen:** cada fila solo usa la anterior, por lo que basta **un arreglo de tamaño W+1** recorrido de derecha a izquierda: memoria O(W) en lugar de O(n·W).

### Cambio de monedas con PD (examen)
`dp[0] = 0`; `dp[x] = 1 + min{dp[x − c] : c ≤ x}`. Funciona para cualquier sistema de monedas (donde el voraz falla). O(X · número de monedas).
➕ Con {1, 3, 4} y X = 6: dp = 0,1,2,1,1,2,**2**.

### Subarreglo de suma máxima — Kadane (examen)
`mejor_aquí = max(A[i], mejor_aquí + A[i])`; `mejor = max(mejor, mejor_aquí)`. O(n).
➕ `[−2, 1, −3, 4, −1, 2, 1, −5, 4]` → `[4, −1, 2, 1]`, suma **6**.

### ➕ Distancia de edición
Ver tema 11. `dp[i][j] = min(dp[i−1][j] + 1, dp[i][j−1] + 1, dp[i−1][j−1] + [a_i ≠ b_j])`.

### ➕ Caminos mínimos
Bellman-Ford y Floyd-Warshall son programación dinámica (tema 09).

## Fuentes originales

- [[Humano/Materias/Algoritmos/Teoria/9.4 Programación Dinámica]]
- [[Humano/Materias/Algoritmos/Practica para parciales/Practica segundo parcial/Problemas Resueltos]]
- [[Humano/Materias/Algoritmos/Practica para parciales/Practica segundo parcial/Problema2.11.11.2025.excalidraw]]

## Retroalimentación

Crea un comentario con `./estudiar.sh comentar`. Los comentarios se conservan fuera de esta nota para no perderlos al regenerar.
