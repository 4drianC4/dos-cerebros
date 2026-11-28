---
origen: ia
estado: pendiente_revision_humana
perfil: estudio
materia: ia2
tipo: soluciones
ejecucion: 20261126T134832-e86a4d44
fuentes: ["Humano/Materias/Inteligencia Artificial 2/Inteligencia Artificial.md"]
tags: [dos-cerebros, ia, soluciones, ia2]
---
# Inteligencia Artificial 2 · 03 Redes neuronales y algoritmos genéticos · Soluciones

> [!warning] Propuesta de IA
> Pendiente de revisión humana. No sustituye las fuentes ni acredita dominio.

[[Humano/Estudio/ia2/IA 2 - Mapa de estudio|Mapa de estudio]] · [[Humano/Estudio/ia2/Apuntes/IA 2 - 03 Redes neuronales y algoritmos genéticos|Apunte]] · [[Humano/Estudio/ia2/Observaciones/IA 2 - 03 Redes neuronales y algoritmos genéticos - Observaciones|Observaciones]] · [[Humano/Estudio/ia2/Practicas/IA 2 - 03 Redes neuronales y algoritmos genéticos - Práctica|Práctica]]

### Solución P1
`z = 0,5·1 − 0,4·0 + 0,3·1 − 0,6 = 0,2`.
Escalón: `z > 0` → **1**. Sigmoide: `1 / (1 + e^{−0,2}) ≈` **0,55**.

### Solución P2

| x₁ x₂ | y | z | ŷ | Error | w₁, w₂, b después |
|---|---|---|---|---|---|
| 0 0 | 0 | 0 | 0 | 0 | 0, 0, 0 |
| 0 1 | 0 | 0 | 0 | 0 | 0, 0, 0 |
| 1 0 | 0 | 0 | 0 | 0 | 0, 0, 0 |
| 1 1 | 1 | 0 | 0 | 1 | 0,5, 0,5, 0,5 |
Tras la época, `(0,0)` da `z = 0,5 > 0` → error; el entrenamiento sigue. Converge (por ejemplo, a `w = (0,5, 0,5)`, `b = −0,5`) porque AND es linealmente separable.

### Solución P3
En el plano, los puntos XOR = 1 son (0,1) y (1,0), y los XOR = 0 son (0,0) y (1,1): ninguna recta los separa. Con una capa oculta, una neurona calcula OR y otra NAND; la salida hace AND de ambas: `XOR = AND(OR, NAND)`.

### Solución P4
Aptitudes: 169, 576, 64, 361 (suma 1170).
Probabilidades: **0,144; 0,492; 0,055; 0,309**.

### Solución P5
13 = `01101`, 24 = `11000`. Cruce en el punto 2: hijo 1 = `01` + `000` = `01000` (8); hijo 2 = `11` + `101` = `11101` (29).
Mutación del último bit del hijo 1: `01001` (9).
Aptitudes: 81 y 841. El hijo 2 (29² = 841) mejora a ambos padres; el hijo 1 empeora. Así funciona la búsqueda: la selección conserva a los mejores.

## Fuentes originales

- [[Humano/Materias/Inteligencia Artificial 2/Inteligencia Artificial]]

## Retroalimentación

Crea un comentario con `./estudiar.sh comentar`. Los comentarios se conservan fuera de esta nota para no perderlos al regenerar.
