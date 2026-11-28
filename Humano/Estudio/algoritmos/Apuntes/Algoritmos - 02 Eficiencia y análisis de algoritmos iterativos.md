---
origen: ia
estado: pendiente_revision_humana
perfil: estudio
materia: algoritmos
tipo: apunte
ejecucion: 20261126T133726-e8e45184
fuentes: ["Humano/Materias/Algoritmos/Teoria/2. Eficiencia.md", "Humano/Materias/Algoritmos/Draws/analisis de algoritmos.excalidraw.md", "Humano/Materias/Algoritmos/examenesPasados/PP/Algoritmos Avanzados/For y For.md", "Humano/Materias/Algoritmos/examenesPasados/PP/Algoritmos Avanzados/While y For.md", "Humano/Materias/Algoritmos/examenesPasados/PP/Algoritmos Avanzados/While y While.md", "Humano/Materias/Algoritmos/examenesPasados/PP/Algoritmos Avanzados/primerParcialTeorico.excalidraw.md", "Humano/Materias/Algoritmos/Practica para parciales/Practica primer parcial/Drawing 2026-04-20 11.54.40.excalidraw.md"]
tags: [dos-cerebros, ia, apunte, algoritmos]
---
# Algoritmos Avanzados · 02 Eficiencia y análisis de algoritmos iterativos

> [!info] Apunte mejorado por IA
> Reescrito y ampliado a partir de tus apuntes originales (lista al final). Las secciones con ➕ añaden conocimiento que no estaba en clase. Pendiente de revisión humana.

[[Humano/Estudio/algoritmos/Algoritmos - Mapa de estudio|Mapa de estudio]] · [[Humano/Estudio/algoritmos/Observaciones/Algoritmos - 02 Eficiencia y análisis de algoritmos iterativos - Observaciones|Observaciones]] · [[Humano/Estudio/algoritmos/Practicas/Algoritmos - 02 Eficiencia y análisis de algoritmos iterativos - Práctica|Práctica]] · [[Humano/Estudio/algoritmos/Soluciones/Algoritmos - 02 Eficiencia y análisis de algoritmos iterativos - Soluciones|Soluciones]]

## Para qué se analiza la eficiencia

El análisis de algoritmos es la forma sistemática de **medir el consumo de recursos** (tiempo y memoria) y **elegir la mejor solución** entre varias. Siempre supone que la solución ya es **correcta** (tema 01).

Notación del curso: `T(n)` es el tiempo en función del tamaño de la entrada `n`. Se distingue:
- **Expresión:** todo lo que produce un valor (`a + b`, `i < n`).
- **Instrucción:** los pasos: asignación, condicional, repetición, declaración, retorno.

## Modelo de conteo (costo por operación elemental)

En clase se cuenta cada operación elemental con costo 1: acceso, operación aritmética, comparación, asignación. Ejemplos: `res = res + i*j` → 1 acceso a `res` + 1 producto + 1 suma + 1 asignación + acceso a i, j ≈ **5**; `i++` cuenta **3** (leer, sumar, asignar). Las declaraciones sin inicializar cuestan 0.

### Fórmula del for
Para `para i = Vini hasta Vfin paso k` con cuerpo de costo `T_cuerpo`:

`T_for = (Vfin − Vini)/k + 2 + ((Vfin − Vini)/k + 1) · T_cuerpo`

(inicialización y comparaciones de control, más el cuerpo por cada vuelta). Si el cuerpo depende del índice, el producto se reemplaza por una **sumatoria**.

## Sumatorias que hay que dominar ➕

| Sumatoria | Resultado |
|---|---|
| `Σ_{i=1..n} 1` | `n` |
| `Σ_{i=1..n} i` | `n(n+1)/2` |
| `Σ_{i=1..n} i²` | `n(n+1)(2n+1)/6` |
| `Σ_{i=0..k−1} r^i` | `(r^k − 1)/(r − 1)`, r ≠ 1 (con r = 2: `2^k − 1`; k = 4 → 1+2+4+8 = 15) |
| `Σ_{i=1..n} log i` | `Θ(n log n)` |

## Ejercicios resueltos del primer parcial

### 1. Dos for anidados
```
para i = 1 hasta n
   para j = i hasta 2n
      res = res + i*j        // costo 5
```
Interno: `(2n − i + 2) + 5(2n − i + 1) = 12n − 6i + 7`.
Total: `T = n + 1 + Σ_{i=1..n}(12n − 6i + 7) = 9n² + 5n + 1` → **O(n²)**.

### 2. While con duplicación y for interno
```
mientras n < m
   para i = 1; i < n      // i ≤ n − 1
      res = res * i
   n = 2n
retornar res
```
Primera idea (incorrecta): `3(k+1) + 4kn + 1`, como si n fuera fijo. **Pero n se duplica**: en la vuelta j vale `2^j·n`, así que el trabajo interno es una suma geométrica. Con `k = log₂(m/n)` vueltas:

`T = 3(k+1) + 4n·Σ_{j=0..k−1} 2^j + 1 = 3(log₂(m/n) + 1) + 4(m − n) + 1` → **O(m)**.

> [!warning] Corrección
> El cálculo exacto supone que `2^k·n = m`. Para m que no sea `n` por potencia de 2, k es `⌈log₂(m/n)⌉` y la cota sigue siendo O(m). Además el código original no inicializa `res`; hay que hacerlo (`res = 1` para producto). El enunciado del parcial usa `res = res + i` y la resolución `res = res * i`: son programas distintos con el mismo costo.

**Lección:** cuando una variable de control cambia dentro del ciclo externo, no se puede multiplicar; hay que sumar el costo de cada vuelta.

### 3. Dos while anidados
```
i = 0; a = 0
mientras i < n
   j = i
   mientras j < n
      a = 2a; j++
   a = a + 1; i++
```
Interno (n − i vueltas, condición 3, cuerpo 6): `9n − 9i + 3`. Cuerpo externo: `9n − 9i + 10`.
`T(n) = 2 + 3(n + 1) + Σ_{i=0..n−1}(9n − 9i + 10) = (9n² + 35n + 10)/2` → **O(n²)**.

## Notación asintótica ➕

| Notación | Significado | Lectura |
|---|---|---|
| `O(g)` | `T(n) ≤ c·g(n)` para n grande | cota superior («a lo sumo») |
| `Ω(g)` | `T(n) ≥ c·g(n)` | cota inferior («al menos») |
| `Θ(g)` | ambas | crecimiento exacto |

Regla práctica: quedarse con el término dominante y quitar constantes: `9n² + 5n + 1 = Θ(n²)`.

Jerarquía: `1 < log n < √n < n < n log n < n² < n³ < 2ⁿ < n!`.

**Mejor, peor y caso promedio:** la búsqueda secuencial es O(1) en el mejor caso (está al principio), O(n) en el peor. En examen, salvo que se pida otra cosa, se analiza el **peor caso**.

## ➕ Errores frecuentes
- Multiplicar vueltas × costo cuando el costo depende del índice.
- Olvidar la última comparación del ciclo (la que da falso): por eso aparecen los «+1» y «+2».
- Confundir `i < n` con `i ≤ n` (una vuelta de diferencia).

## Fuentes originales

- [[Humano/Materias/Algoritmos/Teoria/2. Eficiencia]]
- [[Humano/Materias/Algoritmos/Draws/analisis de algoritmos.excalidraw]]
- [[Humano/Materias/Algoritmos/examenesPasados/PP/Algoritmos Avanzados/For y For]]
- [[Humano/Materias/Algoritmos/examenesPasados/PP/Algoritmos Avanzados/While y For]]
- [[Humano/Materias/Algoritmos/examenesPasados/PP/Algoritmos Avanzados/While y While]]
- [[Humano/Materias/Algoritmos/examenesPasados/PP/Algoritmos Avanzados/primerParcialTeorico.excalidraw]]
- [[Humano/Materias/Algoritmos/Practica para parciales/Practica primer parcial/Drawing 2026-04-20 11.54.40.excalidraw]]

## Retroalimentación

Crea un comentario con `./estudiar.sh comentar`. Los comentarios se conservan fuera de esta nota para no perderlos al regenerar.
