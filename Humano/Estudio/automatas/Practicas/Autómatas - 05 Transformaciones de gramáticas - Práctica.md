---
origen: ia
estado: pendiente_revision_humana
perfil: estudio
materia: automatas
tipo: practica
ejecucion: 20261126T133727-5525ad41
fuentes: ["Humano/Materias/Automatas/Gramáticas libres de contexto.md", "Humano/Materias/Automatas/primer parcial revisión/Drawing 2025-10-20 00.46.31.excalidraw.md", "Humano/Materias/Automatas/MAINt.pdf"]
tags: [dos-cerebros, ia, practica, automatas]
---
# Autómatas y Lenguajes Formales · 05 Transformaciones de gramáticas · Práctica

> [!warning] Propuesta de IA
> Pendiente de revisión humana. No sustituye las fuentes ni acredita dominio.

[[Humano/Estudio/automatas/Autómatas - Mapa de estudio|Mapa de estudio]] · [[Humano/Estudio/automatas/Apuntes/Autómatas - 05 Transformaciones de gramáticas|Apunte]] · [[Humano/Estudio/automatas/Observaciones/Autómatas - 05 Transformaciones de gramáticas - Observaciones|Observaciones]] · [[Humano/Estudio/automatas/Soluciones/Autómatas - 05 Transformaciones de gramáticas - Soluciones|Soluciones]]

Resuelve sin mirar el apunte. Niveles: ● recordar · ●● aplicar · ●●● analizar.

### P1 · ●● Factorizar
Factoriza a la izquierda: (a) `A → ab | ac | d`; (b) `S → if E then S | if E then S else S | x`.
[[Humano/Estudio/automatas/Soluciones/Autómatas - 05 Transformaciones de gramáticas - Soluciones#Solución P1|Ver solución]]

### P2 · ●● Recursión izquierda simple
Elimina la recursión a la izquierda de `B → Bb | a` y describe el lenguaje.
[[Humano/Estudio/automatas/Soluciones/Autómatas - 05 Transformaciones de gramáticas - Soluciones#Solución P2|Ver solución]]

### P3 · ●● Expresiones
Elimina la recursión a la izquierda de `E → E + T | T`, `T → T * F | F`, `F → n | (E)`.
[[Humano/Estudio/automatas/Soluciones/Autómatas - 05 Transformaciones de gramáticas - Soluciones#Solución P3|Ver solución]]

### P4 · ●●● Varias alternativas
Elimina la recursión a la izquierda de `A → Aa | Ab | c | d`.
[[Humano/Estudio/automatas/Soluciones/Autómatas - 05 Transformaciones de gramáticas - Soluciones#Solución P4|Ver solución]]

## Fuentes originales

- [[Humano/Materias/Automatas/Gramáticas libres de contexto]]
- [[Humano/Materias/Automatas/primer parcial revisión/Drawing 2025-10-20 00.46.31.excalidraw]]
- [[Humano/Materias/Automatas/MAINt.pdf]]

## Retroalimentación

Crea un comentario con `./estudiar.sh comentar`. Los comentarios se conservan fuera de esta nota para no perderlos al regenerar.
