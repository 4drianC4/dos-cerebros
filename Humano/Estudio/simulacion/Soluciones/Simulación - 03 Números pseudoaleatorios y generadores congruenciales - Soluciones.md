---
origen: ia
estado: pendiente_revision_humana
perfil: estudio
materia: simulacion
tipo: soluciones
ejecucion: 20261126T135327-35a3f48e
fuentes: ["Humano/Materias/Simulación de sistemas/Tema 2.md"]
tags: [dos-cerebros, ia, soluciones, simulacion]
---
# Simulación de Sistemas · 03 Números pseudoaleatorios y generadores congruenciales · Soluciones

> [!warning] Propuesta de IA
> Pendiente de revisión humana. No sustituye las fuentes ni acredita dominio.

[[Humano/Estudio/simulacion/Simulación - Mapa de estudio|Mapa de estudio]] · [[Humano/Estudio/simulacion/Apuntes/Simulación - 03 Números pseudoaleatorios y generadores congruenciales|Apunte]] · [[Humano/Estudio/simulacion/Observaciones/Simulación - 03 Números pseudoaleatorios y generadores congruenciales - Observaciones|Observaciones]] · [[Humano/Estudio/simulacion/Practicas/Simulación - 03 Números pseudoaleatorios y generadores congruenciales - Práctica|Práctica]]

### Solución P1
a) `c = 5` y 16 primos entre sí ✓; 2 divide a `a − 1 = 2` ✓; 16 es múltiplo de 4 pero `a − 1 = 2` no ✗ → **no**.
b) ✓, ✓, `a − 1 = 4` múltiplo de 4 ✓ → **sí** (periodo 16).
c) `c = 4` y 64 comparten el factor 2 ✗ → **no**.

### Solución P2
`7 → 10 → 3 → 14 → 15 → 2 → 11 → 6 → 7`. Periodo **8** (la mitad de 16, como predice P1a).
`R = 10/16, 3/16, 14/16, 15/16 = 0,625; 0,1875; 0,875; 0,9375`.

### Solución P3
Semillas válidas (impares, no múltiplos de 5): **21 y 37**. 15 y 125 son múltiplos de 5; 40 es par.
Multiplicadores: 211 = 200 + 11 ✓; 197 = 200 − 3 ✓; 150 ✗; 413 = 400 + 13 ✓; 389 = 400 − 11 ✓.

### Solución P4
`a = 5 = 8·1 − 3` ✓, semilla impar ✓.
`7 → 35 mod 32 = 3 → 15 → 75 mod 32 = 11 → 55 mod 32 = 23 → 115 mod 32 = 19 → 95 mod 32 = 31 → 155 mod 32 = 27 → 135 mod 32 = 7`. Periodo **8 = 32/4** ✓.

## Fuentes originales

- [[Humano/Materias/Simulación de sistemas/Tema 2]]

## Retroalimentación

Crea un comentario con `./estudiar.sh comentar`. Los comentarios se conservan fuera de esta nota para no perderlos al regenerar.
