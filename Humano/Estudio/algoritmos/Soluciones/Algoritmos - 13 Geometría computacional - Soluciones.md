---
origen: ia
estado: pendiente_revision_humana
perfil: estudio
materia: algoritmos
tipo: soluciones
ejecucion: 20261126T133726-e8e45184
fuentes: ["Humano/Materias/Algoritmos/Teoria/11.1 Geometría computacional.md", "Humano/Materias/Algoritmos/Practica para parciales/Practica tercer parcial/7. Geometría Computacional Fundamentos, Algoritmos y Aplicaciones.md", "Humano/Materias/Algoritmos/Practica para parciales/Practica tercer parcial/8. Guía de Estudio Geometría Computacional.md"]
tags: [dos-cerebros, ia, soluciones, algoritmos]
---
# Algoritmos Avanzados · 13 Geometría computacional · Soluciones

> [!warning] Propuesta de IA
> Pendiente de revisión humana. No sustituye las fuentes ni acredita dominio.

[[Humano/Estudio/algoritmos/Algoritmos - Mapa de estudio|Mapa de estudio]] · [[Humano/Estudio/algoritmos/Apuntes/Algoritmos - 13 Geometría computacional|Apunte]] · [[Humano/Estudio/algoritmos/Observaciones/Algoritmos - 13 Geometría computacional - Observaciones|Observaciones]] · [[Humano/Estudio/algoritmos/Practicas/Algoritmos - 13 Geometría computacional - Práctica|Práctica]]

### Solución P1
`orient = (qₓ−pₓ)(r_y−p_y) − (q_y−p_y)(rₓ−pₓ)`.
- `r = (2,3)`: `4·3 − 0·2 = 12 > 0` → giro a la **izquierda** (r está por encima de pq).
- `r' = (2,−1)`: `4·(−1) − 0 = −4 < 0` → giro a la **derecha**.

### Solución P2
- Primer par: para el segmento AB = (0,0)–(4,4), los puntos (0,4) y (4,0) dan orientaciones 16 y −16 (signos opuestos); y viceversa. **Se cortan** en (2,2).
- Segundo par: respecto de (0,0)–(1,1), los puntos (2,2) (colineal, 0) y (3,0) (negativo). (2,2) está en la recta pero **fuera** del segmento [0,1]; además los extremos (0,0) y (1,1) quedan del mismo lado de (2,2)–(3,0). **No se cortan.**

### Solución P3
a) Σ = (0·0 − 4·0) + (4·3 − 4·0) + (4·3 − 0·3) + (0·0 − 0·3) = 0 + 12 + 12 + 0 = 24 → **A = 12**.
b) Σ = 0 + (4·3 − 0·0) + 0 = 12 → **A = 6**.

### Solución P4
Pivote: el más bajo (y, luego x) → (0,0). Ordenando por ángulo: (4,0), (2,1), (3,2), (4,4), (2,2), (1,3), (0,4).
Pila: (0,0), (4,0); (2,1) giro izq.; (3,2): (4,0)-(2,1)-(3,2) giro der. → saca (2,1); (4,0)-(3,2)… al llegar (4,4), (3,2) queda a la derecha → se saca; (2,2) y (1,3) se descartan del mismo modo al llegar (0,4).
Envolvente: **(0,0), (4,0), (4,4), (0,4)**.

### Solución P5
Domina el **ordenamiento por ángulo**, `O(n log n)`; el barrido con pila es `O(n)`. Si la envolvente tiene `h` vértices pocos, Jarvis march (`O(nh)`) puede ser mejor.

## Fuentes originales

- [[Humano/Materias/Algoritmos/Teoria/11.1 Geometría computacional]]
- [[Humano/Materias/Algoritmos/Practica para parciales/Practica tercer parcial/7. Geometría Computacional Fundamentos, Algoritmos y Aplicaciones]]
- [[Humano/Materias/Algoritmos/Practica para parciales/Practica tercer parcial/8. Guía de Estudio Geometría Computacional]]

## Retroalimentación

Crea un comentario con `./estudiar.sh comentar`. Los comentarios se conservan fuera de esta nota para no perderlos al regenerar.
