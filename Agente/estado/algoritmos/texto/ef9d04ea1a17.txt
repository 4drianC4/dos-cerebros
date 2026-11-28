![[MapaConceptualGrafos.canvas]]
![[Pasted image 20260612213058.png]]
Dentro del contenido de este apartado del curso nos centramos en el estudio de los caminos en grafos definiendo distancia como el camino más corto entre nodos. Debido a que en un grafo pueden existir múltiples rutas, la tarea principal de los algoritmos es determinar cuál es el camino óptimo basándose en las propiedades del grafo.

# Caminos
la **distancia entre dos nodos es el camino más corto entre ellos**. Debido a que en un grafo pueden existir múltiples rutas para llegar de un punto a otro, la tarea principal de los algoritmos de caminos cortos es decidir cuál de esas opciones es la "mejor" o la más eficiente.
## El Camino más Corto según el Contexto del Grafo
La forma en que se determina esta distancia varía según la naturaleza de las aristas:

- **Grafos sin peso:** La distancia se mide por el número de aristas. Para encontrar el camino más corto, se utiliza la **Búsqueda por amplitud (BFS)**, la cual explora el grafo por niveles: primero encuentra todos los nodos a distancia 1, luego a distancia 2, y así sucesivamente.
- **Grafos con pesos positivos:** Cuando las aristas tienen valores asociados, el camino más corto es aquel cuya suma de pesos sea mínima. El algoritmo estándar para este escenario es **Dijkstra**, el cual utiliza una cola de prioridad basada en la distancia para determinar la ruta óptima.
- **Grafos con aristas negativas:** Dado que el algoritmo de Dijkstra no es efectivo cuando existen pesos negativos, se requiere una adaptación denominada **Bellman-Ford**. Este algoritmo reevalúa las aristas previas cada vez que analiza una nueva para asegurar que se ha encontrado el camino realmente más corto.
- **Grafos Dirigidos Acíclicos (DAG):** En este caso específico, el problema de hallar la distancia o camino más corto se simplifica notablemente, reduciéndose a una búsqueda en profundidad (DFS) que permite establecer un **orden topológico**.
En resumen, las fuentes establecen que no existe una única forma de calcular el "camino más corto", sino que la definición de **distancia** depende de si el grafo tiene pesos, si estos son negativos o si la estructura carece de ciclos
# 1. Grafos sin peso: Búsqueda por Amplitud (BFS)
Para grafos donde todas las aristas tienen el mismo valor (o carecen de peso), se utiliza el procedimiento **BFS**
- **Funcionamiento:** Inicia en un vértice origen s y explora el grafo por niveles, obteniendo primero todos los caminos de distancia 1, luego de 2, y así sucesivamente.
- **Resultado:** Garantiza encontrar la distancia mínima en términos de número de aristas para todos los nodos alcanzables desde el origen.
# 2. Grafos con pesos positivos: Algoritmo de Dijkstra

Cuando las aristas tienen pesos asociados, la BFS ya no es suficiente y se requiere el algoritmo de **Dijkstra**.
- **Concepto:** Se basa en la BFS pero introduce la idea de un "reloj de alarma" para manejar los pesos, lo que conceptualmente equivale a partir las aristas en múltiples nodos auxiliares o _dummies_.
- **Implementación:** Utiliza una **cola de prioridad** donde la clave es la distancia acumulada. El algoritmo extrae repetidamente el nodo con la distancia mínima actual y actualiza las distancias de sus vecinos si encuentra un camino más corto.
# 3. Grafos con aristas negativas: Algoritmo de Bellman-Ford

El algoritmo de Dijkstra no funciona correctamente si existen aristas con pesos negativos
- **Solución:** Se emplea **Bellman-Ford**, que es una adaptación que reevalúa las aristas anteriores cada vez que se analiza una nueva.
- **Iteración:** El proceso consiste en actualizar todas las aristas del grafo ∣V∣−1 veces (siendo V el número de vértices) para asegurar que se han encontrado todas las distancias mínimas posibles.
# 4. Grafos Dirigidos Acíclicos (DAG)

En el caso de los **DAG**, el problema de encontrar el camino más corto se simplifica significativamente.
- **Método:** Se reduce a realizar una **Búsqueda en Profundidad (DFS)**, lo cual permite establecer un **orden topológico** de los nodos.
- **Eficiencia:** Este ordenamiento facilita el cálculo de las distancias de manera lineal siguiendo la secuencia del flujo del grafo.
## DFS
- **Reducción del problema:** En un DAG, el problema de encontrar el camino más corto se simplifica y se "reduce" al uso de una DFS.
- **Orden Topológico:** La función principal de la DFS en este escenario es permitir la obtención del **orden topológico** del grafo.
- **Eficiencia:** Gracias a este ordenamiento facilitado por la DFS, el cálculo de las distancias se vuelve más sencillo en comparación con otros tipos de grafos.
A diferencia de la BFS (Búsqueda por Amplitud), que se utiliza para grafos sin peso, la **DFS** es la herramienta clave que las fuentes asocian directamente con la estructura de los **DAG** para resolver problemas de caminos

