---
origen: ia
estado: pendiente_revision_humana
perfil: estudio
materia: simulacion
tipo: apunte
ejecucion: 20261126T135327-35a3f48e
fuentes: ["Humano/Materias/Simulación de sistemas/Fundamentos de la simulación.md"]
tags: [dos-cerebros, ia, apunte, simulacion]
---
# Simulación de Sistemas · 01 Fundamentos - sistemas, modelos y simulación

> [!info] Apunte mejorado por IA
> Reescrito y ampliado a partir de tus apuntes originales (lista al final). Las secciones con ➕ añaden conocimiento que no estaba en clase. Pendiente de revisión humana.

[[Humano/Estudio/simulacion/Simulación - Mapa de estudio|Mapa de estudio]] · [[Humano/Estudio/simulacion/Observaciones/Simulación - 01 Fundamentos - sistemas, modelos y simulación - Observaciones|Observaciones]] · [[Humano/Estudio/simulacion/Practicas/Simulación - 01 Fundamentos - sistemas, modelos y simulación - Práctica|Práctica]] · [[Humano/Estudio/simulacion/Soluciones/Simulación - 01 Fundamentos - sistemas, modelos y simulación - Soluciones|Soluciones]]

## Conceptos base
- **Computadora:** máquina electrónica que trata información; para simular, lo clave es su **memoria** y capacidad de cálculo repetido.
- **Sistema:** conjunto de elementos que interactúan para un fin; tiene **estructura** (qué elementos y cómo se relacionan) y **comportamiento** (cómo evoluciona).
  - **Estático:** estructura y comportamiento no cambian en el tiempo.
  - **Dinámico:** cambian en el tiempo.
- **Modelo:** representación de la realidad.
  - **Concreto (físico):** maqueta, prototipo, túnel de viento.
  - **Abstracto (matemático o lógico):** ecuaciones, algoritmos, programas.
- **Abstracción:** quedarse con lo relevante para el objetivo y descartar el resto.
- **Variables:** **discretas** (se asocian al **conteo**: clientes en cola) y **continuas** (a la **medida**: tiempo de espera, temperatura).

## ➕ Clasificación de modelos

| Criterio | Tipos | Ejemplo |
|---|---|---|
| Tiempo | estático / dinámico | Monte Carlo de π / cola de un banco |
| Azar | determinista / **estocástico** | trayectoria de un proyectil / llegadas aleatorias |
| Cambio de estado | **discreto** (en instantes, por eventos) / continuo | cajero / nivel de un tanque |

El curso trata **simulación de sistemas dinámicos discretos y estocásticos**: el estado cambia en instantes concretos (llega un cliente, termina un servicio) y hay aleatoriedad.

## Simulación
Construir un modelo y **experimentar con él** para entender y controlar el sistema real. La simulación es un sistema de **apoyo a la toma de decisiones**: un modelo **parametrizable** (cambiamos parámetros y observamos el efecto) que responde **«¿qué pasa si…?»**.

➕ **Cuándo simular:**
- el sistema real no existe todavía (diseñar una planta);
- experimentar con él sería caro, peligroso o lento (cerrar un carril de una avenida);
- el modelo matemático es demasiado complejo para resolverlo analíticamente.

➕ **Ventajas:** probar alternativas sin riesgo, comprimir o expandir el tiempo, entender interacciones. **Desventajas:** construir y validar el modelo cuesta; da **estimaciones** (con error aleatorio), no soluciones exactas; un modelo mal validado lleva a malas decisiones.

## ➕ Elementos de un modelo de eventos discretos
- **Entidades** (clientes, piezas) y sus **atributos**.
- **Recursos** (cajeros, máquinas).
- **Eventos** que cambian el estado (llegada, inicio y fin de servicio).
- **Reloj** de simulación y **lista de eventos futuros**: se avanza al siguiente evento más próximo.
- **Estadísticas** acumuladas (espera promedio, utilización).

## Fuentes originales

- [[Humano/Materias/Simulación de sistemas/Fundamentos de la simulación]]

## Retroalimentación

Crea un comentario con `./estudiar.sh comentar`. Los comentarios se conservan fuera de esta nota para no perderlos al regenerar.
