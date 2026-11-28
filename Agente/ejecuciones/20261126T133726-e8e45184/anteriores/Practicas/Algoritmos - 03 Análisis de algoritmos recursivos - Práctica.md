---
origen: ia
estado: pendiente_revision_humana
perfil: estudio
materia: algoritmos
tipo: practica
ejecucion: 20261126T132925-5463afde
fuentes: ["Humano/Materias/Algoritmos/examenesPasados/PP/Algoritmos Avanzados/Ejercicio Recursivo.md", "Humano/Materias/Algoritmos/Draws/analisis de algoritmos.excalidraw.md"]
tags: [dos-cerebros, ia, practica, algoritmos]
---
# Algoritmos Avanzados · 03 Análisis de algoritmos recursivos · Práctica

> [!warning] Propuesta de IA
> Pendiente de revisión humana. No sustituye las fuentes ni acredita dominio.

[[Humano/Estudio/algoritmos/Algoritmos - Mapa de estudio|Mapa de estudio]] · [[Humano/Estudio/algoritmos/Apuntes/Algoritmos - 03 Análisis de algoritmos recursivos|Apunte]] · [[Humano/Estudio/algoritmos/Observaciones/Algoritmos - 03 Análisis de algoritmos recursivos - Observaciones|Observaciones]] · [[Humano/Estudio/algoritmos/Soluciones/Algoritmos - 03 Análisis de algoritmos recursivos - Soluciones|Soluciones]]

Resuelve sin mirar el apunte. Niveles: ● recordar · ●● aplicar · ●●● analizar.

### P1 · ● Teorema maestro directo
Resuelve: (a) `2T(n/2) + n`, (b) `T(n/2) + 1`, (c) `4T(n/2) + n`, (d) `3T(n/4) + n²`, (e) `8T(n/2) + n²`.
[[Humano/Estudio/algoritmos/Soluciones/Algoritmos - 03 Análisis de algoritmos recursivos - Soluciones#Solución P1|Ver solución]]

### P2 · ●● Sustitución con resta
`T(1) = 1`, `T(n) = T(n−1) + n`. Expande y da la forma cerrada.
[[Humano/Estudio/algoritmos/Soluciones/Algoritmos - 03 Análisis de algoritmos recursivos - Soluciones#Solución P2|Ver solución]]

### P3 · ●● Torres de Hanói
`T(0) = 0`, `T(n) = 2T(n−1) + 1`. Resuelve por expansión.
[[Humano/Estudio/algoritmos/Soluciones/Algoritmos - 03 Análisis de algoritmos recursivos - Soluciones#Solución P3|Ver solución]]

### P4 · ●● Búsqueda binaria recursiva
Escribe la recurrencia de la búsqueda binaria recursiva y resuélvela por los dos métodos.
[[Humano/Estudio/algoritmos/Soluciones/Algoritmos - 03 Análisis de algoritmos recursivos - Soluciones#Solución P4|Ver solución]]

### P5 · ●●● Límites del teorema
Explica por qué el teorema maestro (versión de clase) no se aplica a: (a) `T(n) = T(n−1) + 1`; (b) `T(n) = 2T(n/2) + n/log n`. Resuelve (a).
[[Humano/Estudio/algoritmos/Soluciones/Algoritmos - 03 Análisis de algoritmos recursivos - Soluciones#Solución P5|Ver solución]]

## Fuentes originales

- [[Humano/Materias/Algoritmos/examenesPasados/PP/Algoritmos Avanzados/Ejercicio Recursivo]]
- [[Humano/Materias/Algoritmos/Draws/analisis de algoritmos.excalidraw]]

## Retroalimentación

Crea un comentario con `./estudiar.sh comentar`. Los comentarios se conservan fuera de esta nota para no perderlos al regenerar.
