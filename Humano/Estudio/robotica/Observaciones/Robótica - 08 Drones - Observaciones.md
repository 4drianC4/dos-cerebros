---
origen: ia
estado: pendiente_revision_humana
perfil: estudio
materia: robotica
tipo: observaciones
ejecucion: 20261126T135326-5cd0c63b
fuentes: ["Humano/Materias/Robótica/DRONES.md"]
tags: [dos-cerebros, ia, observaciones, robotica]
---
# Robótica · 08 Drones · Observaciones

> [!warning] Propuesta de IA
> Pendiente de revisión humana. No sustituye las fuentes ni acredita dominio.

[[Humano/Estudio/robotica/Robótica - Mapa de estudio|Mapa de estudio]] · [[Humano/Estudio/robotica/Apuntes/Robótica - 08 Drones|Apunte]] · [[Humano/Estudio/robotica/Practicas/Robótica - 08 Drones - Práctica|Práctica]] · [[Humano/Estudio/robotica/Soluciones/Robótica - 08 Drones - Soluciones|Soluciones]]

## Ideas clave
- **Dron (UAV):** vehículo aéreo no tripulado, controlado a distancia o de forma autónoma. Tipos: **multirrotor**, **ala fija**, **híbrido VTOL** (despegue vertical y vuelo de avión).
- Partes: estructura, motores y hélices, variadores (ESC), controladora de vuelo, sensores (IMU, barómetro, GPS, magnetómetro), batería, radio y carga útil (cámara, sensores).
- En un cuadricóptero, dos hélices giran en sentido horario y dos antihorario; se controla variando la velocidad de cada motor: empuje total (altura), diferencias entre lados (alabeo y cabeceo) y entre pares que giran en sentidos opuestos (guiñada).
- Aplicaciones: fotografía, agricultura de precisión, inspección, cartografía, búsqueda y rescate, entregas.
- Regulación: registro, zonas restringidas, altura máxima y vuelo dentro de la línea de vista según la autoridad aeronáutica de cada país.

## Confusiones y errores frecuentes
- Creer que todas las hélices de un cuadricóptero giran en el mismo sentido (el dron giraría sin control).
- Pensar que el ala fija puede mantenerse inmóvil en el aire.
- Ignorar la regulación local antes de volar.

## Lo que el original deja flojo
La regulación la añadió el apunte; verifica la norma vigente de la autoridad aeronáutica boliviana antes de usarla.

## Conexiones
- Tema 06: IMU y GPS. Tema 07: control PID de actitud. Tema 11: drones militares.

## Autoevaluación rápida
1. ¿Cómo gira un cuadricóptero sobre su eje vertical?
2. ¿Qué ventaja tiene el ala fija frente al multirrotor?
3. ¿Qué mide la IMU?

## Fuentes originales

- [[Humano/Materias/Robótica/DRONES]]

## Retroalimentación

Crea un comentario con `./estudiar.sh comentar`. Los comentarios se conservan fuera de esta nota para no perderlos al regenerar.
