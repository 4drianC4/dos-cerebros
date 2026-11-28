---
origen: ia
estado: pendiente_revision_humana
perfil: estudio
materia: algoritmos
tipo: observaciones
ejecucion: 20261126T133726-e8e45184
fuentes: ["Humano/Materias/Algoritmos/Practica para parciales/Practica tercer parcial/3. Optimización Estratégica de Capacidades mediante el Teorema Max-Flujo Min-Cut.md", "Humano/Materias/Algoritmos/Practica para parciales/Practica tercer parcial/4. Flujos Máximos y el Método de Ford-Fulkerson en Redes de Transporte.md"]
tags: [dos-cerebros, ia, observaciones, algoritmos]
---
# Algoritmos Avanzados · 10 Flujo máximo y corte mínimo · Observaciones

> [!warning] Propuesta de IA
> Pendiente de revisión humana. No sustituye las fuentes ni acredita dominio.

[[Humano/Estudio/algoritmos/Algoritmos - Mapa de estudio|Mapa de estudio]] · [[Humano/Estudio/algoritmos/Apuntes/Algoritmos - 10 Flujo máximo y corte mínimo|Apunte]] · [[Humano/Estudio/algoritmos/Practicas/Algoritmos - 10 Flujo máximo y corte mínimo - Práctica|Práctica]] · [[Humano/Estudio/algoritmos/Soluciones/Algoritmos - 10 Flujo máximo y corte mínimo - Soluciones|Soluciones]]

## Ideas clave
- Red de flujo: grafo dirigido con capacidades, fuente `s` y sumidero `t`. Un flujo respeta la **capacidad** de cada arco y la **conservación** en los nodos intermedios.
- **Ford-Fulkerson:** mientras exista un camino de aumento en la **red residual**, enviar por él el mínimo residual (cuello de botella).
- La red residual incluye **arcos de retroceso**, que permiten deshacer flujo mal asignado.
- **Teorema flujo máximo = corte mínimo:** el valor del flujo máximo es igual a la capacidad del corte `(S, T)` más pequeño.
- Edmonds-Karp elige el camino más corto (BFS) y garantiza `O(VE²)`.

## Confusiones y errores frecuentes
- Olvidar los arcos de retroceso y quedarse en un flujo no máximo.
- Sumar en la capacidad del corte los arcos que van de `T` a `S` (solo cuentan los de `S` a `T`).
- Creer que Ford-Fulkerson siempre termina rápido: con capacidades irracionales o caminos mal elegidos puede ser muy lento.

## Lo que el original deja flojo
El material enuncia el método y el teorema; no muestra la red residual. Practica con un ejemplo pequeño.

## Conexiones
- Tema 09: los caminos de aumento se buscan con BFS o DFS.
- Tema 12: el flujo máximo es un caso de programación lineal.

## Autoevaluación rápida
1. ¿Qué dos restricciones cumple un flujo?
2. ¿Para qué sirven los arcos de retroceso?
3. ¿Cómo se reduce el emparejamiento bipartito a flujo máximo?

## Fuentes originales

- [[Humano/Materias/Algoritmos/Practica para parciales/Practica tercer parcial/3. Optimización Estratégica de Capacidades mediante el Teorema Max-Flujo Min-Cut]]
- [[Humano/Materias/Algoritmos/Practica para parciales/Practica tercer parcial/4. Flujos Máximos y el Método de Ford-Fulkerson en Redes de Transporte]]

## Retroalimentación

Crea un comentario con `./estudiar.sh comentar`. Los comentarios se conservan fuera de esta nota para no perderlos al regenerar.
