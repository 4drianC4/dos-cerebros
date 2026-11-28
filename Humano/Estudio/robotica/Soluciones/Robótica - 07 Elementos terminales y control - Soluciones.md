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
# Robótica · 07 Elementos terminales y control · Soluciones

> [!warning] Propuesta de IA
> Pendiente de revisión humana. No sustituye las fuentes ni acredita dominio.

[[Humano/Estudio/robotica/Robótica - Mapa de estudio|Mapa de estudio]] · [[Humano/Estudio/robotica/Apuntes/Robótica - 07 Elementos terminales y control|Apunte]] · [[Humano/Estudio/robotica/Observaciones/Robótica - 07 Elementos terminales y control - Observaciones|Observaciones]] · [[Humano/Estudio/robotica/Practicas/Robótica - 07 Elementos terminales y control - Práctica|Práctica]]

### Solución P1
a) ventosas de vacío · b) pinza magnética (o vacío) · c) pinza blanda o adaptativa · d) ventosas o pinza de horquilla · e) pinza mecánica de tres dedos o de mordazas en V.

### Solución P2

| Aumentar | Tiempo de subida | Sobreoscilación | Error permanente |
|---|---|---|---|
| Kp | disminuye | aumenta | disminuye (no se anula) |
| Ki | disminuye | aumenta | **se elimina** |
| Kd | poco cambio | disminuye | sin efecto |

### Solución P3
Error `e = 90 − 60 = 30°`. P: `u = 2 · 30 = 60`. PI: `u = 60 + 0,5 · 20 = 70` (unidades de la señal de control).

### Solución P4
Separación por zonas con vallas y una mesa giratoria o un pasaplacas para que el operario cargue fuera del alcance; cortina de luz o escáner láser que detiene el robot si alguien entra; parada de emergencia accesible; pantalla contra la luz del arco; análisis de riesgos según ISO 10218 y capacitación.

## Fuentes originales

- [[Humano/Materias/Robótica/Capítulo 2]]

## Retroalimentación

Crea un comentario con `./estudiar.sh comentar`. Los comentarios se conservan fuera de esta nota para no perderlos al regenerar.
