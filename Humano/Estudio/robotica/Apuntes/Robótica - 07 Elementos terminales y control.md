---
origen: ia
estado: pendiente_revision_humana
perfil: estudio
materia: robotica
tipo: apunte
ejecucion: 20261126T135326-5cd0c63b
fuentes: ["Humano/Materias/Robótica/Capítulo 2.md"]
tags: [dos-cerebros, ia, apunte, robotica]
---
# Robótica · 07 Elementos terminales y control

> [!info] Apunte mejorado por IA
> Reescrito y ampliado a partir de tus apuntes originales (lista al final). Las secciones con ➕ añaden conocimiento que no estaba en clase. Pendiente de revisión humana.

[[Humano/Estudio/robotica/Robótica - Mapa de estudio|Mapa de estudio]] · [[Humano/Estudio/robotica/Observaciones/Robótica - 07 Elementos terminales y control - Observaciones|Observaciones]] · [[Humano/Estudio/robotica/Practicas/Robótica - 07 Elementos terminales y control - Práctica|Práctica]] · [[Humano/Estudio/robotica/Soluciones/Robótica - 07 Elementos terminales y control - Soluciones|Soluciones]]

## Elementos terminales (efector final)
La **mano o herramienta** unida a la **muñeca**: convierte al robot de uso general en uno para una aplicación concreta.

### Pinzas (grippers)
Toman y sostienen la pieza de trabajo. Por mecanismo de agarre:

| Tipo | Funcionamiento | Para |
|---|---|---|
| Mecánica | dedos que se cierran (accionamiento neumático o eléctrico) | piezas rígidas |
| Ventosa | vacío | superficies lisas: vidrio, cajas, láminas |
| Magnética | electroimán | piezas de hierro o acero |
| Adhesiva | adhesivo | piezas muy livianas, telas |
| Ganchos | enganche | cargas colgantes |
➕ Pinzas **blandas** (soft robotics) para frutas u objetos frágiles.

### Herramientas
El robot realiza una **operación**: pinzas de soldadura por puntos, sopletes y antorchas de soldadura por arco, pistolas de pintura, atornilladores, lijas, cucharones, fresas. ➕ Los **cambiadores de herramienta** permiten que un robot cambie de efector automáticamente.

## ➕ El sistema de control
Une sensores y actuadores:
- **Lazo abierto:** se envía la orden sin medir el resultado (motor paso a paso sin encoder).
- **Lazo cerrado (realimentación):** se mide la salida con sensores y se corrige el error.

### Control PID
Usado en articulaciones de robots, drones y exoesqueletos (ver temas 08 y 09):
`u(t) = Kp·e(t) + Ki·∫e(t)dt + Kd·de(t)/dt`
- **P (proporcional):** reacciona al error actual; mucho Kp causa oscilaciones.
- **I (integral):** elimina el error que se acumula en régimen permanente.
- **D (derivativo):** anticipa, amortigua las oscilaciones.

### Niveles de control
1. **Bajo nivel:** cada articulación sigue su consigna (PID de cada motor).
2. **Medio:** generación de trayectorias (interpolación lineal o circular entre puntos).
3. **Alto nivel:** planificación de tareas, visión, IA.

## ➕ Seguridad
Robots industriales trabajan en celdas valladas con paradas de emergencia; los **cobots** (colaborativos) limitan fuerza y velocidad para compartir espacio con personas (normas ISO 10218 e ISO/TS 15066).

## Fuentes originales

- [[Humano/Materias/Robótica/Capítulo 2]]

## Retroalimentación

Crea un comentario con `./estudiar.sh comentar`. Los comentarios se conservan fuera de esta nota para no perderlos al regenerar.
