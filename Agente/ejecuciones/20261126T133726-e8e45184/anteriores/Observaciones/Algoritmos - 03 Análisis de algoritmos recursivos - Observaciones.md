---
origen: ia
estado: pendiente_revision_humana
perfil: estudio
materia: algoritmos
tipo: observaciones
ejecucion: 20261126T132925-5463afde
fuentes: ["Humano/Materias/Algoritmos/examenesPasados/PP/Algoritmos Avanzados/Ejercicio Recursivo.md", "Humano/Materias/Algoritmos/Draws/analisis de algoritmos.excalidraw.md"]
tags: [dos-cerebros, ia, observaciones, algoritmos]
---
# Algoritmos Avanzados · 03 Análisis de algoritmos recursivos · Observaciones

> [!warning] Propuesta de IA
> Pendiente de revisión humana. No sustituye las fuentes ni acredita dominio.

[[Humano/Estudio/algoritmos/Algoritmos - Mapa de estudio|Mapa de estudio]] · [[Humano/Estudio/algoritmos/Apuntes/Algoritmos - 03 Análisis de algoritmos recursivos|Apunte]] · [[Humano/Estudio/algoritmos/Practicas/Algoritmos - 03 Análisis de algoritmos recursivos - Práctica|Práctica]] · [[Humano/Estudio/algoritmos/Soluciones/Algoritmos - 03 Análisis de algoritmos recursivos - Soluciones|Soluciones]]

## Ideas clave
- El costo de un algoritmo recursivo se expresa con una **recurrencia**: costo de los subproblemas + costo de dividir y combinar.
- **Sustitución (expansión):** desarrollar varios niveles, encontrar el patrón en el nivel `k`, elegir `k` para llegar al caso base.
- **Teorema maestro** para `T(n) = aT(n/b) + f(n)`: comparar `f(n)` con `n^{log_b a}`. Si `f` es menor, gana el número de hojas; si es igual, se multiplica por `log n`; si es mayor (y regular), gana `f`.
- El árbol de recursión ayuda a ver el reparto: costo por nivel × número de niveles.

## Confusiones y errores frecuentes
- Aplicar el teorema maestro a `T(n) = T(n−1) + …`: no tiene la forma `n/b`.
- Olvidar el caso base y cerrar la expansión sin tener en cuenta `T(1)`.
- Confundir `a` (cuántas llamadas) con `b` (en cuánto se divide el tamaño).
- Creer que dos llamadas recursivas siempre dan `2ⁿ`: con tamaño `n/2` y trabajo lineal, `2T(n/2) + n` es `n log n`.

## Lo que el original deja flojo
Solo hay un ejercicio de parcial (`misterio`). Faltan recurrencias de resta (`T(n−1)`) y casos en los que el maestro no aplica; la práctica los incluye.

## Conexiones
- Tema 06: todas las recurrencias de divide y vencerás se resuelven aquí.
- Tema 08: la recurrencia ingenua de Fibonacci explica por qué hace falta memorizar.

## Autoevaluación rápida
1. ¿Qué compara el teorema maestro?
2. Resuelve `T(n) = T(n/2) + 1`.
3. ¿Por qué `T(n) = 2T(n−1) + 1` es exponencial?

## Fuentes originales

- [[Humano/Materias/Algoritmos/examenesPasados/PP/Algoritmos Avanzados/Ejercicio Recursivo]]
- [[Humano/Materias/Algoritmos/Draws/analisis de algoritmos.excalidraw]]

## Retroalimentación

Crea un comentario con `./estudiar.sh comentar`. Los comentarios se conservan fuera de esta nota para no perderlos al regenerar.
