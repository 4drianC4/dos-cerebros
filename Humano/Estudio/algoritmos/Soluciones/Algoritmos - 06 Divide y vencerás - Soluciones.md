---
origen: ia
estado: pendiente_revision_humana
perfil: estudio
materia: algoritmos
tipo: soluciones
ejecucion: 20261126T133726-e8e45184
fuentes: ["Humano/Materias/Algoritmos/Teoria/9.2 Divide para vencer.md", "Humano/Materias/Algoritmos/Practica para parciales/Practica segundo parcial/Problemas Resueltos.md"]
tags: [dos-cerebros, ia, soluciones, algoritmos]
---
# Algoritmos Avanzados · 06 Divide y vencerás · Soluciones

> [!warning] Propuesta de IA
> Pendiente de revisión humana. No sustituye las fuentes ni acredita dominio.

[[Humano/Estudio/algoritmos/Algoritmos - Mapa de estudio|Mapa de estudio]] · [[Humano/Estudio/algoritmos/Apuntes/Algoritmos - 06 Divide y vencerás|Apunte]] · [[Humano/Estudio/algoritmos/Observaciones/Algoritmos - 06 Divide y vencerás - Observaciones|Observaciones]] · [[Humano/Estudio/algoritmos/Practicas/Algoritmos - 06 Divide y vencerás - Práctica|Práctica]]

### Solución P1
Dividir en subproblemas **del mismo tipo** y menor tamaño; vencerlos recursivamente (caso base directo); combinar. Los subproblemas deben ser **independientes** (no solapados).

### Solución P2
1 vs 2 → 1 · 2 vs 3 → 2 · 5 vs 3 → 3 · 5 vs 9 → 5 · 8 vs 9 → 8 · queda 9 y se copia.
Resultado `[1, 2, 3, 5, 8, 9]` con **5 comparaciones** (como máximo `n₁ + n₂ − 1`).

### Solución P3
**2 pesadas.** Grupos de 3, 3 y 3. Se pesan dos grupos: si equilibran, la falsa está en el tercero; si no, en el más liviano. Con ese grupo de 3 se pesa 1 contra 1: si equilibran, es la tercera. En general `⌈log₃ 9⌉ = 2`.

### Solución P4
- Pivote 7: menores `[2, 4, 1]`, mayores `[9, 8]`. El pivote queda en la posición 4 (1-indexado). Como `k = 3 < 4`, se busca a la izquierda.
- `[2, 4, 1]`, pivote 2: menores `[1]`, mayores `[4]`. El pivote queda en la posición 2. Como `k = 3 > 2`, se busca a la derecha con `k = 3 − 2 = 1`.
- `[4]` → **4**. Comprobación: ordenado `1, 2, 4, 7, 8, 9`.

### Solución P5
a) `45 | 93` → `93 + 45 = 138` → `1 | 38` → `39` → no es múltiplo de 11 → **no divisible** (4593 = 11·417 + 6).
b) `12 | 34 | 53` → `53 + 34 + 12 = 99 = 9·11` → **divisible** (123453 = 11·11223).
Funciona porque `100 ≡ 1 (mod 11)`.

### Solución P6
a) `[4, −1, 2, 1]`, suma **6**.
b) Se divide por la mitad; la respuesta es el máximo entre (1) la mejor de la mitad izquierda, (2) la mejor de la derecha y (3) la mejor que **cruza el centro**, que se obtiene extendiendo desde el centro hacia cada lado en Θ(n). `T(n) = 2T(n/2) + Θ(n) = Θ(n log n)`.

## Fuentes originales

- [[Humano/Materias/Algoritmos/Teoria/9.2 Divide para vencer]]
- [[Humano/Materias/Algoritmos/Practica para parciales/Practica segundo parcial/Problemas Resueltos]]

## Retroalimentación

Crea un comentario con `./estudiar.sh comentar`. Los comentarios se conservan fuera de esta nota para no perderlos al regenerar.
