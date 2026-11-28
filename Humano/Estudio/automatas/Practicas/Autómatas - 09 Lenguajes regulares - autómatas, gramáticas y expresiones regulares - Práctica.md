---
origen: ia
estado: pendiente_revision_humana
perfil: estudio
materia: automatas
tipo: practica
ejecucion: 20261126T133727-5525ad41
fuentes: ["Humano/Materias/Automatas/MAINt.pdf"]
tags: [dos-cerebros, ia, practica, automatas]
---
# Autómatas y Lenguajes Formales · 09 Lenguajes regulares - autómatas, gramáticas y expresiones regulares · Práctica

> [!warning] Propuesta de IA
> Pendiente de revisión humana. No sustituye las fuentes ni acredita dominio.

[[Humano/Estudio/automatas/Autómatas - Mapa de estudio|Mapa de estudio]] · [[Humano/Estudio/automatas/Apuntes/Autómatas - 09 Lenguajes regulares - autómatas, gramáticas y expresiones regulares|Apunte]] · [[Humano/Estudio/automatas/Observaciones/Autómatas - 09 Lenguajes regulares - autómatas, gramáticas y expresiones regulares - Observaciones|Observaciones]] · [[Humano/Estudio/automatas/Soluciones/Autómatas - 09 Lenguajes regulares - autómatas, gramáticas y expresiones regulares - Soluciones|Soluciones]]

Resuelve sin mirar el apunte. Niveles: ● recordar · ●● aplicar · ●●● analizar.

### P1 · ●● Diseñar un AFD
Diseña un AFD sobre `{a, b}` que acepte las palabras que terminan en `ab`.
[[Humano/Estudio/automatas/Soluciones/Autómatas - 09 Lenguajes regulares - autómatas, gramáticas y expresiones regulares - Soluciones#Solución P1|Ver solución]]

### P2 · ●● Expresiones regulares
Escribe una ER (unión con `+`) para: (a) palabras con un número par de `a`; (b) palabras que contienen `aa`; (c) palabras que no tienen dos `b` seguidas.
[[Humano/Estudio/automatas/Soluciones/Autómatas - 09 Lenguajes regulares - autómatas, gramáticas y expresiones regulares - Soluciones#Solución P2|Ver solución]]

### P3 · ●●● Subconjuntos
AFN con estados `{0, 1, 2}`, inicial 0, final 2: `δ(0, a) = {0, 1}`, `δ(0, b) = {0}`, `δ(1, b) = {2}`. Construye el AFD equivalente.
[[Humano/Estudio/automatas/Soluciones/Autómatas - 09 Lenguajes regulares - autómatas, gramáticas y expresiones regulares - Soluciones#Solución P3|Ver solución]]

### P4 · ●● Gramática regular
Escribe una gramática regular para el lenguaje de P1 y deriva `bab`.
[[Humano/Estudio/automatas/Soluciones/Autómatas - 09 Lenguajes regulares - autómatas, gramáticas y expresiones regulares - Soluciones#Solución P4|Ver solución]]

## Fuentes originales

- [[Humano/Materias/Automatas/MAINt.pdf]]

## Retroalimentación

Crea un comentario con `./estudiar.sh comentar`. Los comentarios se conservan fuera de esta nota para no perderlos al regenerar.
