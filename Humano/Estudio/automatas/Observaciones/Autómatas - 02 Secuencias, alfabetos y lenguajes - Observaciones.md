---
origen: ia
estado: pendiente_revision_humana
perfil: estudio
materia: automatas
tipo: observaciones
ejecucion: 20261126T133727-5525ad41
fuentes: ["Humano/Materias/Automatas/Gramáticas libres de contexto.md", "Humano/Materias/Automatas/Notebook/AutomatasEjemplo1.excalidraw.md", "Humano/Materias/Automatas/Notebook/automatasPractica1.excalidraw.md", "Humano/Materias/Automatas/MAINt.pdf"]
tags: [dos-cerebros, ia, observaciones, automatas]
---
# Autómatas y Lenguajes Formales · 02 Secuencias, alfabetos y lenguajes · Observaciones

> [!warning] Propuesta de IA
> Pendiente de revisión humana. No sustituye las fuentes ni acredita dominio.

[[Humano/Estudio/automatas/Autómatas - Mapa de estudio|Mapa de estudio]] · [[Humano/Estudio/automatas/Apuntes/Autómatas - 02 Secuencias, alfabetos y lenguajes|Apunte]] · [[Humano/Estudio/automatas/Practicas/Autómatas - 02 Secuencias, alfabetos y lenguajes - Práctica|Práctica]] · [[Humano/Estudio/automatas/Soluciones/Autómatas - 02 Secuencias, alfabetos y lenguajes - Soluciones|Soluciones]]

## Ideas clave
- Un **alfabeto** `T` es un conjunto finito de símbolos; `T*` son todas las secuencias finitas, incluida la vacía `ε`.
- Un **lenguaje** es un subconjunto de `T*`; una **frase** es un elemento del lenguaje.
- Concatenación de lenguajes: `LM = {st | s ∈ L, t ∈ M}`. Potencias: `L⁰ = {ε}`, `Lⁿ⁺¹ = L Lⁿ`. Estrella: `L* = ⋃_{n≥0} Lⁿ`; `L⁺ = ⋃_{n≥1} Lⁿ`.
- `∅` (sin frases) y `{ε}` (una frase vacía) son distintos: `∅L = ∅`, pero `{ε}L = L`.

## Confusiones y errores frecuentes
- Confundir `ε` (cadena vacía) con `∅` (lenguaje vacío).
- Creer que `L⁺ = L* − {ε}` siempre: falla si `ε ∈ L` (entonces `L⁺ = L*`).
- Confundir una **lista de palabras** `[ab, aa]` con su **concatenación** `abaa`.
- Pensar que todo lenguaje es finito: `{a}*` es infinito aunque el alfabeto sea finito.

## Lo que el original deja flojo
Las secuencias se definen inductivamente, pero los apuntes no practican operaciones con lenguajes concretos ni la segmentación de una palabra en `L*`.

## Conexiones
- Tema 03: una gramática es una forma finita de describir un lenguaje infinito.
- Tema 09: las expresiones regulares usan estas mismas operaciones.

## Autoevaluación rápida
1. ¿Cuántas frases tiene `{ε}`? ¿Y `∅`?
2. Si `L = {a, b}`, ¿cuántas palabras tiene `L³`?
3. ¿`ε` pertenece a `L⁺`?

## Fuentes originales

- [[Humano/Materias/Automatas/Gramáticas libres de contexto]]
- [[Humano/Materias/Automatas/Notebook/AutomatasEjemplo1.excalidraw]]
- [[Humano/Materias/Automatas/Notebook/automatasPractica1.excalidraw]]
- [[Humano/Materias/Automatas/MAINt.pdf]]

## Retroalimentación

Crea un comentario con `./estudiar.sh comentar`. Los comentarios se conservan fuera de esta nota para no perderlos al regenerar.
