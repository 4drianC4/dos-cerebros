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
# Robótica · 07 Elementos terminales y control · Observaciones

> [!warning] Propuesta de IA
> Pendiente de revisión humana. No sustituye las fuentes ni acredita dominio.

[[Humano/Estudio/robotica/Robótica - Mapa de estudio|Mapa de estudio]] · [[Humano/Estudio/robotica/Apuntes/Robótica - 07 Elementos terminales y control|Apunte]] · [[Humano/Estudio/robotica/Practicas/Robótica - 07 Elementos terminales y control - Práctica|Práctica]] · [[Humano/Estudio/robotica/Soluciones/Robótica - 07 Elementos terminales y control - Soluciones|Soluciones]]

## Ideas clave
- **Elemento terminal (efector final):** pinzas (mecánicas de dos o tres dedos, de vacío/ventosas, magnéticas, adaptativas o blandas) o herramientas (soldadura, pintura, atornillado).
- **Sistema de control:** compara la referencia con la medida del sensor y ajusta el actuador (lazo cerrado).
- **PID:** `u = Kp·e + Ki·∫e + Kd·de/dt`. P reacciona al error actual, I elimina el error en régimen permanente, D anticipa y amortigua.
- Niveles de control: tareas (qué hacer), trayectorias (cómo moverse), servocontrol de cada articulación.
- **Seguridad:** vallas, cortinas de luz, paradas de emergencia, zonas de trabajo; cobots con limitación de fuerza (ISO 10218, ISO/TS 15066).

## Confusiones y errores frecuentes
- Subir Kp para eliminar el error en régimen permanente (lo reduce, pero produce oscilación; para eliminarlo hace falta I).
- Elegir una ventosa para piezas porosas.
- Pensar que un cobot no necesita análisis de riesgos.

## Lo que el original deja flojo
Todo el control y la seguridad lo añadió el apunte. Practica el efecto de cada término del PID.

## Conexiones
- Tema 06: sensores del lazo. Tema 05: actuadores. Tema 08: control de vuelo de drones.

## Autoevaluación rápida
1. ¿Qué hace el término integral?
2. ¿Qué pinza usarías para láminas de vidrio?
3. ¿Qué normas regulan la seguridad de robots industriales y cobots?

## Fuentes originales

- [[Humano/Materias/Robótica/Capítulo 2]]

## Retroalimentación

Crea un comentario con `./estudiar.sh comentar`. Los comentarios se conservan fuera de esta nota para no perderlos al regenerar.
