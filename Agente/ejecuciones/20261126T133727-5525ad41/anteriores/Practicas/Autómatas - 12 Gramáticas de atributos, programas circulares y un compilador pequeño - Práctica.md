---
origen: ia
estado: pendiente_revision_humana
perfil: estudio
materia: automatas
tipo: practica
ejecucion: 20261126T133319-7c502b23
fuentes: ["Humano/Materias/Automatas/MAINt.pdf"]
tags: [dos-cerebros, ia, practica, automatas]
---
# Autómatas y Lenguajes Formales · 12 Gramáticas de atributos, programas circulares y un compilador pequeño · Práctica

> [!warning] Propuesta de IA
> Pendiente de revisión humana. No sustituye las fuentes ni acredita dominio.

[[Humano/Estudio/automatas/Autómatas - Mapa de estudio|Mapa de estudio]] · [[Humano/Estudio/automatas/Apuntes/Autómatas - 12 Gramáticas de atributos, programas circulares y un compilador pequeño|Apunte]] · [[Humano/Estudio/automatas/Observaciones/Autómatas - 12 Gramáticas de atributos, programas circulares y un compilador pequeño - Observaciones|Observaciones]] · [[Humano/Estudio/automatas/Soluciones/Autómatas - 12 Gramáticas de atributos, programas circulares y un compilador pequeño - Soluciones|Soluciones]]

Resuelve sin mirar el apunte. Niveles: ● recordar · ●● aplicar · ●●● analizar.

### P1 · ● Atributos
Clasifica como sintetizado o heredado: (a) el valor de una expresión; (b) el nivel de anidamiento de un bloque; (c) la tabla de símbolos visible en una sentencia; (d) el tipo de una expresión.
[[Humano/Estudio/automatas/Soluciones/Autómatas - 12 Gramáticas de atributos, programas circulares y un compilador pequeño - Soluciones#Solución P1|Ver solución]]

### P2 · ●● rep-min a mano
Aplica rep-min a `Nodo (Hoja 5) (Nodo (Hoja 2) (Hoja 7))`. Indica qué se sintetiza y qué se hereda.
[[Humano/Estudio/automatas/Soluciones/Autómatas - 12 Gramáticas de atributos, programas circulares y un compilador pequeño - Soluciones#Solución P2|Ver solución]]

### P3 · ●●● rep-min en Haskell
Escribe rep-min en una sola pasada usando la función auxiliar `Int -> (Int, Arbol)`.
[[Humano/Estudio/automatas/Soluciones/Autómatas - 12 Gramáticas de atributos, programas circulares y un compilador pequeño - Soluciones#Solución P3|Ver solución]]

### P4 · ●● Máquina de pila
Genera el código de pila de `(8 − 3) * 2` y ejecútalo, cuidando el orden de los operandos.
[[Humano/Estudio/automatas/Soluciones/Autómatas - 12 Gramáticas de atributos, programas circulares y un compilador pequeño - Soluciones#Solución P4|Ver solución]]

## Fuentes originales

- [[Humano/Materias/Automatas/MAINt.pdf]]

## Retroalimentación

Crea un comentario con `./estudiar.sh comentar`. Los comentarios se conservan fuera de esta nota para no perderlos al regenerar.
