---
origen: ia
estado: pendiente_revision_humana
perfil: estudio
materia: estructura
tipo: practica
ejecucion: 20261126T133728-eea4097d
fuentes: ["Humano/Materias/EstructuraYSemantica22025/cap7/cap8. Prolog.md", "Humano/Materias/EstructuraYSemantica22025/cap7/Prolog.pdf", "Humano/Materias/EstructuraYSemantica22025/cap7/Drawing 2025-11-06 11.38.14.excalidraw.md", "Humano/Materias/EstructuraYSemantica22025/cap7/Drawing 2025-11-10 11.48.21.excalidraw.md", "Humano/Materias/EstructuraYSemantica22025/cap7/Recursividad.excalidraw.md", "Humano/Materias/EstructuraYSemantica22025/Practica Segundo Parcial/EJERCICIOS_SEGUNDOP.pdf"]
tags: [dos-cerebros, ia, practica, estructura]
---
# Estructura y Semántica 2/2025 · 12 Programación lógica y Prolog · Práctica

> [!warning] Propuesta de IA
> Pendiente de revisión humana. No sustituye las fuentes ni acredita dominio.

[[Humano/Estudio/estructura/Estructura 2-2025 - Mapa de estudio|Mapa de estudio]] · [[Humano/Estudio/estructura/Apuntes/Estructura 2-2025 - 12 Programación lógica y Prolog|Apunte]] · [[Humano/Estudio/estructura/Observaciones/Estructura 2-2025 - 12 Programación lógica y Prolog - Observaciones|Observaciones]] · [[Humano/Estudio/estructura/Soluciones/Estructura 2-2025 - 12 Programación lógica y Prolog - Soluciones|Soluciones]]

Resuelve sin mirar el apunte. Niveles: ● recordar · ●● aplicar · ●●● analizar.

### P1 · ●● Unificación
¿Unifican? Da las sustituciones: (a) `f(X, b) = f(a, Y)`; (b) `f(X, X) = f(a, b)`; (c) `[H|T] = [1, 2, 3]`; (d) `p(X, g(Y)) = p(g(Z), X)`.
[[Humano/Estudio/estructura/Soluciones/Estructura 2-2025 - 12 Programación lógica y Prolog - Soluciones#Solución P1|Ver solución]]

### P2 · ●● Familia
Con `padre(juan, maria). padre(maria, ana). padre(maria, luis).`, escribe `abuelo/2` y `hermano/2`, y responde `abuelo(juan, Q)`.
[[Humano/Estudio/estructura/Soluciones/Estructura 2-2025 - 12 Programación lógica y Prolog - Soluciones#Solución P2|Ver solución]]

### P3 · ●● Listas
Define `longitud/2`, `suma/2` y `miembro/2` para listas.
[[Humano/Estudio/estructura/Soluciones/Estructura 2-2025 - 12 Programación lógica y Prolog - Soluciones#Solución P3|Ver solución]]

### P4 · ●●● append
Con `append([], L, L). append([H|T], L, [H|R]) :- append(T, L, R).`, da todas las soluciones de `append(X, Y, [1, 2])` en el orden en que Prolog las encuentra.
[[Humano/Estudio/estructura/Soluciones/Estructura 2-2025 - 12 Programación lógica y Prolog - Soluciones#Solución P4|Ver solución]]

### P5 · ●● Corte
`max(X, Y, X) :- X >= Y, !.` y `max(_, Y, Y).` ¿Qué hace el corte? ¿Qué pasaría sin él al pedir más soluciones de `max(5, 3, M)`?
[[Humano/Estudio/estructura/Soluciones/Estructura 2-2025 - 12 Programación lógica y Prolog - Soluciones#Solución P5|Ver solución]]

## Fuentes originales

- [[Humano/Materias/EstructuraYSemantica22025/cap7/cap8. Prolog]]
- [[Humano/Materias/EstructuraYSemantica22025/cap7/Prolog.pdf]]
- [[Humano/Materias/EstructuraYSemantica22025/cap7/Drawing 2025-11-06 11.38.14.excalidraw]]
- [[Humano/Materias/EstructuraYSemantica22025/cap7/Drawing 2025-11-10 11.48.21.excalidraw]]
- [[Humano/Materias/EstructuraYSemantica22025/cap7/Recursividad.excalidraw]]
- [[Humano/Materias/EstructuraYSemantica22025/Practica Segundo Parcial/EJERCICIOS_SEGUNDOP.pdf]]

## Retroalimentación

Crea un comentario con `./estudiar.sh comentar`. Los comentarios se conservan fuera de esta nota para no perderlos al regenerar.
