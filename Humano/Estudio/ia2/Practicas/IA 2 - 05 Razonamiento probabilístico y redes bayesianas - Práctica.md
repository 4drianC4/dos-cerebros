---
origen: ia
estado: pendiente_revision_humana
perfil: estudio
materia: ia2
tipo: practica
ejecucion: 20261126T134832-e86a4d44
fuentes: ["Humano/Materias/Inteligencia Artificial 2/Inteligencia Artificial.md"]
tags: [dos-cerebros, ia, practica, ia2]
---
# Inteligencia Artificial 2 · 05 Razonamiento probabilístico y redes bayesianas · Práctica

> [!warning] Propuesta de IA
> Pendiente de revisión humana. No sustituye las fuentes ni acredita dominio.

[[Humano/Estudio/ia2/IA 2 - Mapa de estudio|Mapa de estudio]] · [[Humano/Estudio/ia2/Apuntes/IA 2 - 05 Razonamiento probabilístico y redes bayesianas|Apunte]] · [[Humano/Estudio/ia2/Observaciones/IA 2 - 05 Razonamiento probabilístico y redes bayesianas - Observaciones|Observaciones]] · [[Humano/Estudio/ia2/Soluciones/IA 2 - 05 Razonamiento probabilístico y redes bayesianas - Soluciones|Soluciones]]

Resuelve sin mirar el apunte. Niveles: ● recordar · ●● aplicar · ●●● analizar.

### P1 · ●● Bayes
Una enfermedad afecta al 1 % de la población. Una prueba tiene sensibilidad 99 % (`P(+|E)`) y tasa de falsos positivos 5 % (`P(+|¬E)`). Si alguien da positivo, ¿qué probabilidad tiene de estar enfermo?
[[Humano/Estudio/ia2/Soluciones/IA 2 - 05 Razonamiento probabilístico y redes bayesianas - Soluciones#Solución P1|Ver solución]]

### P2 · ●● Probabilidad total
Una fábrica tiene tres máquinas que producen el 50 %, 30 % y 20 % de las piezas, con tasas de defectos 2 %, 3 % y 5 %. ¿Qué porcentaje de piezas es defectuoso? Si una pieza es defectuosa, ¿qué probabilidad hay de que venga de la tercera máquina?
[[Humano/Estudio/ia2/Soluciones/IA 2 - 05 Razonamiento probabilístico y redes bayesianas - Soluciones#Solución P2|Ver solución]]

### P3 · ●●● Red de la alarma
Red: Robo (B) y Terremoto (E) → Alarma (A) → Juan llama (J) y María llama (M). `P(B) = 0,001`, `P(E) = 0,002`, `P(A | ¬B, ¬E) = 0,001`, `P(J | A) = 0,90`, `P(M | A) = 0,70`. Calcula `P(J, M, A, ¬B, ¬E)`.
[[Humano/Estudio/ia2/Soluciones/IA 2 - 05 Razonamiento probabilístico y redes bayesianas - Soluciones#Solución P3|Ver solución]]

### P4 · ●● Independencia
En la red de P3: (a) ¿B y E son independientes si no se observa nada? (b) ¿Y si se observa A? (c) ¿J y M son independientes dado A?
[[Humano/Estudio/ia2/Soluciones/IA 2 - 05 Razonamiento probabilístico y redes bayesianas - Soluciones#Solución P4|Ver solución]]

## Fuentes originales

- [[Humano/Materias/Inteligencia Artificial 2/Inteligencia Artificial]]

## Retroalimentación

Crea un comentario con `./estudiar.sh comentar`. Los comentarios se conservan fuera de esta nota para no perderlos al regenerar.
