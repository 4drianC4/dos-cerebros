---
origen: ia
estado: pendiente_revision_humana
perfil: estudio
materia: robotica
tipo: soluciones
ejecucion: 20261126T135326-5cd0c63b
fuentes: ["Humano/Materias/Robótica/Capítulo 2.md"]
tags: [dos-cerebros, ia, soluciones, robotica]
---
# Robótica · 06 Sensores · Soluciones

> [!warning] Propuesta de IA
> Pendiente de revisión humana. No sustituye las fuentes ni acredita dominio.

[[Humano/Estudio/robotica/Robótica - Mapa de estudio|Mapa de estudio]] · [[Humano/Estudio/robotica/Apuntes/Robótica - 06 Sensores|Apunte]] · [[Humano/Estudio/robotica/Observaciones/Robótica - 06 Sensores - Observaciones|Observaciones]] · [[Humano/Estudio/robotica/Practicas/Robótica - 06 Sensores - Práctica|Práctica]]

### Solución P1
Internos: encoder, tacómetro, IMU, potenciómetro. Externos: LIDAR, cámara, sensor inductivo. El sensor de fuerza en la muñeca suele considerarse **externo** (mide la interacción con el entorno).

### Solución P2
`360° / 1024 ≈ 0,352°`. Con cuadratura: `360° / 4096 ≈ 0,088°`. En la articulación (el motor da 50 vueltas por vuelta de articulación): `0,088° / 50 ≈ 0,0018°`.

### Solución P3
`d = v · t / 2 = 343 · 0,0058 / 2 ≈ ` **0,99 m**.

### Solución P4
LIDAR (mapa y detección de obstáculos en 360°); sensores ultrasónicos o de seguridad en la base (personas cerca, redundancia); encoders en las ruedas e IMU (odometría: cuánto avanzó y giró); cámara para leer etiquetas o códigos de estanterías.

## Fuentes originales

- [[Humano/Materias/Robótica/Capítulo 2]]

## Retroalimentación

Crea un comentario con `./estudiar.sh comentar`. Los comentarios se conservan fuera de esta nota para no perderlos al regenerar.
