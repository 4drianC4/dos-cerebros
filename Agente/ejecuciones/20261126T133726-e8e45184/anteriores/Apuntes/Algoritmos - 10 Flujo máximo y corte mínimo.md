---
origen: ia
estado: pendiente_revision_humana
perfil: estudio
materia: algoritmos
tipo: apunte
ejecucion: 20261126T132925-5463afde
fuentes: ["Humano/Materias/Algoritmos/Practica para parciales/Practica tercer parcial/3. Optimización Estratégica de Capacidades mediante el Teorema Max-Flujo Min-Cut.md", "Humano/Materias/Algoritmos/Practica para parciales/Practica tercer parcial/4. Flujos Máximos y el Método de Ford-Fulkerson en Redes de Transporte.md"]
tags: [dos-cerebros, ia, apunte, algoritmos]
---
# Algoritmos Avanzados · 10 Flujo máximo y corte mínimo

> [!info] Apunte mejorado por IA
> Reescrito y ampliado a partir de tus apuntes originales (lista al final). Las secciones con ➕ añaden conocimiento que no estaba en clase. Pendiente de revisión humana.

[[Humano/Estudio/algoritmos/Algoritmos - Mapa de estudio|Mapa de estudio]] · [[Humano/Estudio/algoritmos/Observaciones/Algoritmos - 10 Flujo máximo y corte mínimo - Observaciones|Observaciones]] · [[Humano/Estudio/algoritmos/Practicas/Algoritmos - 10 Flujo máximo y corte mínimo - Práctica|Práctica]] · [[Humano/Estudio/algoritmos/Soluciones/Algoritmos - 10 Flujo máximo y corte mínimo - Soluciones|Soluciones]]

## Red de flujo
Grafo dirigido con una **fuente** s, un **sumidero** t y una **capacidad** `c(u, v) ≥ 0` en cada arista. Un **flujo** f cumple:
1. **Restricción de capacidad:** `0 ≤ f(u, v) ≤ c(u, v)`.
2. **Conservación:** en todo nodo distinto de s y t, lo que entra es igual a lo que sale.
3. (Antisimetría, en la formulación con flujos netos: `f(u, v) = −f(v, u)`.)

El **valor** del flujo es lo que sale de s (= lo que llega a t). **Problema:** encontrar el flujo de valor máximo. Aplicaciones: redes de transporte, tuberías, redes de datos, asignación.

## Método de Ford-Fulkerson
1. Empezar con flujo 0.
2. Construir la **red residual** `G_f`: para cada arista con capacidad libre, una arista hacia adelante de capacidad `c − f`; para cada arista con flujo, una arista **de retorno** de capacidad f (permite «deshacer» flujo).
3. Buscar un **camino de aumento** de s a t en `G_f`.
4. Aumentar el flujo por ese camino en su **capacidad residual mínima** (el cuello de botella).
5. Repetir hasta que no haya camino de aumento.

➕ Con capacidades enteras termina; tiempo O(E · |f*|). Si el camino se busca con **BFS** (camino más corto) se llama **Edmonds-Karp** y cuesta O(V · E²), independiente de las capacidades.

## Teorema de flujo máximo y corte mínimo
Un **corte** (S, T) separa los nodos con s ∈ S y t ∈ T; su **capacidad** es la suma de las capacidades de las aristas que van de S a T.

**Teorema:** son equivalentes:
1. f es un flujo máximo.
2. No hay caminos de aumento en `G_f`.
3. `|f| = c(S, T)` para algún corte.

Por eso **valor del flujo máximo = capacidad del corte mínimo**. El corte mínimo identifica el **cuello de botella** de la red: las aristas que conviene ampliar.

## ➕ Ejemplo
Aristas: s→a 10, s→b 5, a→b 15, a→t 5, b→t 10.
- Camino s→a→t: aumento 5.
- Camino s→b→t: aumento 5.
- Camino s→a→b→t: aumento 5 (b→t tenía 5 libres).
Flujo máximo = **15**. Corte mínimo: S = {s, a, b}, aristas a→t (5) + b→t (10) = 15 ✓.

## ➕ Aplicación: emparejamiento bipartito
Trabajadores a la izquierda, tareas a la derecha, aristas de capacidad 1 (s → trabajador, trabajador → tarea compatible, tarea → t). El flujo máximo es el número máximo de asignaciones.

## Fuentes originales

- [[Humano/Materias/Algoritmos/Practica para parciales/Practica tercer parcial/3. Optimización Estratégica de Capacidades mediante el Teorema Max-Flujo Min-Cut]]
- [[Humano/Materias/Algoritmos/Practica para parciales/Practica tercer parcial/4. Flujos Máximos y el Método de Ford-Fulkerson en Redes de Transporte]]

## Retroalimentación

Crea un comentario con `./estudiar.sh comentar`. Los comentarios se conservan fuera de esta nota para no perderlos al regenerar.
