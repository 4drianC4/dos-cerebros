---
origen: ia
estado: pendiente_revision_humana
perfil: estudio
materia: algoritmos
tipo: observaciones
ejecucion: 20261126T132925-5463afde
fuentes: ["Humano/Materias/Algoritmos/Teoria/9.4 Programación Dinámica.md", "Humano/Materias/Algoritmos/Practica para parciales/Practica segundo parcial/Problemas Resueltos.md", "Humano/Materias/Algoritmos/Practica para parciales/Practica segundo parcial/Problema2.11.11.2025.excalidraw.md"]
tags: [dos-cerebros, ia, observaciones, algoritmos]
---
# Algoritmos Avanzados · 08 Programación dinámica · Observaciones

> [!warning] Propuesta de IA
> Pendiente de revisión humana. No sustituye las fuentes ni acredita dominio.

[[Humano/Estudio/algoritmos/Algoritmos - Mapa de estudio|Mapa de estudio]] · [[Humano/Estudio/algoritmos/Apuntes/Algoritmos - 08 Programación dinámica|Apunte]] · [[Humano/Estudio/algoritmos/Practicas/Algoritmos - 08 Programación dinámica - Práctica|Práctica]] · [[Humano/Estudio/algoritmos/Soluciones/Algoritmos - 08 Programación dinámica - Soluciones|Soluciones]]

## Ideas clave
- Se aplica cuando hay **subestructura óptima** y **subproblemas solapados**: se resuelve cada subproblema una vez y se guarda.
- **Top-down (memoización):** recursión + tabla; calcula solo lo necesario. **Bottom-up (tabulación):** llena la tabla en orden de dependencias; sin recursión.
- Receta: (1) definir el estado `dp[...]` en palabras; (2) escribir la recurrencia; (3) casos base; (4) orden de cálculo; (5) reconstruir la solución.
- Costo típico = número de estados × costo por estado.

## Confusiones y errores frecuentes
- Definir mal el estado (por ejemplo, LIS «hasta i» en vez de «que **termina** en i»).
- Olvidar la reconstrucción: la tabla da el valor óptimo, no la solución, si no se guarda la decisión.
- Llamar PD a una recursión sin memoria.
- En la mochila 0/1, recorrer la capacidad en orden creciente con una sola fila (usa el objeto más de una vez).

## Lo que el original deja flojo
Las tablas de los ejercicios de clase están completas, pero no explican el estado ni el orden de llenado; repásalos con la receta.

## Conexiones
- Tema 07: comparar con voraz (monedas, mochila).
- Tema 09: Bellman-Ford y Floyd-Warshall son PD sobre grafos.
- Tema 11: la distancia de edición es una PD sobre dos cadenas.

## Autoevaluación rápida
1. ¿Qué dos propiedades necesita un problema para usar PD?
2. ¿Qué significa `dp[i][w]` en la mochila 0/1?
3. ¿Por qué Fibonacci ingenuo es exponencial?

## Fuentes originales

- [[Humano/Materias/Algoritmos/Teoria/9.4 Programación Dinámica]]
- [[Humano/Materias/Algoritmos/Practica para parciales/Practica segundo parcial/Problemas Resueltos]]
- [[Humano/Materias/Algoritmos/Practica para parciales/Practica segundo parcial/Problema2.11.11.2025.excalidraw]]

## Retroalimentación

Crea un comentario con `./estudiar.sh comentar`. Los comentarios se conservan fuera de esta nota para no perderlos al regenerar.
