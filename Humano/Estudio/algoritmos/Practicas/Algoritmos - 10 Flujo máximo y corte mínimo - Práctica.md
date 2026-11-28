---
origen: ia
estado: pendiente_revision_humana
perfil: estudio
materia: algoritmos
tipo: practica
ejecucion: 20261126T133726-e8e45184
fuentes: ["Humano/Materias/Algoritmos/Practica para parciales/Practica tercer parcial/3. Optimización Estratégica de Capacidades mediante el Teorema Max-Flujo Min-Cut.md", "Humano/Materias/Algoritmos/Practica para parciales/Practica tercer parcial/4. Flujos Máximos y el Método de Ford-Fulkerson en Redes de Transporte.md"]
tags: [dos-cerebros, ia, practica, algoritmos]
---
# Algoritmos Avanzados · 10 Flujo máximo y corte mínimo · Práctica

> [!warning] Propuesta de IA
> Pendiente de revisión humana. No sustituye las fuentes ni acredita dominio.

[[Humano/Estudio/algoritmos/Algoritmos - Mapa de estudio|Mapa de estudio]] · [[Humano/Estudio/algoritmos/Apuntes/Algoritmos - 10 Flujo máximo y corte mínimo|Apunte]] · [[Humano/Estudio/algoritmos/Observaciones/Algoritmos - 10 Flujo máximo y corte mínimo - Observaciones|Observaciones]] · [[Humano/Estudio/algoritmos/Soluciones/Algoritmos - 10 Flujo máximo y corte mínimo - Soluciones|Soluciones]]

Resuelve sin mirar el apunte. Niveles: ● recordar · ●● aplicar · ●●● analizar.

### P1 · ● Definiciones
Define red de flujo, flujo factible, red residual y corte.
[[Humano/Estudio/algoritmos/Soluciones/Algoritmos - 10 Flujo máximo y corte mínimo - Soluciones#Solución P1|Ver solución]]

### P2 · ●● Ford-Fulkerson
Red: s→a 10, s→b 5, a→b 15, a→t 5, b→t 10. Calcula el flujo máximo indicando cada camino de aumento.
[[Humano/Estudio/algoritmos/Soluciones/Algoritmos - 10 Flujo máximo y corte mínimo - Soluciones#Solución P2|Ver solución]]

### P3 · ●● Corte mínimo
En la red de P2, encuentra un corte mínimo y verifica el teorema.
[[Humano/Estudio/algoritmos/Soluciones/Algoritmos - 10 Flujo máximo y corte mínimo - Soluciones#Solución P3|Ver solución]]

### P4 · ●● Red residual
Si en la red de P2 se envían primero 10 unidades por s→a→b→t, dibuja la red residual. ¿Qué camino de aumento queda y qué papel cumple el arco de retroceso?
[[Humano/Estudio/algoritmos/Soluciones/Algoritmos - 10 Flujo máximo y corte mínimo - Soluciones#Solución P4|Ver solución]]

### P5 · ●●● Emparejamiento
Trabajadores {1, 2, 3}, tareas {x, y, z}. 1 puede x o y; 2 solo x; 3 puede y o z. Modela como flujo máximo y da el emparejamiento máximo.
[[Humano/Estudio/algoritmos/Soluciones/Algoritmos - 10 Flujo máximo y corte mínimo - Soluciones#Solución P5|Ver solución]]

## Fuentes originales

- [[Humano/Materias/Algoritmos/Practica para parciales/Practica tercer parcial/3. Optimización Estratégica de Capacidades mediante el Teorema Max-Flujo Min-Cut]]
- [[Humano/Materias/Algoritmos/Practica para parciales/Practica tercer parcial/4. Flujos Máximos y el Método de Ford-Fulkerson en Redes de Transporte]]

## Retroalimentación

Crea un comentario con `./estudiar.sh comentar`. Los comentarios se conservan fuera de esta nota para no perderlos al regenerar.
