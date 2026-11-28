---
origen: ia
estado: pendiente_revision_humana
perfil: estudio
materia: algoritmos
tipo: soluciones
ejecucion: 20261126T133726-e8e45184
fuentes: ["Humano/Materias/Algoritmos/Teoria/2. Eficiencia.md", "Humano/Materias/Algoritmos/Draws/analisis de algoritmos.excalidraw.md", "Humano/Materias/Algoritmos/examenesPasados/PP/Algoritmos Avanzados/For y For.md", "Humano/Materias/Algoritmos/examenesPasados/PP/Algoritmos Avanzados/While y For.md", "Humano/Materias/Algoritmos/examenesPasados/PP/Algoritmos Avanzados/While y While.md", "Humano/Materias/Algoritmos/examenesPasados/PP/Algoritmos Avanzados/primerParcialTeorico.excalidraw.md", "Humano/Materias/Algoritmos/Practica para parciales/Practica primer parcial/Drawing 2026-04-20 11.54.40.excalidraw.md"]
tags: [dos-cerebros, ia, soluciones, algoritmos]
---
# Algoritmos Avanzados · 02 Eficiencia y análisis de algoritmos iterativos · Soluciones

> [!warning] Propuesta de IA
> Pendiente de revisión humana. No sustituye las fuentes ni acredita dominio.

[[Humano/Estudio/algoritmos/Algoritmos - Mapa de estudio|Mapa de estudio]] · [[Humano/Estudio/algoritmos/Apuntes/Algoritmos - 02 Eficiencia y análisis de algoritmos iterativos|Apunte]] · [[Humano/Estudio/algoritmos/Observaciones/Algoritmos - 02 Eficiencia y análisis de algoritmos iterativos - Observaciones|Observaciones]] · [[Humano/Estudio/algoritmos/Practicas/Algoritmos - 02 Eficiencia y análisis de algoritmos iterativos - Práctica|Práctica]]

### Solución P1
a) `n(n+1)/2` · b) `n(n+1)(2n+1)/6` · c) `2^{k+1} − 1` · d) `c·n`.

### Solución P2
Para cada `i` el bucle interno da `i` vueltas: `Σ_{i=1}^{n} i = n(n+1)/2`. Orden **Θ(n²)**.
Error típico: decir `n·n`; la cota es correcta en orden, pero el conteo exacto es la mitad.

### Solución P3
`i` toma los valores `1, 2, 4, …` mientras sea `< n`: son `⌈log₂ n⌉` vueltas externas. Cada una ejecuta `n` veces `op`. Total `n·⌈log₂ n⌉` → **Θ(n log n)**.

### Solución P4
Para cada `i`, el `while` da `⌊log₂ i⌋ + 1` vueltas. Total `Σ_{i=1}^{n} (⌊log₂ i⌋ + 1)`.
- Cota superior: cada término ≤ `log₂ n + 1` → `O(n log n)`.
- Cota inferior: la mitad de los términos (`i ≥ n/2`) valen al menos `log₂(n/2)` → `Ω(n log n)`.
Orden **Θ(n log n)** (también se ve como `log(n!)`).

### Solución P5
`1 < log n < √n < n < n log n < n² < 2ⁿ < n!`

### Solución P6
- Superior: para `n ≥ 1`, `3n² + 5n + 2 ≤ 3n² + 5n² + 2n² = 10n²` → `c₂ = 10`.
- Inferior: `3n² + 5n + 2 ≥ 3n²` para todo `n ≥ 0` → `c₁ = 3`.
- Con `n₀ = 1`: `3n² ≤ f(n) ≤ 10n²`. Por tanto `f(n) = Θ(n²)`.

## Fuentes originales

- [[Humano/Materias/Algoritmos/Teoria/2. Eficiencia]]
- [[Humano/Materias/Algoritmos/Draws/analisis de algoritmos.excalidraw]]
- [[Humano/Materias/Algoritmos/examenesPasados/PP/Algoritmos Avanzados/For y For]]
- [[Humano/Materias/Algoritmos/examenesPasados/PP/Algoritmos Avanzados/While y For]]
- [[Humano/Materias/Algoritmos/examenesPasados/PP/Algoritmos Avanzados/While y While]]
- [[Humano/Materias/Algoritmos/examenesPasados/PP/Algoritmos Avanzados/primerParcialTeorico.excalidraw]]
- [[Humano/Materias/Algoritmos/Practica para parciales/Practica primer parcial/Drawing 2026-04-20 11.54.40.excalidraw]]

## Retroalimentación

Crea un comentario con `./estudiar.sh comentar`. Los comentarios se conservan fuera de esta nota para no perderlos al regenerar.
