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
# Robótica · 05 Transmisiones, reductores y actuadores

> [!info] Apunte mejorado por IA
> Reescrito y ampliado a partir de tus apuntes originales (lista al final). Las secciones con ➕ añaden conocimiento que no estaba en clase. Pendiente de revisión humana.

[[Humano/Estudio/robotica/Robótica - Mapa de estudio|Mapa de estudio]] · [[Humano/Estudio/robotica/Observaciones/Robótica - 05 Transmisiones, reductores y actuadores - Observaciones|Observaciones]] · [[Humano/Estudio/robotica/Practicas/Robótica - 05 Transmisiones, reductores y actuadores - Práctica|Práctica]] · [[Humano/Estudio/robotica/Soluciones/Robótica - 05 Transmisiones, reductores y actuadores - Soluciones|Soluciones]]

## Transmisiones
Llevan el movimiento de los **actuadores** a las **articulaciones**. Como los actuadores son pesados, se colocan **cerca de la base** para reducir la inercia del brazo. Requisitos:
- tamaño y peso reducidos;
- **sin juegos ni holguras** (el juego se traduce en error de posición);
- **alto rendimiento** (poca pérdida de energía);
- no alterar el movimiento y soportar funcionamiento continuo.
➕ Tipos: engranajes, correas dentadas, cadenas, husillos de bolas (giro → lineal), cables y poleas.

## Reductores
**Adaptan el par y la velocidad** de salida del actuador a lo que necesita la articulación (los motores giran rápido con poco par; las articulaciones necesitan lo contrario). Deben ser ligeros y pequeños, de bajo rozamiento, lograr **alta reducción en un solo paso** y tener **alta rigidez torsional** (no «retorcerse» con la carga). La velocidad máxima de entrada admisible aumenta al disminuir el tamaño del motor.
➕ Más usados en robots: **Harmonic Drive** (reducciones 50:1 a 160:1 sin juego) y cicloidales.
➕ Relación: con reducción `N:1`, la velocidad se divide por N y el par se multiplica por N (menos pérdidas). Un motor de 3000 rpm y 0,5 N·m con reductor 100:1 da 30 rpm y hasta 50 N·m.

> [!note] El texto de clase tiene errores de dictado: «deductores», «eructores», «erectores» y «seducción» son **reductores** y **reducción**.

## Actuadores
Generan el movimiento según las órdenes del control. Criterios de elección: **potencia, controlabilidad, peso y volumen, precisión, velocidad, mantenimiento y costo**.

### Neumáticos (aire comprimido, 5–10 bar)
- **Cilindros:** émbolo que se mueve por diferencia de presión; de **simple efecto** (empuja con aire y retorna con muelle) o **doble efecto** (aire en ambos sentidos). Posicionan bien en los **extremos**, mal en posiciones intermedias.
- **Motores neumáticos:** de **aletas rotativas** (el aire empuja aletas en compartimentos) o de **pistones axiales** (varios cilindros hacen girar un tambor).
- Sencillos, robustos y baratos; **poca precisión**: ideales para tareas de dos posiciones (abrir/cerrar pinza). Las fábricas suelen tener ya instalación neumática.

### Hidráulicos (aceite a presión)
**Más precisos** que los neumáticos (el aceite casi no se comprime), **grandes fuerzas**, estables frente a cargas estáticas, autolubricados y robustos. Desventajas: altas presiones, **fugas**, instalación y mantenimiento complejos, ruido.

### Eléctricos (los más usados)
Convierten señales eléctricas en movimiento. Solo necesitan electricidad, se conectan con cables (versátiles, sin límite de distancia a la fuente).

| Motor | Funcionamiento | Uso |
|---|---|---|
| **Corriente continua (CC)** | con **codificador** de posición (encoder), fácil de controlar | el más usado en robots pequeños y medianos |
| **Paso a paso** | la señal es un **tren de pulsos**: cada pulso gira un ángulo fijo (por ejemplo 1,8°: 200 pasos por vuelta) | posicionamiento en lazo abierto, impresoras 3D |
| **Corriente alterna (CA)** | síncronos **sin escobillas** con convertidores estáticos y microelectrónica | robots industriales grandes (servomotores) |

## ➕ Comparación rápida

| | Neumático | Hidráulico | Eléctrico |
|---|---|---|---|
| Fuerza | baja | muy alta | media-alta |
| Precisión | baja | media-alta | alta |
| Costo | bajo | alto | medio |
| Mantenimiento | bajo | alto | bajo |
| Uso típico | pinzas, tareas simples | cargas muy pesadas | la mayoría de robots |

## Fuentes originales

- [[Humano/Materias/Robótica/Capítulo 2]]

## Retroalimentación

Crea un comentario con `./estudiar.sh comentar`. Los comentarios se conservan fuera de esta nota para no perderlos al regenerar.
