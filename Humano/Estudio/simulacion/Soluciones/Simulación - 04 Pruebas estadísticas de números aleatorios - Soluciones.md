---
origen: ia
estado: pendiente_revision_humana
perfil: estudio
materia: simulacion
tipo: soluciones
ejecucion: 20261126T135327-35a3f48e
fuentes: ["Humano/Materias/Simulación de sistemas/Tema 3.md"]
tags: [dos-cerebros, ia, soluciones, simulacion]
---
# Simulación de Sistemas · 04 Pruebas estadísticas de números aleatorios · Soluciones

> [!warning] Propuesta de IA
> Pendiente de revisión humana. No sustituye las fuentes ni acredita dominio.

[[Humano/Estudio/simulacion/Simulación - Mapa de estudio|Mapa de estudio]] · [[Humano/Estudio/simulacion/Apuntes/Simulación - 04 Pruebas estadísticas de números aleatorios|Apunte]] · [[Humano/Estudio/simulacion/Observaciones/Simulación - 04 Pruebas estadísticas de números aleatorios - Observaciones|Observaciones]] · [[Humano/Estudio/simulacion/Practicas/Simulación - 04 Pruebas estadísticas de números aleatorios - Práctica|Práctica]]

### Solución P1
`Z₀ = (0,45 − 0,5)·√50 / 0,2887 = −0,05 · 7,071 / 0,2887 ≈ −1,22`. `|−1,22| < 1,96` → **no se rechaza** que la media sea 0,5.

### Solución P2
`FE = 10`. `χ²₀ = (4 + 4 + 16 + 9 + 1)/10 = 3,4 < 9,488` → **no se rechaza** la uniformidad.

### Solución P3
Signos (sube +, baja −): + + + − + − + − − → corridas: (+++) (−) (+) (−) (+) (−−) = **C = 6**.
`μ = 19/3 ≈ 6,33`; `σ² = (160 − 29)/90 ≈ 1,456`, `σ ≈ 1,207`; `Z = (6 − 6,33)/1,207 ≈ −0,28`. `|Z| < 1,96` → **no se rechaza** la independencia.

### Solución P4
No es aceptable: los números son uniformes pero **no independientes** (crecen siempre). La detectaría la prueba de **corridas** (una sola corrida ascendente) o la de series.

## Fuentes originales

- [[Humano/Materias/Simulación de sistemas/Tema 3]]

## Retroalimentación

Crea un comentario con `./estudiar.sh comentar`. Los comentarios se conservan fuera de esta nota para no perderlos al regenerar.
