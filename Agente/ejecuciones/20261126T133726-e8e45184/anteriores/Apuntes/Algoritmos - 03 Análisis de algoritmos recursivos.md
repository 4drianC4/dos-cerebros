---
origen: ia
estado: pendiente_revision_humana
perfil: estudio
materia: algoritmos
tipo: apunte
ejecucion: 20261126T132925-5463afde
fuentes: ["Humano/Materias/Algoritmos/examenesPasados/PP/Algoritmos Avanzados/Ejercicio Recursivo.md", "Humano/Materias/Algoritmos/Draws/analisis de algoritmos.excalidraw.md"]
tags: [dos-cerebros, ia, apunte, algoritmos]
---
# Algoritmos Avanzados · 03 Análisis de algoritmos recursivos

> [!info] Apunte mejorado por IA
> Reescrito y ampliado a partir de tus apuntes originales (lista al final). Las secciones con ➕ añaden conocimiento que no estaba en clase. Pendiente de revisión humana.

[[Humano/Estudio/algoritmos/Algoritmos - Mapa de estudio|Mapa de estudio]] · [[Humano/Estudio/algoritmos/Observaciones/Algoritmos - 03 Análisis de algoritmos recursivos - Observaciones|Observaciones]] · [[Humano/Estudio/algoritmos/Practicas/Algoritmos - 03 Análisis de algoritmos recursivos - Práctica|Práctica]] · [[Humano/Estudio/algoritmos/Soluciones/Algoritmos - 03 Análisis de algoritmos recursivos - Soluciones|Soluciones]]

> [!note] El archivo de teoría «3. Eficiencia Recursivos» está vacío; este apunte se construye con el ejercicio recursivo del parcial y se amplía.

## Recurrencias

El costo de un algoritmo recursivo se expresa con una **ecuación de recurrencia**: el costo del caso base y el costo de un caso general en función de casos más pequeños.

## Ejercicio del parcial: `misterio(A, ini, fin)`

El algoritmo divide el intervalo por la mitad, se llama sobre cada mitad y devuelve el mínimo:
```
misterio(A, ini, fin):
   si ini == fin: retornar A[ini]                 // 3 + 1
   mitad = (ini + fin) / 2                         // 5
   retornar min(misterio(A, ini, mitad),
                misterio(A, mitad+1, fin))         // 1 + llamadas + 1
```
- `T(1) = 5`
- `T(n) = 2T(n/2) + 10`

### Método de sustitución (expansión)
```
T(n) = 2T(n/2) + 10
     = 4T(n/4) + 10·(1 + 2)
     = 2^k·T(n/2^k) + 10(2^k − 1)
```
Se detiene cuando `n/2^k = 1`, o sea `k = log₂ n`:
`T(n) = n·T(1) + 10(n − 1) = 5n + 10n − 10 = 15n − 10` → **Θ(n)**.

### Teorema maestro
Para `T(n) = a·T(n/b) + f(n)` con a ≥ 1, b > 1, se compara `f(n)` con `n^{log_b a}`:

| Caso | Condición | Resultado |
|---|---|---|
| 1 | `f(n) = O(n^{log_b a − ε})` | `T = Θ(n^{log_b a})` |
| 2 | `f(n) = Θ(n^{log_b a})` | `T = Θ(n^{log_b a} · log n)` |
| 3 | `f(n) = Ω(n^{log_b a + ε})` y regularidad | `T = Θ(f(n))` |

En `misterio`: a = 2, b = 2, `n^{log₂2} = n`, f(n) = 10 = Θ(1) → caso 1 → **Θ(n)**. Coincide con la sustitución.

## ➕ Recurrencias clásicas

| Algoritmo | Recurrencia | Solución |
|---|---|---|
| Búsqueda binaria | `T(n) = T(n/2) + c` | `Θ(log n)` (caso 2) |
| MergeSort | `T(n) = 2T(n/2) + cn` | `Θ(n log n)` (caso 2) |
| Recorrer árbol binario | `T(n) = 2T(n/2) + c` | `Θ(n)` (caso 1) |
| Multiplicación de Karatsuba | `T(n) = 3T(n/2) + cn` | `Θ(n^{1.585})` (caso 1) |
| QuickSort peor caso | `T(n) = T(n−1) + cn` | `Θ(n²)` (no aplica el maestro) |
| Fibonacci ingenuo | `T(n) = T(n−1) + T(n−2) + c` | `Θ(φⁿ)`, φ ≈ 1.618 |
| Torres de Hanói | `T(n) = 2T(n−1) + 1` | `2ⁿ − 1` |

**Cuándo no sirve el teorema maestro:** si el tamaño se reduce restando (`n − 1`) en vez de dividiendo, o si los subproblemas son de tamaños distintos. Entonces se usa sustitución o **árbol de recursión** (dibujar los niveles y sumar el costo de cada nivel).

### ➕ Árbol de recursión para MergeSort
Nivel 0: costo `cn`. Nivel 1: 2 nodos de `cn/2` → `cn`. … Cada nivel cuesta `cn` y hay `log₂ n + 1` niveles → `cn(log n + 1) = Θ(n log n)`.

## ➕ Errores frecuentes
- Aplicar el teorema maestro a `T(n−1)`.
- Olvidar el costo del caso base al cerrar la sustitución (por eso aparece el `5n`).
- Confundir el número de llamadas (a) con el factor de división (b).

## Fuentes originales

- [[Humano/Materias/Algoritmos/examenesPasados/PP/Algoritmos Avanzados/Ejercicio Recursivo]]
- [[Humano/Materias/Algoritmos/Draws/analisis de algoritmos.excalidraw]]

## Retroalimentación

Crea un comentario con `./estudiar.sh comentar`. Los comentarios se conservan fuera de esta nota para no perderlos al regenerar.
