---
origen: ia
estado: pendiente_revision_humana
perfil: estudio
materia: estructura
tipo: soluciones
ejecucion: 20261126T133728-eea4097d
fuentes: ["Humano/Materias/EstructuraYSemantica22025/cap7/cap8. Prolog.md", "Humano/Materias/EstructuraYSemantica22025/cap7/Prolog.pdf", "Humano/Materias/EstructuraYSemantica22025/cap7/Drawing 2025-11-06 11.38.14.excalidraw.md", "Humano/Materias/EstructuraYSemantica22025/cap7/Drawing 2025-11-10 11.48.21.excalidraw.md", "Humano/Materias/EstructuraYSemantica22025/cap7/Recursividad.excalidraw.md", "Humano/Materias/EstructuraYSemantica22025/Practica Segundo Parcial/EJERCICIOS_SEGUNDOP.pdf"]
tags: [dos-cerebros, ia, soluciones, estructura]
---
# Estructura y Semántica 2/2025 · 12 Programación lógica y Prolog · Soluciones

> [!warning] Propuesta de IA
> Pendiente de revisión humana. No sustituye las fuentes ni acredita dominio.

[[Humano/Estudio/estructura/Estructura 2-2025 - Mapa de estudio|Mapa de estudio]] · [[Humano/Estudio/estructura/Apuntes/Estructura 2-2025 - 12 Programación lógica y Prolog|Apunte]] · [[Humano/Estudio/estructura/Observaciones/Estructura 2-2025 - 12 Programación lógica y Prolog - Observaciones|Observaciones]] · [[Humano/Estudio/estructura/Practicas/Estructura 2-2025 - 12 Programación lógica y Prolog - Práctica|Práctica]]

### Solución P1
a) Sí: `X = a, Y = b`. b) No: `X` no puede ser `a` y `b`. c) Sí: `H = 1, T = [2, 3]`. d) Sí: `X = g(Z)` y `g(Z) = g(Y)` → `Z = Y`; resultado `X = g(Y)`.

### Solución P2
```prolog
abuelo(A, N)  :- padre(A, P), padre(P, N).
hermano(X, Y) :- padre(P, X), padre(P, Y), X \= Y.
```
`abuelo(juan, Q)` → `Q = ana ; Q = luis`.

### Solución P3
```prolog
longitud([], 0).
longitud([_|T], N) :- longitud(T, M), N is M + 1.
suma([], 0).
suma([H|T], S) :- suma(T, S1), S is S1 + H.
miembro(X, [X|_]).
miembro(X, [_|T]) :- miembro(X, T).
```

### Solución P4
1. `X = [], Y = [1, 2]` (primera cláusula).
2. `X = [1], Y = [2]`.
3. `X = [1, 2], Y = []`.
Después, `false`.

### Solución P5
Si `X >= Y` se cumple, el corte descarta la segunda cláusula: `M = 5` y no hay más soluciones. Sin el corte, al pedir otra solución Prolog probaría la segunda cláusula y daría también `M = 3`, **incorrecto**. (Versión más segura: `max(X, Y, Y) :- X < Y.` como segunda cláusula.)

## Fuentes originales

- [[Humano/Materias/EstructuraYSemantica22025/cap7/cap8. Prolog]]
- [[Humano/Materias/EstructuraYSemantica22025/cap7/Prolog.pdf]]
- [[Humano/Materias/EstructuraYSemantica22025/cap7/Drawing 2025-11-06 11.38.14.excalidraw]]
- [[Humano/Materias/EstructuraYSemantica22025/cap7/Drawing 2025-11-10 11.48.21.excalidraw]]
- [[Humano/Materias/EstructuraYSemantica22025/cap7/Recursividad.excalidraw]]
- [[Humano/Materias/EstructuraYSemantica22025/Practica Segundo Parcial/EJERCICIOS_SEGUNDOP.pdf]]

## Retroalimentación

Crea un comentario con `./estudiar.sh comentar`. Los comentarios se conservan fuera de esta nota para no perderlos al regenerar.
