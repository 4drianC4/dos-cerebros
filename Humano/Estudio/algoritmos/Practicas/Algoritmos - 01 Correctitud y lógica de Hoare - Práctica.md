---
origen: ia
estado: pendiente_revision_humana
perfil: estudio
materia: algoritmos
tipo: practica
ejecucion: 20261126T133726-e8e45184
fuentes: ["Humano/Materias/Algoritmos/Teoria/1. Correctitud.md", "Humano/Materias/Algoritmos/Draws/1.Correctitud/0.Ejercicios.excalidraw.md", "Humano/Materias/Algoritmos/Draws/1.Correctitud/asignacion.excalidraw.md", "Humano/Materias/Algoritmos/Draws/1.Correctitud/Composicion.excalidraw.md", "Humano/Materias/Algoritmos/Draws/1.Correctitud/condicional.excalidraw.md", "Humano/Materias/Algoritmos/Draws/1.Correctitud/Formalidad.excalidraw.md", "Humano/Materias/Algoritmos/Draws/1.Correctitud/QueLeInteresaALaCorrectitud.excalidraw.md", "Humano/Materias/Algoritmos/Draws/1.Correctitud/ReforzamientoYDebilitacion.excalidraw.md", "Humano/Materias/Algoritmos/Draws/1.Correctitud/repeticion.excalidraw.md"]
tags: [dos-cerebros, ia, practica, algoritmos]
---
# Algoritmos Avanzados · 01 Correctitud y lógica de Hoare · Práctica

> [!warning] Propuesta de IA
> Pendiente de revisión humana. No sustituye las fuentes ni acredita dominio.

[[Humano/Estudio/algoritmos/Algoritmos - Mapa de estudio|Mapa de estudio]] · [[Humano/Estudio/algoritmos/Apuntes/Algoritmos - 01 Correctitud y lógica de Hoare|Apunte]] · [[Humano/Estudio/algoritmos/Observaciones/Algoritmos - 01 Correctitud y lógica de Hoare - Observaciones|Observaciones]] · [[Humano/Estudio/algoritmos/Soluciones/Algoritmos - 01 Correctitud y lógica de Hoare - Soluciones|Soluciones]]

Resuelve sin mirar el apunte. Niveles: ● recordar · ●● aplicar · ●●● analizar.

### P1 · ● Conceptos
Define precondición, postcondición, correctitud parcial y correctitud total. Da un programa parcialmente correcto que no sea totalmente correcto.
[[Humano/Estudio/algoritmos/Soluciones/Algoritmos - 01 Correctitud y lógica de Hoare - Soluciones#Solución P1|Ver solución]]

### P2 · ●● Precondición más débil
Calcula `?` en cada terna:
a) `{?} x := x + 3 {x > 10}`
b) `{?} y := 2*x - 1 {y ≥ 5}`
c) `{?} x := x + 1; y := y * x {y = 6 ∧ x = 3}`
[[Humano/Estudio/algoritmos/Soluciones/Algoritmos - 01 Correctitud y lógica de Hoare - Soluciones#Solución P2|Ver solución]]

### P3 · ●● Intercambio
Demuestra con la regla de asignación y la composición secuencial:
`{x = a ∧ y = b} t := x; x := y; y := t {x = b ∧ y = a}`
[[Humano/Estudio/algoritmos/Soluciones/Algoritmos - 01 Correctitud y lógica de Hoare - Soluciones#Solución P3|Ver solución]]

### P4 · ●● Condicional
Demuestra `{true} if x < 0 then y := -x else y := x {y = |x|}`.
[[Humano/Estudio/algoritmos/Soluciones/Algoritmos - 01 Correctitud y lógica de Hoare - Soluciones#Solución P4|Ver solución]]

### P5 · ●● Especificar
Escribe `P` y `Q` formales para: (a) la raíz cuadrada entera de `n`; (b) el índice del mínimo de un arreglo `A[0..n-1]`.
[[Humano/Estudio/algoritmos/Soluciones/Algoritmos - 01 Correctitud y lógica de Hoare - Soluciones#Solución P5|Ver solución]]

### P6 · ●●● Bucle completo
```
i := 0; s := 0
while i < n do
    s := s + A[i]; i := i + 1
```
Con `P: n ≥ 0` y `Q: s = Σ_{k=0}^{n-1} A[k]`, propone invariante y variante y verifica las tres obligaciones y la terminación.
[[Humano/Estudio/algoritmos/Soluciones/Algoritmos - 01 Correctitud y lógica de Hoare - Soluciones#Solución P6|Ver solución]]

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
