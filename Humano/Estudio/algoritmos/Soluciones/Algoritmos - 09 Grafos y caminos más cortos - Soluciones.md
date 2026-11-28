---
origen: ia
estado: pendiente_revision_humana
perfil: estudio
materia: algoritmos
tipo: soluciones
ejecucion: 20261126T133726-e8e45184
fuentes: ["Humano/Materias/Algoritmos/Practica para parciales/Practica tercer parcial/Grafos.md", "Humano/Materias/Algoritmos/Practica para parciales/Practica tercer parcial/1. Guía de Estudio de Grafos.md", "Humano/Materias/Algoritmos/Practica para parciales/Practica tercer parcial/MapaConceptualGrafos.canvas", "Humano/Materias/Algoritmos/Practica para parciales/Practica tercer parcial/0. Index Apuntes para el parcial.md"]
tags: [dos-cerebros, ia, soluciones, algoritmos]
---
# Algoritmos Avanzados · 09 Grafos y caminos más cortos · Soluciones

> [!warning] Propuesta de IA
> Pendiente de revisión humana. No sustituye las fuentes ni acredita dominio.

[[Humano/Estudio/algoritmos/Algoritmos - Mapa de estudio|Mapa de estudio]] · [[Humano/Estudio/algoritmos/Apuntes/Algoritmos - 09 Grafos y caminos más cortos|Apunte]] · [[Humano/Estudio/algoritmos/Observaciones/Algoritmos - 09 Grafos y caminos más cortos - Observaciones|Observaciones]] · [[Humano/Estudio/algoritmos/Practicas/Algoritmos - 09 Grafos y caminos más cortos - Práctica|Práctica]]

### Solución P1
a) BFS · b) Dijkstra · c) Bellman-Ford · d) orden topológico + relajación.

### Solución P2

| Paso | Extrae | A | B | C | D | E |
|---|---|---|---|---|---|---|
| 0 | — | 0 | ∞ | ∞ | ∞ | ∞ |
| 1 | A | 0 | 4 | 2 | ∞ | ∞ |
| 2 | C | 0 | 3 | **2** | 10 | 12 |
| 3 | B | 0 | **3** | 2 | 8 | 12 |
| 4 | D | 0 | 3 | 2 | **8** | 10 |
| 5 | E | 0 | 3 | 2 | 8 | **10** |
Distancias finales: A 0, B 3 (A→C→B), C 2, D 8 (A→C→B→D), E 10 (…→D→E).

### Solución P3
A→B 2, A→C 3, C→B −2. Dijkstra extrae B con distancia 2 y lo fija; después, al procesar C, aparece A→C→B = 1, pero B ya está cerrado. Bellman-Ford relaja todas las aristas `V−1 = 2` veces y obtiene `d[B] = 1`. Si tras `V−1` rondas alguna arista aún mejora, hay un ciclo negativo.

### Solución P4
Un orden válido: **a, b, c, d, e** (también a, c, b, d, e). Con DFS, cada vértice se agrega al **inicio** de una lista cuando termina de explorarse (orden inverso de finalización).

### Solución P5
Ordenadas: AB 1, CD 2, AC 3, BC 4, BD 5. Se toman AB, CD, AC (une los dos componentes). BC y BD formarían ciclo. Peso **6**.

### Solución P6
BFS y DFS **O(V+E)** · Dijkstra **O((V+E) log V)** · Bellman-Ford **O(VE)** · DAG **O(V+E)**.
Justificación de BFS: cada vértice entra a la cola una vez y cada lista de adyacencia se recorre una vez.

## Fuentes originales

- [[Humano/Materias/Algoritmos/Practica para parciales/Practica tercer parcial/Grafos]]
- [[Humano/Materias/Algoritmos/Practica para parciales/Practica tercer parcial/1. Guía de Estudio de Grafos]]
- [[Humano/Materias/Algoritmos/Practica para parciales/Practica tercer parcial/MapaConceptualGrafos.canvas]]
- [[Humano/Materias/Algoritmos/Practica para parciales/Practica tercer parcial/0. Index Apuntes para el parcial]]

## Retroalimentación

Crea un comentario con `./estudiar.sh comentar`. Los comentarios se conservan fuera de esta nota para no perderlos al regenerar.
