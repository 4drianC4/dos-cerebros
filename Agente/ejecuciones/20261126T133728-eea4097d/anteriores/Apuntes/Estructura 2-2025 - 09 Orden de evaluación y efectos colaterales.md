---
origen: ia
estado: pendiente_revision_humana
perfil: estudio
materia: estructura
tipo: apunte
ejecucion: 20261126T133640-714b85b8
fuentes: ["Humano/Materias/EstructuraYSemantica22025/cap5/Cap 5. Estructuras y semántica de lenguajes de programación.md", "Humano/Materias/EstructuraYSemantica22025/cap5/OrdenDeEvaluacion.excalidraw.md", "Humano/Materias/EstructuraYSemantica22025/cap5/efectoColateral.excalidraw.md", "Humano/Materias/EstructuraYSemantica22025/cap5/Preguntas.excalidraw.md", "Humano/Materias/EstructuraYSemantica22025/Examenes pasados/EJERCICIOS_2025.pdf", "Humano/Materias/EstructuraYSemantica22025/Examenes pasados/Ejercicios_pp.pdf"]
tags: [dos-cerebros, ia, apunte, estructura]
---
# Estructura y Semántica 2/2025 · 09 Orden de evaluación y efectos colaterales

> [!info] Apunte mejorado por IA
> Reescrito y ampliado a partir de tus apuntes originales (lista al final). Las secciones con ➕ añaden conocimiento que no estaba en clase. Pendiente de revisión humana.

[[Humano/Estudio/estructura/Estructura 2-2025 - Mapa de estudio|Mapa de estudio]] · [[Humano/Estudio/estructura/Observaciones/Estructura 2-2025 - 09 Orden de evaluación y efectos colaterales - Observaciones|Observaciones]] · [[Humano/Estudio/estructura/Practicas/Estructura 2-2025 - 09 Orden de evaluación y efectos colaterales - Práctica|Práctica]] · [[Humano/Estudio/estructura/Soluciones/Estructura 2-2025 - 09 Orden de evaluación y efectos colaterales - Soluciones|Soluciones]]

## ¿Cuándo se evalúa el parámetro actual?
Con `sqr(n) = n * n` y la llamada `sqr(2 + 3)`:

| Orden | Cuándo se evalúa el argumento | `sqr(2+3)` |
|---|---|---|
| **Voraz (aplicativo, estricto)** | **una vez, antes** de entrar a la función | `sqr(5) = 5 * 5 = 25` |
| **Normal** | **cada vez que se usa**, sin guardar | `(2+3) * (2+3)`: se evalúa dos veces |
| **Perezoso (lazy)** | **cuando se necesita, una sola vez**, y se guarda | `(2+3)` se evalúa una vez al primer uso |

Pregunta de examen: «se evalúa cuando se necesita y **cada vez** que se necesita» = **orden normal**. El perezoso es el normal con memoria: evita la ineficiencia de evaluar el mismo argumento varias veces.

## Propiedad de Church-Rosser
Si una expresión se puede reducir de dos maneras distintas y ambas terminan, llegan al **mismo resultado** (la forma normal es única). Por eso, **sin efectos colaterales, el orden de evaluación no cambia el resultado**; solo puede cambiar **si termina** y **cuánto cuesta** (respuesta c del examen).

## Funciones estrictas
Una función es **estricta** en un parámetro si **necesita** evaluarlo para dar el resultado; si el argumento es indefinido (error o ciclo infinito), la función también lo es.
- `sqr n = n * n` es estricta.
- `second x y = y` **no** es estricta en x: `second (1/0) 5 = 5` con evaluación perezosa.

### Ejercicio de examen (Haskell)
```haskell
inc x = x + 1.0
f x y = x + (4.0 * x)       -- y no se usa
f (inc 5.0) (7.0 / 0.0)
```
- **Perezoso:** `y = 7.0/0.0` nunca se evalúa; `x = inc 5.0 = 6.0` se evalúa una vez y se reutiliza: `6.0 + 4.0 * 6.0 = 30.0`.
- **Voraz:** se evalúan ambos argumentos antes de entrar: `7.0 / 0.0`. En un lenguaje que trata la división por cero como error, la llamada **falla** sin llegar a calcular nada. (➕ Con aritmética IEEE 754, `7.0/0.0 = Infinity` y no hay error; el resultado sería 30.0. El examen espera la respuesta conceptual: voraz evalúa y puede fallar, perezoso no lo necesita.)

## Efectos colaterales
Un **efecto colateral** ocurre cuando evaluar una expresión **además** modifica el estado (variables globales, parámetros por referencia, entrada/salida). Con efectos colaterales:
- el **orden** de evaluación importa: `f(x) + x` puede dar resultados distintos si `f` cambia `x`;
- se pierde la **transparencia referencial** (poder reemplazar una expresión por su valor).

➕ Ejemplo:
```c
int x = 1;
int f() { x = 10; return 1; }
int r = x + f();   // 2 si se evalúa x primero, 11 si se evalúa f() primero (C no lo especifica)
```
Los lenguajes funcionales puros evitan los efectos colaterales y por eso pueden usar evaluación perezosa con seguridad.

## Fuentes originales

- [[Humano/Materias/EstructuraYSemantica22025/cap5/Cap 5. Estructuras y semántica de lenguajes de programación]]
- [[Humano/Materias/EstructuraYSemantica22025/cap5/OrdenDeEvaluacion.excalidraw]]
- [[Humano/Materias/EstructuraYSemantica22025/cap5/efectoColateral.excalidraw]]
- [[Humano/Materias/EstructuraYSemantica22025/cap5/Preguntas.excalidraw]]
- [[Humano/Materias/EstructuraYSemantica22025/Examenes pasados/EJERCICIOS_2025.pdf]]
- [[Humano/Materias/EstructuraYSemantica22025/Examenes pasados/Ejercicios_pp.pdf]]

## Retroalimentación

Crea un comentario con `./estudiar.sh comentar`. Los comentarios se conservan fuera de esta nota para no perderlos al regenerar.
