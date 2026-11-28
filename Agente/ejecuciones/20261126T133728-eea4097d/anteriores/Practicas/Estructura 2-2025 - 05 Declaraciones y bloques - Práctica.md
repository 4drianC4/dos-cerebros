---
origen: ia
estado: pendiente_revision_humana
perfil: estudio
materia: estructura
tipo: practica
ejecucion: 20261126T133640-714b85b8
fuentes: ["Humano/Materias/EstructuraYSemantica22025/cap3/Cap3. Nombres, enlaces y ambientes.md", "Humano/Materias/EstructuraYSemantica22025/cap3/declaracionColateral.excalidraw.md", "Humano/Materias/EstructuraYSemantica22025/cap3/DeclaracionSecuencial.excalidraw.md", "Humano/Materias/EstructuraYSemantica22025/cap3/DeclaracionesRecursivas.excalidraw.md", "Humano/Materias/EstructuraYSemantica22025/cap3/BloqueComando.excalidraw.md", "Humano/Materias/EstructuraYSemantica22025/cap3/bloqueExpresion.excalidraw.md"]
tags: [dos-cerebros, ia, practica, estructura]
---
# Estructura y Semántica 2/2025 · 05 Declaraciones y bloques · Práctica

> [!warning] Propuesta de IA
> Pendiente de revisión humana. No sustituye las fuentes ni acredita dominio.

[[Humano/Estudio/estructura/Estructura 2-2025 - Mapa de estudio|Mapa de estudio]] · [[Humano/Estudio/estructura/Apuntes/Estructura 2-2025 - 05 Declaraciones y bloques|Apunte]] · [[Humano/Estudio/estructura/Observaciones/Estructura 2-2025 - 05 Declaraciones y bloques - Observaciones|Observaciones]] · [[Humano/Estudio/estructura/Soluciones/Estructura 2-2025 - 05 Declaraciones y bloques - Soluciones|Soluciones]]

Resuelve sin mirar el apunte. Niveles: ● recordar · ●● aplicar · ●●● analizar.

### P1 · ●● Colateral y secuencial
Con `x = 10` en el ambiente exterior, calcula el resultado de:
(a) `let x = 2 and y = x + 1 in x + y`
(b) `let x = 2 ; y = x + 1 in x + y`
[[Humano/Estudio/estructura/Soluciones/Estructura 2-2025 - 05 Declaraciones y bloques - Soluciones#Solución P1|Ver solución]]

### P2 · ●● Scheme
Relaciona `let`, `let*` y `letrec` con las tres formas de composición y da un ejemplo en el que `let` y `let*` den resultados distintos.
[[Humano/Estudio/estructura/Soluciones/Estructura 2-2025 - 05 Declaraciones y bloques - Soluciones#Solución P2|Ver solución]]

### P3 · ●● Recursión mutua
Escribe `par` e `impar` como declaraciones mutuamente recursivas. ¿Qué forma de declaración hace falta?
[[Humano/Estudio/estructura/Soluciones/Estructura 2-2025 - 05 Declaraciones y bloques - Soluciones#Solución P3|Ver solución]]

### P4 · ●●● Ambiente
Escribe el ambiente que resulta de elaborar `const n = 3; var v: array[1..n] of int; function f(x: int) = x * n` (en ese orden) y explica qué enlaza cada declaración.
[[Humano/Estudio/estructura/Soluciones/Estructura 2-2025 - 05 Declaraciones y bloques - Soluciones#Solución P4|Ver solución]]

## Fuentes originales

- [[Humano/Materias/EstructuraYSemantica22025/cap3/Cap3. Nombres, enlaces y ambientes]]
- [[Humano/Materias/EstructuraYSemantica22025/cap3/declaracionColateral.excalidraw]]
- [[Humano/Materias/EstructuraYSemantica22025/cap3/DeclaracionSecuencial.excalidraw]]
- [[Humano/Materias/EstructuraYSemantica22025/cap3/DeclaracionesRecursivas.excalidraw]]
- [[Humano/Materias/EstructuraYSemantica22025/cap3/BloqueComando.excalidraw]]
- [[Humano/Materias/EstructuraYSemantica22025/cap3/bloqueExpresion.excalidraw]]

## Retroalimentación

Crea un comentario con `./estudiar.sh comentar`. Los comentarios se conservan fuera de esta nota para no perderlos al regenerar.
