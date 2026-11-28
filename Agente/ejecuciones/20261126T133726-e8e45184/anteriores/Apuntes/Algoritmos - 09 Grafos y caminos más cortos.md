---
origen: ia
estado: pendiente_revision_humana
perfil: estudio
materia: algoritmos
tipo: apunte
ejecucion: 20261126T132925-5463afde
fuentes: ["Humano/Materias/Algoritmos/Practica para parciales/Practica tercer parcial/Grafos.md", "Humano/Materias/Algoritmos/Practica para parciales/Practica tercer parcial/1. Guía de Estudio de Grafos.md", "Humano/Materias/Algoritmos/Practica para parciales/Practica tercer parcial/MapaConceptualGrafos.canvas", "Humano/Materias/Algoritmos/Practica para parciales/Practica tercer parcial/0. Index Apuntes para el parcial.md"]
tags: [dos-cerebros, ia, apunte, algoritmos]
---
# Algoritmos Avanzados · 09 Grafos y caminos más cortos

> [!info] Apunte mejorado por IA
> Reescrito y ampliado a partir de tus apuntes originales (lista al final). Las secciones con ➕ añaden conocimiento que no estaba en clase. Pendiente de revisión humana.

[[Humano/Estudio/algoritmos/Algoritmos - Mapa de estudio|Mapa de estudio]] · [[Humano/Estudio/algoritmos/Observaciones/Algoritmos - 09 Grafos y caminos más cortos - Observaciones|Observaciones]] · [[Humano/Estudio/algoritmos/Practicas/Algoritmos - 09 Grafos y caminos más cortos - Práctica|Práctica]] · [[Humano/Estudio/algoritmos/Soluciones/Algoritmos - 09 Grafos y caminos más cortos - Soluciones|Soluciones]]

> [!note] El archivo de teoría «6. Grafos» está vacío; este apunte se basa en las guías del tercer parcial y se amplía.

## ➕ Conceptos básicos
- **Grafo** `G = (V, E)`: vértices y aristas; **dirigido** o no; **ponderado** si las aristas tienen peso.
- **Representación:** matriz de adyacencia (O(V²) memoria, consulta O(1)) o listas de adyacencia (O(V + E), mejor para grafos dispersos).
- **Camino**, **ciclo**, **grafo conexo**, **DAG** (dirigido acíclico).

## Distancia
La **distancia entre dos nodos es el camino más corto entre ellos**. Como puede haber muchas rutas, el algoritmo adecuado depende de las propiedades del grafo:

| Grafo | Algoritmo | Complejidad |
|---|---|---|
| Sin pesos | BFS | O(V + E) |
| Pesos ≥ 0 | Dijkstra | O((V + E) log V) con montículo |
| Pesos negativos (sin ciclos negativos) | Bellman-Ford | O(V · E) |
| DAG | orden topológico (DFS) + relajación | O(V + E) |
| ➕ Todos los pares | Floyd-Warshall | O(V³) |

## BFS (búsqueda en amplitud)
Desde el origen descubre primero los nodos a distancia 1, luego a distancia 2, etc., usando una **cola**. En grafos sin pesos, el primer momento en que se alcanza un nodo da su distancia mínima.
```
BFS(G, s):
   dist[v] = ∞ para todo v; dist[s] = 0; cola Q = [s]
   mientras Q no vacía:
      u = desencolar(Q)
      para cada vecino v de u:
         si dist[v] == ∞: dist[v] = dist[u] + 1; padre[v] = u; encolar(Q, v)
```

## Dijkstra
Generaliza BFS a pesos positivos. Idea del «reloj de alarma» de clase: en vez de partir cada arista de peso w en w aristas unitarias (nodos «dummy»), se programa una alarma para el momento en que se llegaría a cada nodo; la siguiente alarma que suena es el nodo más cercano. Eso es una **cola de prioridad**.
```
dist[s] = 0; resto ∞; Q = todos los nodos (por dist)
mientras Q no vacía:
   u = extraer_min(Q)
   para cada (u, v, w): si dist[u] + w < dist[v]: dist[v] = dist[u] + w   // relajar
```
**Limitación:** falla con aristas negativas, porque da por definitivo un nodo que luego podría mejorar.

➕ Ejemplo: A→B 4, A→C 1, C→B 2, B→D 1, C→D 5. Desde A: C = 1, B = 3 (vía C), D = 4 (vía C, B).

## Bellman-Ford
Relaja **todas** las aristas **|V| − 1 veces** (un camino mínimo tiene a lo sumo |V| − 1 aristas). Acepta pesos negativos. ➕ Si en una pasada |V| aún se puede mejorar alguna distancia, hay un **ciclo negativo** (el problema no tiene solución).

## DAG
Sin ciclos, basta obtener un **orden topológico** con **DFS** y relajar las aristas en ese orden: O(V + E). ➕ Con pesos negados da el **camino más largo**, útil en planificación de proyectos (ruta crítica).

## ➕ DFS (búsqueda en profundidad)
Avanza lo más lejos posible antes de retroceder (pila o recursión). Sirve para orden topológico, detectar ciclos, componentes conexas y fuertemente conexas.

## Inicialización común
Dijkstra y Bellman-Ford empiezan con `dist[s] = 0` y `dist[v] = ∞` para el resto; luego solo **relajan** aristas.

## ➕ Árboles de expansión mínima
Kruskal y Prim (ver tema 07): conectan todos los nodos con costo mínimo; no es lo mismo que caminos más cortos.

## Fuentes originales

- [[Humano/Materias/Algoritmos/Practica para parciales/Practica tercer parcial/Grafos]]
- [[Humano/Materias/Algoritmos/Practica para parciales/Practica tercer parcial/1. Guía de Estudio de Grafos]]
- [[Humano/Materias/Algoritmos/Practica para parciales/Practica tercer parcial/MapaConceptualGrafos.canvas]]
- [[Humano/Materias/Algoritmos/Practica para parciales/Practica tercer parcial/0. Index Apuntes para el parcial]]

## Retroalimentación

Crea un comentario con `./estudiar.sh comentar`. Los comentarios se conservan fuera de esta nota para no perderlos al regenerar.
