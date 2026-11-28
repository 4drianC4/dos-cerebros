---
origen: ia
estado: pendiente_revision_humana
perfil: estudio
materia: algoritmos
tipo: practica
ejecucion: 20261126T132925-5463afde
fuentes: ["Humano/Materias/Algoritmos/Teoria/2. Eficiencia.md", "Humano/Materias/Algoritmos/Draws/analisis de algoritmos.excalidraw.md", "Humano/Materias/Algoritmos/examenesPasados/PP/Algoritmos Avanzados/For y For.md", "Humano/Materias/Algoritmos/examenesPasados/PP/Algoritmos Avanzados/While y For.md", "Humano/Materias/Algoritmos/examenesPasados/PP/Algoritmos Avanzados/While y While.md", "Humano/Materias/Algoritmos/examenesPasados/PP/Algoritmos Avanzados/primerParcialTeorico.excalidraw.md", "Humano/Materias/Algoritmos/Practica para parciales/Practica primer parcial/Drawing 2026-04-20 11.54.40.excalidraw.md"]
tags: [dos-cerebros, ia, practica, algoritmos]
---
# Algoritmos Avanzados · 02 Eficiencia y análisis de algoritmos iterativos · Práctica

> [!warning] Propuesta de IA
> Pendiente de revisión humana. No sustituye las fuentes ni acredita dominio.

[[Humano/Estudio/algoritmos/Algoritmos - Mapa de estudio|Mapa de estudio]] · [[Humano/Estudio/algoritmos/Apuntes/Algoritmos - 02 Eficiencia y análisis de algoritmos iterativos|Apunte]] · [[Humano/Estudio/algoritmos/Observaciones/Algoritmos - 02 Eficiencia y análisis de algoritmos iterativos - Observaciones|Observaciones]] · [[Humano/Estudio/algoritmos/Soluciones/Algoritmos - 02 Eficiencia y análisis de algoritmos iterativos - Soluciones|Soluciones]]

Resuelve sin mirar el apunte. Niveles: ● recordar · ●● aplicar · ●●● analizar.

### P1 · ● Sumatorias
Da la forma cerrada de: (a) `Σ_{i=1}^{n} i`, (b) `Σ_{i=1}^{n} i²`, (c) `Σ_{i=0}^{k} 2^i`, (d) `Σ_{i=1}^{n} c`.
[[Humano/Estudio/algoritmos/Soluciones/Algoritmos - 02 Eficiencia y análisis de algoritmos iterativos - Soluciones#Solución P1|Ver solución]]

### P2 · ●● Bucles dependientes
```
for i := 1 to n do
    for j := 1 to i do
        x := x + 1
```
¿Cuántas veces se ejecuta `x := x + 1`? Da el orden.
[[Humano/Estudio/algoritmos/Soluciones/Algoritmos - 02 Eficiencia y análisis de algoritmos iterativos - Soluciones#Solución P2|Ver solución]]

### P3 · ●● Duplicación
```
i := 1
while i < n do
    for j := 1 to n do  op
    i := i * 2
```
Calcula el número de `op` y el orden.
[[Humano/Estudio/algoritmos/Soluciones/Algoritmos - 02 Eficiencia y análisis de algoritmos iterativos - Soluciones#Solución P3|Ver solución]]

### P4 · ●● División interna
```
for i := 1 to n do
    j := i
    while j > 0 do  j := j div 2
```
Da el orden de crecimiento justificándolo.
[[Humano/Estudio/algoritmos/Soluciones/Algoritmos - 02 Eficiencia y análisis de algoritmos iterativos - Soluciones#Solución P4|Ver solución]]

### P5 · ● Ordenar funciones
Ordena de menor a mayor crecimiento: `n!`, `n log n`, `2ⁿ`, `log n`, `n²`, `√n`, `n`, `1`.
[[Humano/Estudio/algoritmos/Soluciones/Algoritmos - 02 Eficiencia y análisis de algoritmos iterativos - Soluciones#Solución P5|Ver solución]]

### P6 · ●●● Definición formal
Demuestra con la definición que `3n² + 5n + 2 = Θ(n²)` dando `c₁`, `c₂` y `n₀`.
[[Humano/Estudio/algoritmos/Soluciones/Algoritmos - 02 Eficiencia y análisis de algoritmos iterativos - Soluciones#Solución P6|Ver solución]]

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
