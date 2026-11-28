---
origen: ia
estado: pendiente_revision_humana
perfil: estudio
materia: algoritmos
tipo: apunte
ejecucion: 20261126T133726-e8e45184
fuentes: ["Humano/Materias/Algoritmos/Teoria/8. Búsquedas y Ordenamiento.md", "Humano/Materias/Algoritmos/Draws/Drawing 2026-05-28 08.06.14.excalidraw.md", "Humano/Materias/Algoritmos/Draws/Metodos de ordenamiento.excalidraw.md"]
tags: [dos-cerebros, ia, apunte, algoritmos]
---
# Algoritmos Avanzados · 04 Búsquedas y ordenamiento

> [!info] Apunte mejorado por IA
> Reescrito y ampliado a partir de tus apuntes originales (lista al final). Las secciones con ➕ añaden conocimiento que no estaba en clase. Pendiente de revisión humana.

[[Humano/Estudio/algoritmos/Algoritmos - Mapa de estudio|Mapa de estudio]] · [[Humano/Estudio/algoritmos/Observaciones/Algoritmos - 04 Búsquedas y ordenamiento - Observaciones|Observaciones]] · [[Humano/Estudio/algoritmos/Practicas/Algoritmos - 04 Búsquedas y ordenamiento - Práctica|Práctica]] · [[Humano/Estudio/algoritmos/Soluciones/Algoritmos - 04 Búsquedas y ordenamiento - Soluciones|Soluciones]]

## Búsquedas

| Búsqueda | Requisito | Complejidad | Estructura ideal |
|---|---|---|---|
| Secuencial | ninguno (datos desordenados) | O(n) | listas o arreglos |
| Secuencial acotada | colección ordenada (se detiene al pasar el valor) | O(n), pero corta antes en promedio | listas |
| Binaria | ordenada **y** con acceso directo | O(log n) | arreglos |
| Ternaria | ordenada; dos pivotes, tres tercios | O(log₃ n) = O(log n) | arreglos |

**Secuencial:** recorre elemento por elemento. Para **encontrar** una ocurrencia se detiene al hallarla; para **demostrar que no está** debe recorrer todo. Por eso el peor caso es O(n). Es la única opción garantizada si los datos están desordenados.

**Binaria:** compara con el elemento central y descarta la mitad que no puede contenerlo.
```
binaria(A, x):
   ini = 0; fin = n − 1
   mientras ini ≤ fin
      m = (ini + fin) div 2
      si A[m] == x: retornar m
      si A[m] < x: ini = m + 1
      sino: fin = m − 1
   retornar −1
```
➕ En una lista enlazada la binaria pierde su ventaja: llegar al centro cuesta O(n). Por eso se asocia **acceso secuencial → listas** y **acceso directo → arreglos**.

➕ **Respuesta a la duda de clase («árbol de 4 para matrices»):** se llama **quadtree**: divide un espacio 2D en 4 cuadrantes recursivamente; su versión 3D con 8 hijos es el **octree** (el «octotri» del apunte). Un árbol con `k` niveles de división tiene hasta `4^k = 2^{2k}` hojas: de ahí la relación con `2^k`. Para buscar en árboles de búsqueda importa el **balance**: un árbol balanceado garantiza O(log n); uno degenerado (como lista) cae a O(n).

## Ordenamiento por comparación

Requisito: los datos deben ser **ordenables** (existe una relación de orden). Operaciones básicas: **comparar** y **reubicar**.

| Método | Idea | Mejor | Promedio | Peor | Estable | Memoria extra |
|---|---|---|---|---|---|---|
| Burbuja | intercambiar vecinos desordenados | O(n)* | O(n²) | O(n²) | sí | O(1) |
| Selección | elegir el mínimo y ponerlo al frente | O(n²) | O(n²) | O(n²) | no | O(1) |
| Inserción | insertar cada elemento en la parte ordenada | O(n) | O(n²) | O(n²) | sí | O(1) |
| QuickSort | partir alrededor de un pivote | O(n log n) | O(n log n) | O(n²) | no | O(log n) |
| MergeSort | dividir, ordenar mitades, intercalar | O(n log n) | O(n log n) | O(n log n) | sí | O(n) |
| HeapSort | extraer repetidamente del montículo | O(n log n) | O(n log n) | O(n log n) | no | O(1) |

\* con la mejora de detenerse si una pasada no hizo intercambios.

- **Burbuja y selección** son estrategias de búsqueda exhaustiva. **Selección** hace menos intercambios (como máximo n − 1): útil cuando mover datos es caro.
- **Inserción:** el apunte anota O(n²/2); son unas n²/2 comparaciones en el peor caso, que asintóticamente es **O(n²)** (las constantes no cuentan). Muy buena con datos casi ordenados.

### ➕ Traza de inserción sobre `3 1 4 1 5 9 2 6`
```
[3] 1 4 1 5 9 2 6
[1 3] 4 1 5 9 2 6
[1 3 4] 1 5 9 2 6
[1 1 3 4] 5 9 2 6
[1 1 3 4 5] 9 2 6
[1 1 3 4 5 9] 2 6
[1 1 2 3 4 5 9] 6
[1 1 2 3 4 5 6 9]
```

### QuickSort
1. Elegir un pivote (idealmente que deje dos lados parecidos).
2. Menores a la izquierda, mayores a la derecha: el pivote queda en su posición final.
3. Ordenar recursivamente cada lado.

> [!warning] Corrección
> El apunte dice que QuickSort «tiene complejidad logarítmica». La **profundidad** de recursión es logarítmica en el caso promedio, pero el **trabajo total** es **O(n log n)** (cada nivel recorre n elementos). El peor caso, **O(n²)**, ocurre cuando el pivote es siempre el mínimo o el máximo (por ejemplo, el primer elemento de una lista ya ordenada). Se evita con pivote aleatorio o mediana de tres.

### MergeSort
1. Dividir la lista en dos mitades. 2. Ordenar cada una recursivamente. 3. **Intercalar**: comparar las cabezas de ambas listas, tomar la menor y avanzar, como los dientes de una cremallera.

> [!warning] Corrección
> No hace falta un número **par** de elementos: con n impar una mitad tiene un elemento más. Dividir en 3 partes también da O(n log n): la base del logaritmo solo cambia una constante (`log₃ n = log₂ n / log₂ 3`).

Ambos, Quick y Merge, son **divide y vencerás** (tema 06).

### Montículo (heap) y HeapSort
Un **montículo binario mínimo** es un árbol binario:
- **Parcialmente ordenado:** cada padre es menor o igual que sus hijos.
- **Completo:** se llena por niveles de izquierda a derecha, sin huecos. Por eso se guarda en un arreglo: hijos de `i` en `2i+1` y `2i+2`, padre en `(i−1) div 2`.

**Insertar:** poner el nuevo al final y **subirlo** (intercambiar con el padre mientras sea menor). O(log n).
**Eliminar el mínimo:** quitar la raíz, poner en su lugar el último elemento y **hundirlo** intercambiándolo con el menor de sus hijos. O(log n).
**HeapSort:** construir el montículo (O(n)) y extraer n veces → **O(n log n)**, sin memoria extra. (El apunte lo escribe «Hipsort».)

## Ordenamientos lineales (sin comparaciones)

El límite teórico de los métodos por comparación es Ω(n log n) ➕. Se puede bajar a lineal aprovechando la forma de las claves.

- **Counting sort:** claves enteras en un rango pequeño `[0, k]`. Arreglos: `A` (entrada), `C` (conteo de cada valor, luego acumulado) y `B` (salida). La posición final de cada elemento se lee de `C`. Tiempo **O(n + k)**, espacio O(n + k). Si k es enorme, gasta mucha memoria (la duda del apunte: el espacio se reduce solo si el rango es pequeño).
- **Radix sort:** ordena dígito por dígito (unidades, decenas, centenas) usando un método **estable** (counting sort) en cada pasada. Con d dígitos en base b: **O(d·(n + b))**.
- **Bucket sort** (el apunte dice «Bouquet sort»): reparte valores uniformemente distribuidos en cubetas, ordena cada una y concatena. **O(n) en promedio**, O(n²) en el peor caso.

### ➕ Ejemplo de counting sort
A = `2 5 3 0 2 3 0 3`, k = 5
C (conteo) = `2 0 2 3 0 1`; C acumulado = `2 2 4 7 7 8`
B = `0 0 2 2 3 3 3 5`

## Ordenamiento interno y externo
Los métodos anteriores son **internos** (datos en memoria principal). Con volúmenes que no caben en RAM se usan métodos **externos** (memoria secundaria), típicamente variantes de MergeSort que intercalan bloques ordenados del disco. Para muchos datos, siempre métodos rápidos.

## Fuentes originales

- [[Humano/Materias/Algoritmos/Teoria/8. Búsquedas y Ordenamiento]]
- [[Humano/Materias/Algoritmos/Draws/Drawing 2026-05-28 08.06.14.excalidraw]]
- [[Humano/Materias/Algoritmos/Draws/Metodos de ordenamiento.excalidraw]]

## Retroalimentación

Crea un comentario con `./estudiar.sh comentar`. Los comentarios se conservan fuera de esta nota para no perderlos al regenerar.
