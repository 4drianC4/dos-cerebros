---
origen: ia
estado: pendiente_revision_humana
perfil: estudio
materia: algoritmos
tipo: observaciones
ejecucion: 20261126T133726-e8e45184
fuentes: ["Humano/Materias/Algoritmos/Teoria/8. Búsquedas y Ordenamiento.md", "Humano/Materias/Algoritmos/Draws/Drawing 2026-05-28 08.06.14.excalidraw.md", "Humano/Materias/Algoritmos/Draws/Metodos de ordenamiento.excalidraw.md"]
tags: [dos-cerebros, ia, observaciones, algoritmos]
---
# Algoritmos Avanzados · 04 Búsquedas y ordenamiento · Observaciones

> [!warning] Propuesta de IA
> Pendiente de revisión humana. No sustituye las fuentes ni acredita dominio.

[[Humano/Estudio/algoritmos/Algoritmos - Mapa de estudio|Mapa de estudio]] · [[Humano/Estudio/algoritmos/Apuntes/Algoritmos - 04 Búsquedas y ordenamiento|Apunte]] · [[Humano/Estudio/algoritmos/Practicas/Algoritmos - 04 Búsquedas y ordenamiento - Práctica|Práctica]] · [[Humano/Estudio/algoritmos/Soluciones/Algoritmos - 04 Búsquedas y ordenamiento - Soluciones|Soluciones]]

## Ideas clave
- Búsqueda secuencial: Θ(n), no exige orden. Búsqueda binaria: Θ(log n), **exige arreglo ordenado** y acceso directo.
- Cota inferior: cualquier ordenamiento **por comparación** necesita Ω(n log n) comparaciones en el peor caso (árbol de decisión con `n!` hojas).
- Cuadráticos (burbuja, selección, inserción) son simples; inserción es muy buena con datos casi ordenados (Θ(n) en el mejor caso).
- QuickSort: Θ(n log n) promedio, Θ(n²) peor caso (pivote siempre extremo). MergeSort: Θ(n log n) siempre, pero usa memoria extra Θ(n). HeapSort: Θ(n log n) siempre, in situ, no estable.
- Counting/radix/bucket rompen la cota porque **no comparan**: dependen del rango o de la cantidad de dígitos.

## Confusiones y errores frecuentes
- Usar búsqueda binaria sobre una lista enlazada (no hay acceso directo; pierde la ventaja).
- Decir que QuickSort es «logarítmico»: es `n log n` en promedio (corrección ya señalada en el apunte).
- Confundir **estable** (conserva el orden relativo de iguales) con **in situ** (memoria extra constante).
- Usar counting sort con un rango `k` mucho mayor que `n`.

## Lo que el original deja flojo
El material clasifica los algoritmos, pero no compara estabilidad ni memoria; tampoco hay trazas de partición ni de construcción de montículo.

## Conexiones
- Tema 06: MergeSort, QuickSort y búsqueda binaria son divide y vencerás.
- Tema 02 y 03: los costos se demuestran con sumatorias y recurrencias.

## Autoevaluación rápida
1. ¿Por qué no se puede ordenar por comparación en menos de `n log n`?
2. ¿Qué ordenamiento elegirías para 10 millones de enteros entre 0 y 255?
3. ¿Cuál es el peor caso de QuickSort y cómo se evita?

## Fuentes originales

- [[Humano/Materias/Algoritmos/Teoria/8. Búsquedas y Ordenamiento]]
- [[Humano/Materias/Algoritmos/Draws/Drawing 2026-05-28 08.06.14.excalidraw]]
- [[Humano/Materias/Algoritmos/Draws/Metodos de ordenamiento.excalidraw]]

## Retroalimentación

Crea un comentario con `./estudiar.sh comentar`. Los comentarios se conservan fuera de esta nota para no perderlos al regenerar.
