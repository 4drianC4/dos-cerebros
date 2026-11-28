---
origen: ia
estado: pendiente_revision_humana
perfil: estudio
materia: robotica
tipo: observaciones
ejecucion: 20261126T135326-5cd0c63b
fuentes: ["Humano/Materias/Robótica/Capítulo 2.md"]
tags: [dos-cerebros, ia, observaciones, robotica]
---
# Robótica · 05 Transmisiones, reductores y actuadores · Observaciones

> [!warning] Propuesta de IA
> Pendiente de revisión humana. No sustituye las fuentes ni acredita dominio.

[[Humano/Estudio/robotica/Robótica - Mapa de estudio|Mapa de estudio]] · [[Humano/Estudio/robotica/Apuntes/Robótica - 05 Transmisiones, reductores y actuadores|Apunte]] · [[Humano/Estudio/robotica/Practicas/Robótica - 05 Transmisiones, reductores y actuadores - Práctica|Práctica]] · [[Humano/Estudio/robotica/Soluciones/Robótica - 05 Transmisiones, reductores y actuadores - Soluciones|Soluciones]]

## Ideas clave
- **Transmisiones:** llevan el movimiento del actuador a la articulación (engranajes, correas, cadenas, husillos, cables). Permiten alejar el motor de la articulación y reducir la inercia del brazo.
- **Reductores:** bajan la velocidad y multiplican el par. Con relación `i:1`, `ω_salida = ω_motor / i` y `τ_salida ≈ τ_motor · i · η` (η = rendimiento). En robótica se usan reductores con poca holgura (armónicos, cicloidales).
- **Actuadores:** **neumáticos** (aire comprimido, 5–10 bar; baratos, rápidos, poco precisos en posición), **hidráulicos** (aceite; gran fuerza; costosos, fugas) y **eléctricos** (motores de corriente continua, paso a paso, servomotores de alterna; precisos y limpios, los más usados).

## Confusiones y errores frecuentes
- Pensar que un reductor «gana» potencia: la potencia se conserva (menos las pérdidas); se cambia velocidad por par.
- Elegir neumática para posicionamiento continuo preciso.
- Olvidar la holgura (juego) de los engranajes, que reduce la precisión.

## Lo que el original deja flojo
La comparación rápida la añadió el apunte. La práctica incluye cálculos de reductores.

## Conexiones
- Tema 04: cada GDL necesita su actuador. Tema 07: control del motor.

## Autoevaluación rápida
1. ¿Qué hace un reductor con la velocidad y el par?
2. ¿Qué actuador elegirías para levantar cargas muy pesadas?
3. ¿Por qué los robots usan reductores armónicos?

## Fuentes originales

- [[Humano/Materias/Robótica/Capítulo 2]]

## Retroalimentación

Crea un comentario con `./estudiar.sh comentar`. Los comentarios se conservan fuera de esta nota para no perderlos al regenerar.
