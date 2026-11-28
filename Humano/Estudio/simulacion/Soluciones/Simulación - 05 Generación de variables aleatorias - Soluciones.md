---
origen: ia
estado: pendiente_revision_humana
perfil: estudio
materia: simulacion
tipo: soluciones
ejecucion: 20261126T135327-35a3f48e
fuentes: ["Humano/Materias/Simulación de sistemas/Segundo Parcial Modulo 1 Generación de variables aleatorias.md"]
tags: [dos-cerebros, ia, soluciones, simulacion]
---
# Simulación de Sistemas · 05 Generación de variables aleatorias · Soluciones

> [!warning] Propuesta de IA
> Pendiente de revisión humana. No sustituye las fuentes ni acredita dominio.

[[Humano/Estudio/simulacion/Simulación - Mapa de estudio|Mapa de estudio]] · [[Humano/Estudio/simulacion/Apuntes/Simulación - 05 Generación de variables aleatorias|Apunte]] · [[Humano/Estudio/simulacion/Observaciones/Simulación - 05 Generación de variables aleatorias - Observaciones|Observaciones]] · [[Humano/Estudio/simulacion/Practicas/Simulación - 05 Generación de variables aleatorias - Práctica|Práctica]]

### Solución P1
a) `5 + 10 · 0,42 = ` **9,2**. b) `−ln(0,58)/2 = 0,5447/2 ≈ ` **0,272**.

### Solución P2
Acumuladas: 0 → 0,2; 1 → 0,7; 2 → 1,0.
`R = 0,15` → **0**; `R = 0,65` → **1**; `R = 0,93` → **2**.

### Solución P3
Se acepta `x = R₁` si `R₂ ≤ f(R₁)/M = R₁`.
(0,6; 0,4): 0,4 ≤ 0,6 → **acepta** x = 0,6. (0,3; 0,5): 0,5 > 0,3 → **rechaza**. (0,9; 0,85): 0,85 ≤ 0,9 → **acepta** x = 0,9.
Proporción aceptada en promedio: `1/M = ` **50 %**.

### Solución P4
Con `R₁`: si `R₁ < 0,7`, componente de media 2; si no, de media 10. Luego `X = −media · ln(1 − R₂)`.
`R₁ = 0,8` → media 10; `X = −10 · ln(0,5) ≈ ` **6,93 min**.

## Fuentes originales

- [[Humano/Materias/Simulación de sistemas/Segundo Parcial Modulo 1 Generación de variables aleatorias]]

## Retroalimentación

Crea un comentario con `./estudiar.sh comentar`. Los comentarios se conservan fuera de esta nota para no perderlos al regenerar.
