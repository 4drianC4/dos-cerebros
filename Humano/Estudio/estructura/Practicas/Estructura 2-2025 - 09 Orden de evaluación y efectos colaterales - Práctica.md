---
origen: ia
estado: pendiente_revision_humana
perfil: estudio
materia: estructura
tipo: practica
ejecucion: 20261126T133728-eea4097d
fuentes: ["Humano/Materias/EstructuraYSemantica22025/cap5/Cap 5. Estructuras y semántica de lenguajes de programación.md", "Humano/Materias/EstructuraYSemantica22025/cap5/OrdenDeEvaluacion.excalidraw.md", "Humano/Materias/EstructuraYSemantica22025/cap5/efectoColateral.excalidraw.md", "Humano/Materias/EstructuraYSemantica22025/cap5/Preguntas.excalidraw.md", "Humano/Materias/EstructuraYSemantica22025/Examenes pasados/EJERCICIOS_2025.pdf", "Humano/Materias/EstructuraYSemantica22025/Examenes pasados/Ejercicios_pp.pdf"]
tags: [dos-cerebros, ia, practica, estructura]
---
# Estructura y Semántica 2/2025 · 09 Orden de evaluación y efectos colaterales · Práctica

> [!warning] Propuesta de IA
> Pendiente de revisión humana. No sustituye las fuentes ni acredita dominio.

[[Humano/Estudio/estructura/Estructura 2-2025 - Mapa de estudio|Mapa de estudio]] · [[Humano/Estudio/estructura/Apuntes/Estructura 2-2025 - 09 Orden de evaluación y efectos colaterales|Apunte]] · [[Humano/Estudio/estructura/Observaciones/Estructura 2-2025 - 09 Orden de evaluación y efectos colaterales - Observaciones|Observaciones]] · [[Humano/Estudio/estructura/Soluciones/Estructura 2-2025 - 09 Orden de evaluación y efectos colaterales - Soluciones|Soluciones]]

Resuelve sin mirar el apunte. Niveles: ● recordar · ●● aplicar · ●●● analizar.

### P1 · ●● Tres órdenes
`cuad x = x * x`. Evalúa `cuad (2 + 3)` paso a paso con evaluación voraz, normal y perezosa. ¿Cuántas sumas se hacen en cada una?
[[Humano/Estudio/estructura/Soluciones/Estructura 2-2025 - 09 Orden de evaluación y efectos colaterales - Soluciones#Solución P1|Ver solución]]

### P2 · ●● Terminación
`primero x y = x` y `bucle = bucle`. ¿Qué ocurre con `primero 5 bucle` en evaluación voraz y en perezosa?
[[Humano/Estudio/estructura/Soluciones/Estructura 2-2025 - 09 Orden de evaluación y efectos colaterales - Soluciones#Solución P2|Ver solución]]

### P3 · ●● Estrictez
¿Es estricta? (a) `f x = x + 1`; (b) `g x y = if x > 0 then x else y` en `y`; (c) `const x y = x` en `y`.
[[Humano/Estudio/estructura/Soluciones/Estructura 2-2025 - 09 Orden de evaluación y efectos colaterales - Soluciones#Solución P3|Ver solución]]

### P4 · ●●● Efectos colaterales
```c
int c = 0;
int inc() { return ++c; }
int doble(int x) { return x + x; }
```
Con `doble(inc())`, ¿qué resultado da la evaluación voraz? ¿Y una evaluación normal (que reevalúe el argumento en cada uso)? ¿Qué propiedad se pierde?
[[Humano/Estudio/estructura/Soluciones/Estructura 2-2025 - 09 Orden de evaluación y efectos colaterales - Soluciones#Solución P4|Ver solución]]

## Fuentes originales

- [[Humano/Materias/EstructuraYSemantica22025/cap5/Cap 5. Estructuras y semántica de lenguajes de programación]]
- [[Humano/Materias/EstructuraYSemantica22025/cap5/OrdenDeEvaluacion.excalidraw]]
- [[Humano/Materias/EstructuraYSemantica22025/cap5/efectoColateral.excalidraw]]
- [[Humano/Materias/EstructuraYSemantica22025/cap5/Preguntas.excalidraw]]
- [[Humano/Materias/EstructuraYSemantica22025/Examenes pasados/EJERCICIOS_2025.pdf]]
- [[Humano/Materias/EstructuraYSemantica22025/Examenes pasados/Ejercicios_pp.pdf]]

## Retroalimentación

Crea un comentario con `./estudiar.sh comentar`. Los comentarios se conservan fuera de esta nota para no perderlos al regenerar.
