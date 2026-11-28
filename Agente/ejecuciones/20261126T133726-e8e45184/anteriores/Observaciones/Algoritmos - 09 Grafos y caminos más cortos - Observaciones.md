---
origen: ia
estado: pendiente_revision_humana
perfil: estudio
materia: algoritmos
tipo: observaciones
ejecucion: 20261126T132925-5463afde
fuentes: ["Humano/Materias/Algoritmos/Practica para parciales/Practica tercer parcial/Grafos.md", "Humano/Materias/Algoritmos/Practica para parciales/Practica tercer parcial/1. Guía de Estudio de Grafos.md", "Humano/Materias/Algoritmos/Practica para parciales/Practica tercer parcial/MapaConceptualGrafos.canvas", "Humano/Materias/Algoritmos/Practica para parciales/Practica tercer parcial/0. Index Apuntes para el parcial.md"]
tags: [dos-cerebros, ia, observaciones, algoritmos]
---
# Algoritmos Avanzados · 09 Grafos y caminos más cortos · Observaciones

> [!warning] Propuesta de IA
> Pendiente de revisión humana. No sustituye las fuentes ni acredita dominio.

[[Humano/Estudio/algoritmos/Algoritmos - Mapa de estudio|Mapa de estudio]] · [[Humano/Estudio/algoritmos/Apuntes/Algoritmos - 09 Grafos y caminos más cortos|Apunte]] · [[Humano/Estudio/algoritmos/Practicas/Algoritmos - 09 Grafos y caminos más cortos - Práctica|Práctica]] · [[Humano/Estudio/algoritmos/Soluciones/Algoritmos - 09 Grafos y caminos más cortos - Soluciones|Soluciones]]

## Ideas clave
- Representaciones: matriz de adyacencia (Θ(V²) memoria, consulta O(1)) y lista de adyacencia (Θ(V+E), mejor para grafos dispersos).
- **BFS** da caminos mínimos en número de aristas (grafos sin pesos). **DFS** sirve para orden topológico, componentes y ciclos.
- **Dijkstra:** voraz, pesos **no negativos**, `O((V+E) log V)` con montículo.
- **Bellman-Ford:** admite pesos negativos y **detecta ciclos negativos**; `O(VE)`.
- **DAG:** orden topológico + relajar una vez cada arista → `O(V+E)`, incluso con pesos negativos.
- Todos comparten la **inicialización** (`d[s] = 0`, resto ∞) y la **relajación**.

## Confusiones y errores frecuentes
- Usar Dijkstra con pesos negativos (puede fijar una distancia demasiado pronto).
- Confundir árbol de expansión mínima (conecta todo con peso total mínimo) con árbol de caminos mínimos desde un origen.
- Olvidar que BFS no sirve si las aristas tienen pesos distintos.

## Lo que el original deja flojo
Los apuntes presentan los algoritmos sin trazas completas; hace falta practicar una tabla de Dijkstra paso a paso.

## Conexiones
- Tema 07: Dijkstra, Prim y Kruskal son voraces. Tema 08: Bellman-Ford es PD.
- Tema 10: el flujo máximo usa BFS/DFS para buscar caminos de aumento.

## Autoevaluación rápida
1. ¿Por qué Dijkstra falla con pesos negativos?
2. ¿Qué complejidad tiene BFS?
3. ¿Cómo detecta Bellman-Ford un ciclo negativo?

## Fuentes originales

- [[Humano/Materias/Algoritmos/Practica para parciales/Practica tercer parcial/Grafos]]
- [[Humano/Materias/Algoritmos/Practica para parciales/Practica tercer parcial/1. Guía de Estudio de Grafos]]
- [[Humano/Materias/Algoritmos/Practica para parciales/Practica tercer parcial/MapaConceptualGrafos.canvas]]
- [[Humano/Materias/Algoritmos/Practica para parciales/Practica tercer parcial/0. Index Apuntes para el parcial]]

## Retroalimentación

Crea un comentario con `./estudiar.sh comentar`. Los comentarios se conservan fuera de esta nota para no perderlos al regenerar.
