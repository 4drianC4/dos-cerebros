---
origen: ia
estado: pendiente_revision_humana
perfil: estudio
materia: simulacion
tipo: observaciones
ejecucion: 20261126T135327-35a3f48e
fuentes: ["Humano/Materias/Simulación de sistemas/Tema 3.md"]
tags: [dos-cerebros, ia, observaciones, simulacion]
---
# Simulación de Sistemas · 04 Pruebas estadísticas de números aleatorios · Observaciones

> [!warning] Propuesta de IA
> Pendiente de revisión humana. No sustituye las fuentes ni acredita dominio.

[[Humano/Estudio/simulacion/Simulación - Mapa de estudio|Mapa de estudio]] · [[Humano/Estudio/simulacion/Apuntes/Simulación - 04 Pruebas estadísticas de números aleatorios|Apunte]] · [[Humano/Estudio/simulacion/Practicas/Simulación - 04 Pruebas estadísticas de números aleatorios - Práctica|Práctica]] · [[Humano/Estudio/simulacion/Soluciones/Simulación - 04 Pruebas estadísticas de números aleatorios - Soluciones|Soluciones]]

## Ideas clave
- Se prueba que los números generados sean **uniformes** en [0, 1) e **independientes**.
- Toda prueba: hipótesis `H₀` (los números son uniformes / independientes), estadístico calculado, valor crítico de tablas con nivel `α`, decisión (no rechazar o rechazar).
- **Promedios:** `Z₀ = (x̄ − 0,5)·√n / √(1/12)`; no se rechaza si `|Z₀| < z_{α/2}`.
- **Frecuencias (χ²):** `k` intervalos, `FE = n/k`, `χ²₀ = Σ (FO − FE)²/FE`; comparar con `χ²(α, k − 1)`.
- **Series:** pares consecutivos `(Rᵢ, Rᵢ₊₁)` en una cuadrícula `k × k`; χ² con `k² − 1` grados de libertad.
- **Corridas arriba y abajo:** contar rachas de subidas y bajadas; `μ = (2n − 1)/3`, `σ² = (16n − 29)/90`, `Z = (C − μ)/σ`.

## Confusiones y errores frecuentes
- Decir «se acepta H₀»: lo correcto es «no se rechaza».
- Usar `k` en lugar de `k − 1` grados de libertad.
- Pensar que pasar la prueba de frecuencias garantiza independencia (son propiedades distintas).

## Lo que el original deja flojo
El esquema general y las pruebas de promedios y corridas los añadió el apunte. La práctica incluye un cálculo de cada prueba.

## Conexiones
- Tema 03: los generadores que se prueban. Tema 02: validación del modelo.

## Autoevaluación rápida
1. ¿Qué propiedades se prueban?
2. ¿Cuántos grados de libertad tiene la prueba χ² con 10 intervalos?
3. ¿Qué mide la prueba de corridas?

## Fuentes originales

- [[Humano/Materias/Simulación de sistemas/Tema 3]]

## Retroalimentación

Crea un comentario con `./estudiar.sh comentar`. Los comentarios se conservan fuera de esta nota para no perderlos al regenerar.
