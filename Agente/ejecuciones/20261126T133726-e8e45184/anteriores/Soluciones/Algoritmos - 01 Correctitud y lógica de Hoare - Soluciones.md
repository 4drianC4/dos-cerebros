---
origen: ia
estado: pendiente_revision_humana
perfil: estudio
materia: algoritmos
tipo: soluciones
ejecucion: 20261126T132925-5463afde
fuentes: ["Humano/Materias/Algoritmos/Teoria/1. Correctitud.md", "Humano/Materias/Algoritmos/Draws/1.Correctitud/0.Ejercicios.excalidraw.md", "Humano/Materias/Algoritmos/Draws/1.Correctitud/asignacion.excalidraw.md", "Humano/Materias/Algoritmos/Draws/1.Correctitud/Composicion.excalidraw.md", "Humano/Materias/Algoritmos/Draws/1.Correctitud/condicional.excalidraw.md", "Humano/Materias/Algoritmos/Draws/1.Correctitud/Formalidad.excalidraw.md", "Humano/Materias/Algoritmos/Draws/1.Correctitud/QueLeInteresaALaCorrectitud.excalidraw.md", "Humano/Materias/Algoritmos/Draws/1.Correctitud/ReforzamientoYDebilitacion.excalidraw.md", "Humano/Materias/Algoritmos/Draws/1.Correctitud/repeticion.excalidraw.md"]
tags: [dos-cerebros, ia, soluciones, algoritmos]
---
# Algoritmos Avanzados · 01 Correctitud y lógica de Hoare · Soluciones

> [!warning] Propuesta de IA
> Pendiente de revisión humana. No sustituye las fuentes ni acredita dominio.

[[Humano/Estudio/algoritmos/Algoritmos - Mapa de estudio|Mapa de estudio]] · [[Humano/Estudio/algoritmos/Apuntes/Algoritmos - 01 Correctitud y lógica de Hoare|Apunte]] · [[Humano/Estudio/algoritmos/Observaciones/Algoritmos - 01 Correctitud y lógica de Hoare - Observaciones|Observaciones]] · [[Humano/Estudio/algoritmos/Practicas/Algoritmos - 01 Correctitud y lógica de Hoare - Práctica|Práctica]]

### Solución P1
- **Precondición:** condición que se supone verdadera al iniciar. **Postcondición:** condición que debe valer al terminar.
- **Parcial:** si termina partiendo de `P`, termina en `Q`. **Total:** parcial + terminación garantizada.
- Ejemplo: `{true} while x ≠ 0 do x := x - 2 {x = 0}`. Si termina, `x = 0` (parcialmente correcto), pero con `x` impar o negativo nunca termina.

**Criterio:** 1 punto por cada definición y 1 por un ejemplo válido con el motivo de no terminación.

### Solución P2
a) Sustituir `x` por `x+3` en `x > 10`: `x + 3 > 10` → **`x > 7`**.
b) `2x − 1 ≥ 5` → **`x ≥ 3`**.
c) Hacia atrás. Primero `y := y*x`: `y*x = 6 ∧ x = 3`, que equivale a `y = 2 ∧ x = 3`. Luego `x := x+1`: `y = 2 ∧ x + 1 = 3` → **`y = 2 ∧ x = 2`**.

### Solución P3
Hacia atrás desde `x = b ∧ y = a`:
1. `y := t` → `x = b ∧ t = a`.
2. `x := y` → `y = b ∧ t = a`.
3. `t := x` → `y = b ∧ x = a`.
La precondición obtenida `x = a ∧ y = b` coincide con `P`. Por composición, la terna vale.

### Solución P4
Regla del condicional: hay que probar dos ternas.
- Rama `x < 0`: `{x < 0} y := -x {y = |x|}`. Precondición más débil: `-x = |x|`, cierto cuando `x < 0`. ✔
- Rama `x ≥ 0`: `{x ≥ 0} y := x {y = |x|}`. Precondición más débil: `x = |x|`, cierto cuando `x ≥ 0`. ✔
Como `true ∧ B` y `true ∧ ¬B` implican esas condiciones, la terna es válida.

### Solución P5
a) `P: n ≥ 0` · `Q: r² ≤ n < (r+1)² ∧ r ≥ 0`.
b) `P: n ≥ 1` · `Q: 0 ≤ k < n ∧ ∀j (0 ≤ j < n ⇒ A[k] ≤ A[j]) ∧ A = A₀`.
Error típico: olvidar `n ≥ 1` en (b); sin elementos no hay mínimo.

### Solución P6
- **Invariante:** `I: 0 ≤ i ≤ n ∧ s = Σ_{k=0}^{i-1} A[k]`.
- **Inicio:** con `i = 0, s = 0`, la suma vacía es 0 y `0 ≤ 0 ≤ n` porque `n ≥ 0`. ✔
- **Conservación:** si `I ∧ i < n`, tras `s := s + A[i]` se tiene `s = Σ_{k=0}^{i} A[k]`, y tras `i := i+1` vuelve a ser `Σ_{k=0}^{i-1}`; además `i ≤ n`. ✔
- **Salida:** `I ∧ ¬(i < n)` da `i = n`, luego `s = Σ_{k=0}^{n-1} A[k] = Q`. ✔
- **Variante:** `t = n − i`; es entera, `t ≥ 0` por el invariante, y decrece en 1 por vuelta. Termina.

**Criterio:** invariante (3), cada obligación (2 c/u), variante (1).

## Fuentes originales

- [[Humano/Materias/Algoritmos/Teoria/1. Correctitud]]
- [[Humano/Materias/Algoritmos/Draws/1.Correctitud/0.Ejercicios.excalidraw]]
- [[Humano/Materias/Algoritmos/Draws/1.Correctitud/asignacion.excalidraw]]
- [[Humano/Materias/Algoritmos/Draws/1.Correctitud/Composicion.excalidraw]]
- [[Humano/Materias/Algoritmos/Draws/1.Correctitud/condicional.excalidraw]]
- [[Humano/Materias/Algoritmos/Draws/1.Correctitud/Formalidad.excalidraw]]
- [[Humano/Materias/Algoritmos/Draws/1.Correctitud/QueLeInteresaALaCorrectitud.excalidraw]]
- [[Humano/Materias/Algoritmos/Draws/1.Correctitud/ReforzamientoYDebilitacion.excalidraw]]
- [[Humano/Materias/Algoritmos/Draws/1.Correctitud/repeticion.excalidraw]]

## Retroalimentación

Crea un comentario con `./estudiar.sh comentar`. Los comentarios se conservan fuera de esta nota para no perderlos al regenerar.
