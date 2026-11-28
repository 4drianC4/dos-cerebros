---
origen: ia
estado: pendiente_revision_humana
perfil: estudio
materia: automatas
tipo: observaciones
ejecucion: 20261126T133727-5525ad41
fuentes: ["Humano/Materias/Automatas/Gramáticas libres de contexto.md", "Humano/Materias/Automatas/Notebook/AutomatasPractica2.excalidraw.md", "Humano/Materias/Automatas/MAINt.pdf"]
tags: [dos-cerebros, ia, observaciones, automatas]
---
# Autómatas y Lenguajes Formales · 03 Gramáticas libres de contexto y derivaciones · Observaciones

> [!warning] Propuesta de IA
> Pendiente de revisión humana. No sustituye las fuentes ni acredita dominio.

[[Humano/Estudio/automatas/Autómatas - Mapa de estudio|Mapa de estudio]] · [[Humano/Estudio/automatas/Apuntes/Autómatas - 03 Gramáticas libres de contexto y derivaciones|Apunte]] · [[Humano/Estudio/automatas/Practicas/Autómatas - 03 Gramáticas libres de contexto y derivaciones - Práctica|Práctica]] · [[Humano/Estudio/automatas/Soluciones/Autómatas - 03 Gramáticas libres de contexto y derivaciones - Soluciones|Soluciones]]

## Ideas clave
- Una GLC es `G = (T, N, R, S)`: terminales, no terminales, reglas `A → α` y símbolo inicial.
- Una **derivación** reemplaza un no terminal por el lado derecho de una de sus reglas; el lenguaje `L(G)` son las cadenas **de terminales** derivables desde `S`.
- La definición inductiva de un conjunto se traduce casi directamente en reglas (caso base → regla sin recursión; caso inductivo → regla recursiva).
- Demostrar que una gramática genera exactamente un lenguaje exige **consistencia** (todo lo generado está en `L`) y **completitud** (todo `L` se genera).

## Confusiones y errores frecuentes
- Olvidar el caso `ε` (por ejemplo, palíndromos de longitud par y también impar).
- Dar una gramática que genera **de más** (`S → aS | Sb | ε` no genera solo `aⁿbⁿ`).
- Confundir derivación más a la izquierda con cualquier derivación.

## Lo que el original deja flojo
El material presenta la definición formal y ejemplos, pero hay pocas demostraciones de consistencia y completitud; la práctica incluye una.

## Conexiones
- Tema 04: cada derivación corresponde a un árbol de análisis.
- Tema 09: las gramáticas regulares son un caso particular.

## Autoevaluación rápida
1. ¿Qué cuatro componentes tiene una GLC?
2. Escribe una gramática para `{aⁿbⁿ | n ≥ 0}`.
3. ¿Qué es la completitud de una gramática?

## Fuentes originales

- [[Humano/Materias/Automatas/Gramáticas libres de contexto]]
- [[Humano/Materias/Automatas/Notebook/AutomatasPractica2.excalidraw]]
- [[Humano/Materias/Automatas/MAINt.pdf]]

## Retroalimentación

Crea un comentario con `./estudiar.sh comentar`. Los comentarios se conservan fuera de esta nota para no perderlos al regenerar.
