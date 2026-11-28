---
origen: ia
estado: pendiente_revision_humana
perfil: estudio
materia: simulacion
tipo: practica
ejecucion: 20261126T135327-35a3f48e
fuentes: ["Humano/Materias/Simulación de sistemas/Segundo Parcial Modulo 1 Generación de variables aleatorias.md"]
tags: [dos-cerebros, ia, practica, simulacion]
---
# Simulación de Sistemas · 05 Generación de variables aleatorias · Práctica

> [!warning] Propuesta de IA
> Pendiente de revisión humana. No sustituye las fuentes ni acredita dominio.

[[Humano/Estudio/simulacion/Simulación - Mapa de estudio|Mapa de estudio]] · [[Humano/Estudio/simulacion/Apuntes/Simulación - 05 Generación de variables aleatorias|Apunte]] · [[Humano/Estudio/simulacion/Observaciones/Simulación - 05 Generación de variables aleatorias - Observaciones|Observaciones]] · [[Humano/Estudio/simulacion/Soluciones/Simulación - 05 Generación de variables aleatorias - Soluciones|Soluciones]]

Resuelve sin mirar el apunte. Niveles: ● recordar · ●● aplicar · ●●● analizar.

### P1 · ●● Uniforme y exponencial
Con `R = 0,42` genera: (a) una uniforme en [5, 15]; (b) una exponencial con `λ = 2` usando `X = −ln(1 − R)/λ`.
[[Humano/Estudio/simulacion/Soluciones/Simulación - 05 Generación de variables aleatorias - Soluciones#Solución P1|Ver solución]]

### P2 · ●● Discreta
La demanda diaria es 0 (p = 0,2), 1 (p = 0,5) o 2 (p = 0,3). Genera la demanda para `R = 0,15; 0,65; 0,93`.
[[Humano/Estudio/simulacion/Soluciones/Simulación - 05 Generación de variables aleatorias - Soluciones#Solución P2|Ver solución]]

### P3 · ●●● Rechazo
Para `f(x) = 2x` en [0, 1], usa como candidata la uniforme y `M = 2`. Decide si se aceptan los pares `(R₁, R₂)`: (0,6; 0,4), (0,3; 0,5), (0,9; 0,85). ¿Qué proporción de candidatos se acepta en promedio?
[[Humano/Estudio/simulacion/Soluciones/Simulación - 05 Generación de variables aleatorias - Soluciones#Solución P3|Ver solución]]

### P4 · ●● Composición
Los tiempos de servicio son exponenciales de media 2 min con probabilidad 0,7 y de media 10 min con probabilidad 0,3. Describe cómo generar un tiempo y genera uno con `R₁ = 0,8` (elige la componente) y `R₂ = 0,5`.
[[Humano/Estudio/simulacion/Soluciones/Simulación - 05 Generación de variables aleatorias - Soluciones#Solución P4|Ver solución]]

## Fuentes originales

- [[Humano/Materias/Simulación de sistemas/Segundo Parcial Modulo 1 Generación de variables aleatorias]]

## Retroalimentación

Crea un comentario con `./estudiar.sh comentar`. Los comentarios se conservan fuera de esta nota para no perderlos al regenerar.
