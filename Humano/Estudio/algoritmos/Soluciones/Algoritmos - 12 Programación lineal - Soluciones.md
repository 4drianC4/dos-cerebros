---
origen: ia
estado: pendiente_revision_humana
perfil: estudio
materia: algoritmos
tipo: soluciones
ejecucion: 20261126T133726-e8e45184
fuentes: ["Humano/Materias/Algoritmos/Practica para parciales/Practica tercer parcial/5. Informe de Briefing Fundamentos y Aplicación de la Programación Lineal.md", "Humano/Materias/Algoritmos/Practica para parciales/Practica tercer parcial/6. Guía de Estudio Fundamentos de la Programación Lineal.md"]
tags: [dos-cerebros, ia, soluciones, algoritmos]
---
# Algoritmos Avanzados · 12 Programación lineal · Soluciones

> [!warning] Propuesta de IA
> Pendiente de revisión humana. No sustituye las fuentes ni acredita dominio.

[[Humano/Estudio/algoritmos/Algoritmos - Mapa de estudio|Mapa de estudio]] · [[Humano/Estudio/algoritmos/Apuntes/Algoritmos - 12 Programación lineal|Apunte]] · [[Humano/Estudio/algoritmos/Observaciones/Algoritmos - 12 Programación lineal - Observaciones|Observaciones]] · [[Humano/Estudio/algoritmos/Practicas/Algoritmos - 12 Programación lineal - Práctica|Práctica]]

### Solución P1
Variables de decisión, función objetivo lineal, restricciones lineales y no negatividad. La región factible es **convexa**; una función lineal alcanza su óptimo (si existe) en un vértice.

### Solución P2
Vértices: (0,0), (4,0), (4,3), (2,6), (0,6).
`z`: 0, 12, 27, **36**, 30. Óptimo **z = 36 en (2, 6)**.
(2,6) sale de cortar `2y = 12` con `3x + 2y = 18`.

### Solución P3
`x` = mesas, `y` = sillas. Max `z = 70x + 50y` s.a. `4x + 3y ≤ 240`, `2x + y ≤ 100`, `x, y ≥ 0`.
Vértices: (0,0), (50,0), (30,40), (0,80). `z`: 0, 3500, **4100**, 4000.
Óptimo: **30 mesas y 40 sillas, ganancia 4100**. (30,40) resuelve `4x + 3y = 240` y `2x + y = 100`.

### Solución P4
a) `x + y ≤ 2`, `x + y ≥ 5`, `x, y ≥ 0`.
b) Max `z = x + y` con `x − y ≤ 1`, `x, y ≥ 0` (crece sin límite por `y`).
c) Max `z = 2x + 2y` con `x + y ≤ 4`, `x, y ≥ 0`: todo el segmento de (4,0) a (0,4) da 8.

### Solución P5
Max `z = 3x + 5y` s.a. `x + s₁ = 4`, `2y + s₂ = 12`, `3x + 2y + s₃ = 18`, todas las variables ≥ 0.
Solución básica inicial: `x = y = 0`, `s₁ = 4, s₂ = 12, s₃ = 18`, `z = 0` (el origen).

## Fuentes originales

- [[Humano/Materias/Algoritmos/Practica para parciales/Practica tercer parcial/5. Informe de Briefing Fundamentos y Aplicación de la Programación Lineal]]
- [[Humano/Materias/Algoritmos/Practica para parciales/Practica tercer parcial/6. Guía de Estudio Fundamentos de la Programación Lineal]]

## Retroalimentación

Crea un comentario con `./estudiar.sh comentar`. Los comentarios se conservan fuera de esta nota para no perderlos al regenerar.
