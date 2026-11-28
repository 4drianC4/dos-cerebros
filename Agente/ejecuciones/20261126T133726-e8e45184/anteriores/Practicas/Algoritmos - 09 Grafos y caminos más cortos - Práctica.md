---
origen: ia
estado: pendiente_revision_humana
perfil: estudio
materia: algoritmos
tipo: practica
ejecucion: 20261126T132925-5463afde
fuentes: ["Humano/Materias/Algoritmos/Practica para parciales/Practica tercer parcial/Grafos.md", "Humano/Materias/Algoritmos/Practica para parciales/Practica tercer parcial/1. Guía de Estudio de Grafos.md", "Humano/Materias/Algoritmos/Practica para parciales/Practica tercer parcial/MapaConceptualGrafos.canvas", "Humano/Materias/Algoritmos/Practica para parciales/Practica tercer parcial/0. Index Apuntes para el parcial.md"]
tags: [dos-cerebros, ia, practica, algoritmos]
---
# Algoritmos Avanzados · 09 Grafos y caminos más cortos · Práctica

> [!warning] Propuesta de IA
> Pendiente de revisión humana. No sustituye las fuentes ni acredita dominio.

[[Humano/Estudio/algoritmos/Algoritmos - Mapa de estudio|Mapa de estudio]] · [[Humano/Estudio/algoritmos/Apuntes/Algoritmos - 09 Grafos y caminos más cortos|Apunte]] · [[Humano/Estudio/algoritmos/Observaciones/Algoritmos - 09 Grafos y caminos más cortos - Observaciones|Observaciones]] · [[Humano/Estudio/algoritmos/Soluciones/Algoritmos - 09 Grafos y caminos más cortos - Soluciones|Soluciones]]

Resuelve sin mirar el apunte. Niveles: ● recordar · ●● aplicar · ●●● analizar.

### P1 · ● Elegir algoritmo
¿Qué algoritmo usarías para caminos mínimos desde un origen en: (a) grafo sin pesos; (b) pesos positivos; (c) pesos con algunos negativos; (d) DAG?
[[Humano/Estudio/algoritmos/Soluciones/Algoritmos - 09 Grafos y caminos más cortos - Soluciones#Solución P1|Ver solución]]

### P2 · ●● Dijkstra
Grafo dirigido: A→B 4, A→C 2, C→B 1, B→D 5, C→D 8, C→E 10, D→E 2. Aplica Dijkstra desde A con una tabla por iteración.
[[Humano/Estudio/algoritmos/Soluciones/Algoritmos - 09 Grafos y caminos más cortos - Soluciones#Solución P2|Ver solución]]

### P3 · ●● Pesos negativos
Construye un grafo de 3 vértices donde Dijkstra dé una distancia incorrecta y muestra qué haría Bellman-Ford.
[[Humano/Estudio/algoritmos/Soluciones/Algoritmos - 09 Grafos y caminos más cortos - Soluciones#Solución P3|Ver solución]]

### P4 · ●● Orden topológico
Aristas: a→b, a→c, b→d, c→d, d→e. Da un orden topológico y explica cómo se obtiene con DFS.
[[Humano/Estudio/algoritmos/Soluciones/Algoritmos - 09 Grafos y caminos más cortos - Soluciones#Solución P4|Ver solución]]

### P5 · ●● Kruskal
Aristas: AB 1, BC 4, AC 3, CD 2, BD 5. Calcula el árbol de expansión mínima y su peso.
[[Humano/Estudio/algoritmos/Soluciones/Algoritmos - 09 Grafos y caminos más cortos - Soluciones#Solución P5|Ver solución]]

### P6 · ●●● Complejidades
Da la complejidad de BFS, DFS, Dijkstra (con montículo binario), Bellman-Ford y caminos en DAG, y justifica una de ellas.
[[Humano/Estudio/algoritmos/Soluciones/Algoritmos - 09 Grafos y caminos más cortos - Soluciones#Solución P6|Ver solución]]

## Fuentes originales

- [[Humano/Materias/Algoritmos/Practica para parciales/Practica tercer parcial/Grafos]]
- [[Humano/Materias/Algoritmos/Practica para parciales/Practica tercer parcial/1. Guía de Estudio de Grafos]]
- [[Humano/Materias/Algoritmos/Practica para parciales/Practica tercer parcial/MapaConceptualGrafos.canvas]]
- [[Humano/Materias/Algoritmos/Practica para parciales/Practica tercer parcial/0. Index Apuntes para el parcial]]

## Retroalimentación

Crea un comentario con `./estudiar.sh comentar`. Los comentarios se conservan fuera de esta nota para no perderlos al regenerar.
