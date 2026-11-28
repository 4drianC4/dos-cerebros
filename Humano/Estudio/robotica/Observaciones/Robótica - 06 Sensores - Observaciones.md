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
# Robótica · 06 Sensores · Observaciones

> [!warning] Propuesta de IA
> Pendiente de revisión humana. No sustituye las fuentes ni acredita dominio.

[[Humano/Estudio/robotica/Robótica - Mapa de estudio|Mapa de estudio]] · [[Humano/Estudio/robotica/Apuntes/Robótica - 06 Sensores|Apunte]] · [[Humano/Estudio/robotica/Practicas/Robótica - 06 Sensores - Práctica|Práctica]] · [[Humano/Estudio/robotica/Soluciones/Robótica - 06 Sensores - Soluciones|Soluciones]]

## Ideas clave
- Los sensores dan al robot información de su **propio estado** (internos) y del **entorno** (externos).
- Características: **rango**, **resolución** (cambio mínimo detectable), **precisión**, **exactitud**, sensibilidad, tiempo de respuesta, linealidad.
- **Internos:** posición (encoders incrementales y absolutos, potenciómetros, resolvers), velocidad (tacómetros, derivada del encoder), aceleración (IMU).
- **Externos:** proximidad y presencia (inductivos, capacitivos, ópticos), distancia (ultrasonido, infrarrojo, LIDAR), fuerza y par, táctiles, **visión**.
- Visión artificial: adquisición → preprocesamiento → segmentación → extracción de características → reconocimiento.

## Confusiones y errores frecuentes
- Confundir resolución con precisión.
- Olvidar que el ultrasonido mide ida y vuelta (hay que dividir entre 2).
- Pensar que un encoder incremental conoce la posición absoluta al encender (necesita referencia).

## Lo que el original deja flojo
La visión artificial la añadió el apunte. La práctica incluye cálculos de encoder y ultrasonido.

## Conexiones
- Tema 07: los sensores cierran el lazo de control. Tema 08: IMU y GPS en drones.
- IA 2, tema 06: visión con deep learning.

## Autoevaluación rápida
1. ¿Qué diferencia hay entre un encoder incremental y uno absoluto?
2. ¿Qué sensor usarías para detectar una pieza metálica a 5 mm?
3. ¿Qué es la resolución?

## Fuentes originales

- [[Humano/Materias/Robótica/Capítulo 2]]

## Retroalimentación

Crea un comentario con `./estudiar.sh comentar`. Los comentarios se conservan fuera de esta nota para no perderlos al regenerar.
