---
origen: ia
estado: pendiente_revision_humana
perfil: estudio
materia: algoritmos
tipo: observaciones
ejecucion: 20261126T133726-e8e45184
fuentes: ["Humano/Materias/Algoritmos/Teoria/1. Correctitud.md", "Humano/Materias/Algoritmos/Draws/1.Correctitud/0.Ejercicios.excalidraw.md", "Humano/Materias/Algoritmos/Draws/1.Correctitud/asignacion.excalidraw.md", "Humano/Materias/Algoritmos/Draws/1.Correctitud/Composicion.excalidraw.md", "Humano/Materias/Algoritmos/Draws/1.Correctitud/condicional.excalidraw.md", "Humano/Materias/Algoritmos/Draws/1.Correctitud/Formalidad.excalidraw.md", "Humano/Materias/Algoritmos/Draws/1.Correctitud/QueLeInteresaALaCorrectitud.excalidraw.md", "Humano/Materias/Algoritmos/Draws/1.Correctitud/ReforzamientoYDebilitacion.excalidraw.md", "Humano/Materias/Algoritmos/Draws/1.Correctitud/repeticion.excalidraw.md"]
tags: [dos-cerebros, ia, observaciones, algoritmos]
---
# Algoritmos Avanzados · 01 Correctitud y lógica de Hoare · Observaciones

> [!warning] Propuesta de IA
> Pendiente de revisión humana. No sustituye las fuentes ni acredita dominio.

[[Humano/Estudio/algoritmos/Algoritmos - Mapa de estudio|Mapa de estudio]] · [[Humano/Estudio/algoritmos/Apuntes/Algoritmos - 01 Correctitud y lógica de Hoare|Apunte]] · [[Humano/Estudio/algoritmos/Practicas/Algoritmos - 01 Correctitud y lógica de Hoare - Práctica|Práctica]] · [[Humano/Estudio/algoritmos/Soluciones/Algoritmos - 01 Correctitud y lógica de Hoare - Soluciones|Soluciones]]

## Ideas clave
- Una terna `{P} S {Q}` afirma: si `S` empieza en un estado que cumple `P` **y termina**, el estado final cumple `Q`. Eso es **correctitud parcial**; la **total** exige además demostrar que `S` termina.
- La regla de asignación se aplica **hacia atrás**: `{Q[x := E]} x := E {Q}`. Se parte de la postcondición y se sustituye.
- Un bucle se verifica con un **invariante** `I`: (1) `P ⇒ I` al entrar, (2) `{I ∧ B} cuerpo {I}`, (3) `I ∧ ¬B ⇒ Q` al salir. La terminación se prueba con una **variante** (cota) entera, no negativa, que decrece en cada vuelta.
- Regla de consecuencia: se puede **reforzar** la precondición y **debilitar** la postcondición sin romper la terna.

## Confusiones y errores frecuentes
- Aplicar la asignación «hacia adelante» (`{x > 0} x := x+1 {x > 0}` es cierto, pero no se obtiene sustituyendo de izquierda a derecha).
- Proponer un invariante que solo vale **después** de la primera vuelta, o que no implica la postcondición al salir.
- Olvidar la terminación: un `while true` con cualquier cuerpo es parcialmente correcto respecto de cualquier `Q`.
- Escribir postcondiciones que no relacionan la salida con la entrada (`{true} ordenar(A) {A ordenado}` admite «vaciar» el arreglo; falta `A es permutación de A₀`).

## Lo que el original deja flojo
Los apuntes de clase enuncian las reglas pero casi no tienen bucles verificados completos. Por eso la práctica de este tema insiste en invariantes y variantes.

## Conexiones
- Tema 02 y 03: una vez que el algoritmo es correcto, se mide su costo.
- Tema 08: los invariantes de tabla («`dp[i]` es el óptimo de los primeros `i` elementos») son la justificación de una PD.

## Autoevaluación rápida
1. ¿Qué diferencia hay entre correctitud parcial y total?
2. ¿Cuál es la precondición más débil de `x := 2*x` respecto de `x ≥ 10`?
3. Nombra las tres obligaciones que debe cumplir un invariante.

## Fuentes originales

- [[Humano/Materias/Algoritmos/Teoria/1. Correctitud]]
- [[Humano/Materias/Algoritmos/Draws/1.Correctitud/0.Ejercicios.excalidraw]]
- [[Humano/Materias/Algoritmos/Draws/1.Correctitud/asignacion.excalidraw]]
- [[Humano/Materias/Algoritmos/Draws/1.Correctitud/Composicion.excalidraw]]
- [[Humano/Materias/Algoritmos/Draws/1.Correctitud/condicional.excalidraw]]
- [[Humano/Materias/Algoritmos/Draws/1.Correctitud/Formalidad.excalidraw]]
- [[Humano/Materias/Algoritmos/Draws/1.Correctitud/QueLeInteresaALaCorrectitud.excalidraw]]
- [[Humano/Materias/Algoritmos/Draws/1.Correctitud/ReforzamientoYDebilitacion.excalidraw]]
- [[Humano/Materias/Algoritmos/Draws/1.Correctitud/repeticion.excalidraw]]

## Retroalimentación

Crea un comentario con `./estudiar.sh comentar`. Los comentarios se conservan fuera de esta nota para no perderlos al regenerar.
