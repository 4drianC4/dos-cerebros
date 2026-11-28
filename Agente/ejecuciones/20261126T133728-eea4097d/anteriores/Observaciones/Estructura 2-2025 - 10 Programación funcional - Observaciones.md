---
origen: ia
estado: pendiente_revision_humana
perfil: estudio
materia: estructura
tipo: observaciones
ejecucion: 20261126T133640-714b85b8
fuentes: ["Humano/Materias/EstructuraYSemantica22025/cap6/Cap6. Lenguajes de programación funcional.md", "Humano/Materias/EstructuraYSemantica22025/cap6/LP_Funcional.pdf", "Humano/Materias/EstructuraYSemantica22025/cap6/Programación imperativa - Programación funcional.excalidraw.md", "Humano/Materias/EstructuraYSemantica22025/cap6/Recursividad.excalidraw.md", "Humano/Materias/EstructuraYSemantica22025/cap6/ML.excalidraw.md", "Humano/Materias/EstructuraYSemantica22025/Practica Segundo Parcial/EJERCICIOS_SEGUNDOP.pdf", "Humano/Materias/EstructuraYSemantica22025/Practica Segundo Parcial/ejemplo_segundo.pdf", "Humano/Materias/EstructuraYSemantica22025/Practica Segundo Parcial/spejemplo1.excalidraw.md"]
tags: [dos-cerebros, ia, observaciones, estructura]
---
# Estructura y Semántica 2/2025 · 10 Programación funcional · Observaciones

> [!warning] Propuesta de IA
> Pendiente de revisión humana. No sustituye las fuentes ni acredita dominio.

[[Humano/Estudio/estructura/Estructura 2-2025 - Mapa de estudio|Mapa de estudio]] · [[Humano/Estudio/estructura/Apuntes/Estructura 2-2025 - 10 Programación funcional|Apunte]] · [[Humano/Estudio/estructura/Practicas/Estructura 2-2025 - 10 Programación funcional - Práctica|Práctica]] · [[Humano/Estudio/estructura/Soluciones/Estructura 2-2025 - 10 Programación funcional - Soluciones|Soluciones]]

## Ideas clave
- Un programa es un conjunto de **definiciones de funciones**; se ejecuta **evaluando expresiones**. No hay asignación destructiva: los valores son **inmutables**.
- **Transparencia referencial:** una expresión puede reemplazarse por su valor sin cambiar el programa.
- **Funciones de orden superior:** reciben o devuelven funciones (`map`, `filter`, `fold`, composición).
- La iteración se expresa con **recursión**; la **recursión de cola** puede compilarse como un bucle.
- ML (tipado estático con inferencia) y Scheme (dinámico, sintaxis de listas) son los lenguajes de referencia del curso.

## Confusiones y errores frecuentes
- Pensar que la recursión siempre es más lenta: con recursión de cola no consume pila.
- Confundir `map` (transforma cada elemento) con `fold` (combina todos en un valor).
- Escribir `(f x y)` en Scheme como `f(x y)`.

## Lo que el original deja flojo
La comparación imperativo/funcional está bien, pero hay pocos ejercicios con orden superior en Scheme; la práctica incluye ambos lenguajes.

## Conexiones
- Tema 09: evaluación perezosa y estricta. Tema 11: el cálculo λ es la base teórica.
- Autómatas, tema 01: Haskell.

## Autoevaluación rápida
1. ¿Qué es la transparencia referencial?
2. ¿Qué devuelve `(map (lambda (x) (* x x)) '(1 2 3))`?
3. ¿Qué es la recursión de cola?

## Fuentes originales

- [[Humano/Materias/EstructuraYSemantica22025/cap6/Cap6. Lenguajes de programación funcional]]
- [[Humano/Materias/EstructuraYSemantica22025/cap6/LP_Funcional.pdf]]
- [[Humano/Materias/EstructuraYSemantica22025/cap6/Programación imperativa - Programación funcional.excalidraw]]
- [[Humano/Materias/EstructuraYSemantica22025/cap6/Recursividad.excalidraw]]
- [[Humano/Materias/EstructuraYSemantica22025/cap6/ML.excalidraw]]
- [[Humano/Materias/EstructuraYSemantica22025/Practica Segundo Parcial/EJERCICIOS_SEGUNDOP.pdf]]
- [[Humano/Materias/EstructuraYSemantica22025/Practica Segundo Parcial/ejemplo_segundo.pdf]]
- [[Humano/Materias/EstructuraYSemantica22025/Practica Segundo Parcial/spejemplo1.excalidraw]]

## Retroalimentación

Crea un comentario con `./estudiar.sh comentar`. Los comentarios se conservan fuera de esta nota para no perderlos al regenerar.
