---
origen: ia
estado: pendiente_revision_humana
perfil: estudio
materia: estructura
tipo: observaciones
ejecucion: 20261126T133640-714b85b8
fuentes: ["Humano/Materias/EstructuraYSemantica22025/cap7/cap8. Prolog.md", "Humano/Materias/EstructuraYSemantica22025/cap7/Prolog.pdf", "Humano/Materias/EstructuraYSemantica22025/cap7/Drawing 2025-11-06 11.38.14.excalidraw.md", "Humano/Materias/EstructuraYSemantica22025/cap7/Drawing 2025-11-10 11.48.21.excalidraw.md", "Humano/Materias/EstructuraYSemantica22025/cap7/Recursividad.excalidraw.md", "Humano/Materias/EstructuraYSemantica22025/Practica Segundo Parcial/EJERCICIOS_SEGUNDOP.pdf"]
tags: [dos-cerebros, ia, observaciones, estructura]
---
# Estructura y Semántica 2/2025 · 12 Programación lógica y Prolog · Observaciones

> [!warning] Propuesta de IA
> Pendiente de revisión humana. No sustituye las fuentes ni acredita dominio.

[[Humano/Estudio/estructura/Estructura 2-2025 - Mapa de estudio|Mapa de estudio]] · [[Humano/Estudio/estructura/Apuntes/Estructura 2-2025 - 12 Programación lógica y Prolog|Apunte]] · [[Humano/Estudio/estructura/Practicas/Estructura 2-2025 - 12 Programación lógica y Prolog - Práctica|Práctica]] · [[Humano/Estudio/estructura/Soluciones/Estructura 2-2025 - 12 Programación lógica y Prolog - Soluciones|Soluciones]]

## Ideas clave
- Un programa Prolog es un conjunto de **hechos** y **reglas** (cláusulas de Horn); se ejecuta haciendo **consultas**.
- Prolog resuelve por **unificación** (hacer iguales dos términos asignando variables) y **resolución SLD** con búsqueda en profundidad y **backtracking**, probando las cláusulas en orden.
- Las listas se escriben `[H|T]`; la recursión sobre listas tiene un caso base (lista vacía) y un caso recursivo.
- `is` evalúa aritmética; `=` solo unifica. El **corte** `!` impide volver atrás sobre las elecciones hechas en la regla; `fail` fuerza el backtracking.

## Confusiones y errores frecuentes
- Escribir `N = M + 1` esperando un número (unifica `N` con el término `M+1`).
- Poner el caso recursivo antes del base o la regla recursiva a la izquierda (`ancestro(X,Z) :- ancestro(Y,Z), …`) y provocar recursión infinita.
- Usar el corte sin entender qué soluciones elimina.

## Lo que el original deja flojo
Los ejercicios de examen (diagnóstico médico, divisibilidad) están resueltos; faltan trazas de unificación y de backtracking con varias soluciones.

## Conexiones
- Tema 01: paradigma lógico. Tema 05: las reglas son declaraciones de relaciones.
- IA 2: representación del conocimiento con reglas.

## Autoevaluación rápida
1. ¿Qué diferencia hay entre `=` e `is`?
2. ¿Qué hace el corte?
3. ¿Cuántas soluciones da `append(X, Y, [1,2])`?

## Fuentes originales

- [[Humano/Materias/EstructuraYSemantica22025/cap7/cap8. Prolog]]
- [[Humano/Materias/EstructuraYSemantica22025/cap7/Prolog.pdf]]
- [[Humano/Materias/EstructuraYSemantica22025/cap7/Drawing 2025-11-06 11.38.14.excalidraw]]
- [[Humano/Materias/EstructuraYSemantica22025/cap7/Drawing 2025-11-10 11.48.21.excalidraw]]
- [[Humano/Materias/EstructuraYSemantica22025/cap7/Recursividad.excalidraw]]
- [[Humano/Materias/EstructuraYSemantica22025/Practica Segundo Parcial/EJERCICIOS_SEGUNDOP.pdf]]

## Retroalimentación

Crea un comentario con `./estudiar.sh comentar`. Los comentarios se conservan fuera de esta nota para no perderlos al regenerar.
