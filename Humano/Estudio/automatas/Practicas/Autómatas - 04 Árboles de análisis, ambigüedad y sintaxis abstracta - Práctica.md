---
origen: ia
estado: pendiente_revision_humana
perfil: estudio
materia: automatas
tipo: practica
ejecucion: 20261126T133727-5525ad41
fuentes: ["Humano/Materias/Automatas/Gramáticas libres de contexto.md", "Humano/Materias/Automatas/Notebook/SintaxisConcretayAbscracta.excalidraw.md", "Humano/Materias/Automatas/Notebook/dearbolacadconcreta.excalidraw.md", "Humano/Materias/Automatas/MAINt.pdf"]
tags: [dos-cerebros, ia, practica, automatas]
---
# Autómatas y Lenguajes Formales · 04 Árboles de análisis, ambigüedad y sintaxis abstracta · Práctica

> [!warning] Propuesta de IA
> Pendiente de revisión humana. No sustituye las fuentes ni acredita dominio.

[[Humano/Estudio/automatas/Autómatas - Mapa de estudio|Mapa de estudio]] · [[Humano/Estudio/automatas/Apuntes/Autómatas - 04 Árboles de análisis, ambigüedad y sintaxis abstracta|Apunte]] · [[Humano/Estudio/automatas/Observaciones/Autómatas - 04 Árboles de análisis, ambigüedad y sintaxis abstracta - Observaciones|Observaciones]] · [[Humano/Estudio/automatas/Soluciones/Autómatas - 04 Árboles de análisis, ambigüedad y sintaxis abstracta - Soluciones|Soluciones]]

Resuelve sin mirar el apunte. Niveles: ● recordar · ●● aplicar · ●●● analizar.

### P1 · ●● Demostrar ambigüedad
Con `S → SS | s`, da dos derivaciones más a la izquierda de `sss` que correspondan a árboles distintos.
[[Humano/Estudio/automatas/Soluciones/Autómatas - 04 Árboles de análisis, ambigüedad y sintaxis abstracta - Soluciones#Solución P1|Ver solución]]

### P2 · ●● Expresiones
Muestra que `E → E + E | E * E | n` es ambigua usando `n + n * n`. ¿Qué árbol corresponde a la interpretación habitual?
[[Humano/Estudio/automatas/Soluciones/Autómatas - 04 Árboles de análisis, ambigüedad y sintaxis abstracta - Soluciones#Solución P2|Ver solución]]

### P3 · ●●● Desambiguar
Escribe una gramática no ambigua para el lenguaje de P2 en la que `*` tenga más prioridad que `+` y ambos asocien a la izquierda.
[[Humano/Estudio/automatas/Soluciones/Autómatas - 04 Árboles de análisis, ambigüedad y sintaxis abstracta - Soluciones#Solución P3|Ver solución]]

### P4 · ●● Sintaxis abstracta
Define un `data Expr` para las expresiones de P2 y escribe el AST de `2 + 3 * 4` y su valor.
[[Humano/Estudio/automatas/Soluciones/Autómatas - 04 Árboles de análisis, ambigüedad y sintaxis abstracta - Soluciones#Solución P4|Ver solución]]

## Fuentes originales

- [[Humano/Materias/Automatas/Gramáticas libres de contexto]]
- [[Humano/Materias/Automatas/Notebook/SintaxisConcretayAbscracta.excalidraw]]
- [[Humano/Materias/Automatas/Notebook/dearbolacadconcreta.excalidraw]]
- [[Humano/Materias/Automatas/MAINt.pdf]]

## Retroalimentación

Crea un comentario con `./estudiar.sh comentar`. Los comentarios se conservan fuera de esta nota para no perderlos al regenerar.
