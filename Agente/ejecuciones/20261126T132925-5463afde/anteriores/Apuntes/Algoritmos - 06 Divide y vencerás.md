---
origen: ia
estado: pendiente_revision_humana
perfil: estudio
materia: algoritmos
tipo: apunte
ejecucion: 20261126T095845-3529fd77
fuentes: ["Humano/Materias/Algoritmos/Teoria/9.2 Divide para vencer.md", "Humano/Materias/Algoritmos/Practica para parciales/Practica segundo parcial/Problemas Resueltos.md"]
tags: [dos-cerebros, ia, apunte, algoritmos]
---
# Algoritmos Avanzados · 06 Divide y vencerás

> [!info] Apunte mejorado por IA
> Reescrito y ampliado a partir de tus apuntes originales (lista al final). Las secciones con ➕ añaden conocimiento que no estaba en clase. Pendiente de revisión humana.

[[Humano/Estudio/algoritmos/Algoritmos - Mapa de estudio|Mapa de estudio]] · [[Humano/Estudio/algoritmos/Observaciones/Algoritmos - Observaciones|Observaciones]] · [[Humano/Estudio/algoritmos/Practicas/Algoritmos - Práctica|Práctica]] · [[Humano/Estudio/algoritmos/Simulacros/Algoritmos - Simulacro|Simulacro]] · [[Humano/Estudio/algoritmos/Soluciones/Algoritmos - Soluciones|Soluciones]]

## Idea
Descomponer un problema en **subproblemas más pequeños de la misma naturaleza**, resolverlos (normalmente por recursión) y combinar sus respuestas. **Condición esencial:** los subproblemas son del mismo tipo que el original y **no se solapan** (si se repiten, conviene programación dinámica, tema 08).

## Tres pasos
1. **Dividir:** partir en subproblemas.
2. **Vencer:** resolverlos recursivamente; si son pequeños, caso base directo.
3. **Combinar:** juntar las respuestas.

El costo se analiza con el teorema maestro (tema 03).

## Ejemplos

### Búsqueda binaria
Mirar el centro; descartar la mitad imposible. Solo un subproblema; combinar es trivial. `T(n) = T(n/2) + c = Θ(log n)`.

### MergeSort y QuickSort
En **MergeSort** el trabajo está en **combinar**: las dos sublistas ya están ordenadas, así que basta comparar sus primeros elementos, tomar el menor y avanzar (cremallera). En **QuickSort** el trabajo está en **dividir** (partición) y combinar no cuesta nada.

#### ➕ Paso a paso: combinar `[1, 4]` y `[2, 3]`
(Ejemplo pedido en el comentario C-218e4d1df3.)
| Paso | Izquierda | Derecha | Comparación | Resultado |
|---|---|---|---|---|
| 1 | **1**, 4 | **2**, 3 | 1 < 2 → tomar 1 | [1] |
| 2 | **4** | **2**, 3 | 4 > 2 → tomar 2 | [1, 2] |
| 3 | **4** | **3** | 4 > 3 → tomar 3 | [1, 2, 3] |
| 4 | **4** | — | derecha vacía → copiar el resto | [1, 2, 3, 4] |
Cada paso hace una comparación y avanza un puntero: combinar n elementos cuesta **O(n)**.

### Moneda falsa (examen)
8 monedas, una más liviana. Dividir en 4 y 4, pesar, quedarse con el grupo liviano: 3 pesadas (8 → 4 → 2 → 1).
➕ Mejor: dividir en **tres** grupos (3, 3, 2). Si los dos de 3 equilibran, la falsa está en el de 2 (una pesada más); si no, en el liviano de 3 (pesar 1 contra 1). **2 pesadas.** En general `⌈log₃ n⌉`, porque la balanza tiene tres resultados.

### k-ésimo menor: Quickselect (examen)
1. Elegir pivote (aleatorio). 2. Particionar; el pivote queda en `pos`. 3. Si `k == pos`, es la respuesta; si `k < pos`, buscar solo a la izquierda; si no, a la derecha con `k − pos − 1`.
Como solo se sigue **un** lado: promedio **O(n)** (n + n/2 + n/4 + … ≈ 2n), peor caso O(n²). ➕ Con la «mediana de medianas» el peor caso es O(n).

### Divisibilidad por 11 (examen)
Agrupar los dígitos en parejas desde la derecha y sumarlas; el número es divisible por 11 si la suma lo es. Se repite hasta tener 2 dígitos.
`839472` → `83 + 94 + 72 = 249` → `2 + 49 = 51` → 51 no es múltiplo de 11 → **no divisible**. ➕ Comprobación: 839472 = 11 · 76315 + 7.

### ➕ Subarreglo de suma máxima (versión DyV)
La mejor subsecuencia contigua está entera en la mitad izquierda, entera en la derecha, o **cruza el centro**. La que cruza se calcula en O(n) extendiendo desde el centro hacia ambos lados. `T(n) = 2T(n/2) + n = Θ(n log n)`. (Kadane, con programación dinámica, lo resuelve en O(n).)

### ➕ Otros clásicos
Multiplicación de Karatsuba (3 productos en vez de 4: Θ(n^1.585)), Strassen para matrices (7 productos: Θ(n^2.81)), par de puntos más cercano (Θ(n log n)), exponenciación rápida (`xⁿ = (x^{n/2})²`: Θ(log n)).

## DyV frente a otras estrategias

| | Divide y vencerás | Programación dinámica | Voraz |
|---|---|---|---|
| Subproblemas | independientes | se repiten | uno por paso |
| Decisiones | todas las ramas | todas, recordadas en tabla | una, sin retroceso |
| Ejemplo | MergeSort | mochila 0/1 | Huffman |

## Fuentes originales

- [[Humano/Materias/Algoritmos/Teoria/9.2 Divide para vencer]]
- [[Humano/Materias/Algoritmos/Practica para parciales/Practica segundo parcial/Problemas Resueltos]]

## Retroalimentación

Crea un comentario con `./estudiar.sh comentar`. Los comentarios se conservan fuera de esta nota para no perderlos al regenerar.
