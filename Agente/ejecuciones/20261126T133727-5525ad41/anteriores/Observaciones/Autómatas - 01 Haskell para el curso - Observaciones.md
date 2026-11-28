---
origen: ia
estado: pendiente_revision_humana
perfil: estudio
materia: automatas
tipo: observaciones
ejecucion: 20261126T133319-7c502b23
fuentes: ["Humano/Materias/Automatas/3..md", "Humano/Materias/Automatas/MAINt.pdf"]
tags: [dos-cerebros, ia, observaciones, automatas]
---
# Autómatas y Lenguajes Formales · 01 Haskell para el curso · Observaciones

> [!warning] Propuesta de IA
> Pendiente de revisión humana. No sustituye las fuentes ni acredita dominio.

[[Humano/Estudio/automatas/Autómatas - Mapa de estudio|Mapa de estudio]] · [[Humano/Estudio/automatas/Apuntes/Autómatas - 01 Haskell para el curso|Apunte]] · [[Humano/Estudio/automatas/Practicas/Autómatas - 01 Haskell para el curso - Práctica|Práctica]] · [[Humano/Estudio/automatas/Soluciones/Autómatas - 01 Haskell para el curso - Soluciones|Soluciones]]

## Ideas clave
- En Haskell todo tiene un **tipo** y las funciones son valores: `f :: A -> B -> C` se lee «recibe A, devuelve una función que recibe B y devuelve C» (currificación).
- `data` crea un tipo **nuevo** con constructores; `type` solo da un **alias** a un tipo existente.
- La recursión con **coincidencia de patrones** (`[]` y `x:xs`) reemplaza los bucles.
- `map`, `filter` y `foldr` aparecen en todo el curso: los analizadores y los folds de álgebras (tema 11) son generalizaciones de estas ideas.
- La evaluación **perezosa** permite estructuras infinitas y programas circulares (tema 12).

## Confusiones y errores frecuentes
- Creer que `type` crea constructores (no los crea: `type Par = (Int, Int)` se usa como una tupla normal).
- Olvidar el caso base de la recursión o el orden de los patrones (el patrón general debe ir al final).
- Confundir `:` (agrega un elemento al frente) con `++` (concatena listas).
- Leer `a -> b -> c` como «recibe un par».

## Lo que el original deja flojo
La nota de clase promete un ejemplo de generalización con polimorfismo que no llega a escribir. El apunte lo completa con `length :: [a] -> Int`.

## Conexiones
- Tema 07: el tipo `Parser s a = [s] -> [(a, [s])]` usa todo esto.
- Tema 11: `foldr` es el fold de listas.

## Autoevaluación rápida
1. ¿Qué diferencia hay entre `data` y `type`?
2. ¿Cuál es el tipo de `map`?
3. ¿Qué devuelve `foldr (+) 0 [1,2,3]`?

## Fuentes originales

- [[Humano/Materias/Automatas/3.]]
- [[Humano/Materias/Automatas/MAINt.pdf]]

## Retroalimentación

Crea un comentario con `./estudiar.sh comentar`. Los comentarios se conservan fuera de esta nota para no perderlos al regenerar.
