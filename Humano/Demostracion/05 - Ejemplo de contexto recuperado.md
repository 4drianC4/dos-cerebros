# Un ejemplo real: completar una nota con otra fuente

## 1. Material original

[[Humano/Materias/Automatas/3.|Abrir la nota breve]] contiene una explicación incompleta sobre `data` y `type`, y termina sin desarrollar el ejemplo de generalización.

## 2. Otra fuente de la misma materia

[[Humano/Materias/Automatas/MAINt.pdf#page=74|Abrir el manual en la página física 74]] muestra estos dos ejemplos:

```haskell
data TS1 = Single1 Station
         | Cons1 Station Time Time TS1

type TS2 = ([(Station,Time,Time)],Station)
```

La página física 74 lleva el número impreso 72. Ambos ejemplos se comprobaron mediante extracción y revisión visual de esa página durante la preparación del prototipo.

## 3. Propuesta del agente

En [[Humano/Estudio/automatas/Autómatas - Mapa de estudio]], el apartado «Haskell: tipos, datos y abstracción» relaciona la nota breve con esos ejemplos del manual. La composición de listas y tuplas en TS2 permite precisar la formulación original que restringía `type` a tipos primitivos.

El agente conserva como pendiente el ejemplo que el estudiante esperaba al final de la nota; no afirma saber cuál era la intención del docente.

## 4. Qué demuestra y qué queda abierto

Este caso ilustra recuperación de contexto entre materiales de la misma materia y cita verificable de una página. No demuestra que todas las conexiones generadas sean correctas ni que el estudiante haya aprendido el concepto. El siguiente paso es explicarlo con palabras propias y resolver una pregunta sin consultar las fuentes.

[[Humano/Demostracion/01 - Guion de demostracion|Volver al guion]].
