---
origen: ia
estado: pendiente_revision_humana
perfil: estudio
materia: algoritmos
tipo: soluciones
ejecucion: 20261126T133726-e8e45184
fuentes: ["Humano/Materias/Algoritmos/Teoria/8. Búsquedas y Ordenamiento.md", "Humano/Materias/Algoritmos/Draws/Drawing 2026-05-28 08.06.14.excalidraw.md", "Humano/Materias/Algoritmos/Draws/Metodos de ordenamiento.excalidraw.md"]
tags: [dos-cerebros, ia, soluciones, algoritmos]
---
# Algoritmos Avanzados · 04 Búsquedas y ordenamiento · Soluciones

> [!warning] Propuesta de IA
> Pendiente de revisión humana. No sustituye las fuentes ni acredita dominio.

[[Humano/Estudio/algoritmos/Algoritmos - Mapa de estudio|Mapa de estudio]] · [[Humano/Estudio/algoritmos/Apuntes/Algoritmos - 04 Búsquedas y ordenamiento|Apunte]] · [[Humano/Estudio/algoritmos/Observaciones/Algoritmos - 04 Búsquedas y ordenamiento - Observaciones|Observaciones]] · [[Humano/Estudio/algoritmos/Practicas/Algoritmos - 04 Búsquedas y ordenamiento - Práctica|Práctica]]

### Solución P1
Exige arreglo **ordenado** con acceso por índice. Comparaciones máximas: `⌊log₂ 1000⌋ + 1 = 10`.

### Solución P2

| Pasada | Arreglo |
|---|---|
| inicio | 5 2 4 6 1 3 |
| inserta 2 | 2 5 4 6 1 3 |
| inserta 4 | 2 4 5 6 1 3 |
| inserta 6 | 2 4 5 6 1 3 |
| inserta 1 | 1 2 4 5 6 3 |
| inserta 3 | 1 2 3 4 5 6 |

### Solución P3
Pivote 6, `i = −1`. Recorremos `j = 0..6` y cada elemento `≤ 6` se intercambia con la posición `i+1`:
`3` → [3 8 2 5 1 4 7 6] · `8` no · `2` → [3 2 8 5 1 4 7 6] · `5` → [3 2 5 8 1 4 7 6] · `1` → [3 2 5 1 8 4 7 6] · `4` → [3 2 5 1 4 8 7 6] · `7` no.
Al final se intercambia el pivote con la posición `i+1 = 5`: **`3 2 5 1 4 6 7 8`**, pivote en el índice 5 (todos los de la izquierda ≤ 6, los de la derecha > 6).

### Solución P4
Estables: **inserción, MergeSort, counting sort**. No estables (en su versión usual): selección, QuickSort, HeapSort.
Radix ordena dígito por dígito empezando por el menos significativo; si el ordenamiento de cada pasada no fuera estable, se perdería el orden logrado con los dígitos anteriores.

### Solución P5
Se aplica `hundir` desde el último nodo interno (índice 4) hasta la raíz:
- i=4 (16): hijos 7 → no cambia.
- i=3 (2): hijos 14, 8 → intercambia con 14.
- i=2 (3): hijos 9, 10 → intercambia con 10.
- i=1 (1): hijos 14, 16 → con 16; luego 1 con su hijo 7.
- i=0 (4): hijos 16, 10 → con 16; luego con 14; luego con 8.
Resultado: **`[16, 14, 10, 8, 7, 9, 3, 2, 4, 1]`**. Costo de construir: Θ(n).

### Solución P6
Conteo `C[0..5] = [2, 0, 2, 3, 0, 1]` → acumulado `[2, 2, 4, 7, 7, 8]` → salida (recorriendo de derecha a izquierda para que sea estable): **`[0, 0, 2, 2, 3, 3, 3, 5]`**. Costo Θ(n + k).
No conviene cuando el rango `k` es mucho mayor que `n` (por ejemplo, 100 números de 32 bits), ni con claves no enteras.

## Fuentes originales

- [[Humano/Materias/Algoritmos/Teoria/8. Búsquedas y Ordenamiento]]
- [[Humano/Materias/Algoritmos/Draws/Drawing 2026-05-28 08.06.14.excalidraw]]
- [[Humano/Materias/Algoritmos/Draws/Metodos de ordenamiento.excalidraw]]

## Retroalimentación

Crea un comentario con `./estudiar.sh comentar`. Los comentarios se conservan fuera de esta nota para no perderlos al regenerar.
