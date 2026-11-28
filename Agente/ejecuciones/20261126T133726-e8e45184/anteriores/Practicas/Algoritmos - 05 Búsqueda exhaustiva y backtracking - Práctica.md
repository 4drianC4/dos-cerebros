---
origen: ia
estado: pendiente_revision_humana
perfil: estudio
materia: algoritmos
tipo: practica
ejecucion: 20261126T132925-5463afde
fuentes: ["Humano/Materias/Algoritmos/Teoria/9.1 Busqueda Exaustiva.md"]
tags: [dos-cerebros, ia, practica, algoritmos]
---
# Algoritmos Avanzados · 05 Búsqueda exhaustiva y backtracking · Práctica

> [!warning] Propuesta de IA
> Pendiente de revisión humana. No sustituye las fuentes ni acredita dominio.

[[Humano/Estudio/algoritmos/Algoritmos - Mapa de estudio|Mapa de estudio]] · [[Humano/Estudio/algoritmos/Apuntes/Algoritmos - 05 Búsqueda exhaustiva y backtracking|Apunte]] · [[Humano/Estudio/algoritmos/Observaciones/Algoritmos - 05 Búsqueda exhaustiva y backtracking - Observaciones|Observaciones]] · [[Humano/Estudio/algoritmos/Soluciones/Algoritmos - 05 Búsqueda exhaustiva y backtracking - Soluciones|Soluciones]]

Resuelve sin mirar el apunte. Niveles: ● recordar · ●● aplicar · ●●● analizar.

### P1 · ● Conceptos
Explica la diferencia entre fuerza bruta y backtracking. ¿Qué es la poda?
[[Humano/Estudio/algoritmos/Soluciones/Algoritmos - 05 Búsqueda exhaustiva y backtracking - Soluciones#Solución P1|Ver solución]]

### P2 · ●● Tamaño del espacio
¿Cuántos candidatos genera la fuerza bruta para: (a) permutaciones de 5 elementos, (b) subconjuntos de 10 elementos, (c) asignar 3 colores a 6 vértices?
[[Humano/Estudio/algoritmos/Soluciones/Algoritmos - 05 Búsqueda exhaustiva y backtracking - Soluciones#Solución P2|Ver solución]]

### P3 · ●● Cuatro reinas
Coloca 4 reinas en un tablero 4×4 con backtracking (una por fila, probando columnas de izquierda a derecha). Indica la primera solución que se encuentra y cuántas veces se retrocede.
[[Humano/Estudio/algoritmos/Soluciones/Algoritmos - 05 Búsqueda exhaustiva y backtracking - Soluciones#Solución P3|Ver solución]]

### P4 · ●● Suma de subconjuntos
Con `{3, 5, 6, 7}` y objetivo 15, dibuja el árbol de inclusión/exclusión con dos reglas de poda: (1) la suma parcial supera 15; (2) la suma parcial más todo lo que queda no alcanza 15. ¿Qué solución se encuentra?
[[Humano/Estudio/algoritmos/Soluciones/Algoritmos - 05 Búsqueda exhaustiva y backtracking - Soluciones#Solución P4|Ver solución]]

### P5 · ●●● Diseño
Escribe el esquema de backtracking para colorear un grafo con `m` colores. ¿Qué condición de factibilidad se comprueba en cada paso?
[[Humano/Estudio/algoritmos/Soluciones/Algoritmos - 05 Búsqueda exhaustiva y backtracking - Soluciones#Solución P5|Ver solución]]

## Fuentes originales

- [[Humano/Materias/Algoritmos/Teoria/9.1 Busqueda Exaustiva]]

## Retroalimentación

Crea un comentario con `./estudiar.sh comentar`. Los comentarios se conservan fuera de esta nota para no perderlos al regenerar.
