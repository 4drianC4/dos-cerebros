---
origen: ia
estado: pendiente_revision_humana
perfil: estudio
materia: automatas
tipo: observaciones
ejecucion: 20261126T133319-7c502b23
fuentes: ["Humano/Materias/Automatas/Drawing 2025-11-18 09.59.36.excalidraw.md", "Humano/Materias/Automatas/segundo parcial/Drawing 2025-11-10 10.29.56.excalidraw.md", "Humano/Materias/Automatas/MAINt.pdf"]
tags: [dos-cerebros, ia, observaciones, automatas]
---
# Autómatas y Lenguajes Formales · 10 Lemas de bombeo · Observaciones

> [!warning] Propuesta de IA
> Pendiente de revisión humana. No sustituye las fuentes ni acredita dominio.

[[Humano/Estudio/automatas/Autómatas - Mapa de estudio|Mapa de estudio]] · [[Humano/Estudio/automatas/Apuntes/Autómatas - 10 Lemas de bombeo|Apunte]] · [[Humano/Estudio/automatas/Practicas/Autómatas - 10 Lemas de bombeo - Práctica|Práctica]] · [[Humano/Estudio/automatas/Soluciones/Autómatas - 10 Lemas de bombeo - Soluciones|Soluciones]]

## Ideas clave
- **Regulares:** si `L` es regular, existe `n` tal que toda palabra `z ∈ L` con `|z| ≥ n` se descompone `z = uvw` con `|uv| ≤ n`, `|v| > 0` y `uvⁱw ∈ L` para todo `i ≥ 0`. (El manual usa una versión equivalente con `x y z` y el bloque `y` de longitud `n`.)
- Sirve para demostrar que un lenguaje **no** es regular, por contradicción.
- Orden de las elecciones: el adversario elige `n`; tú eliges `z`; el adversario elige la partición; tú eliges `i`. La contradicción debe valer para **toda** partición admisible.
- **Libres de contexto:** `z = uvwxy`, `|vwx| ≤ d`, `|vx| > 0`, `uvⁱwxⁱy ∈ L`.

## Confusiones y errores frecuentes
- Elegir una partición concreta conveniente: la partición es del adversario.
- Usar el lema para probar que un lenguaje **sí** es regular (cumplir el lema no basta).
- Elegir una palabra `z` más corta que `n`.

## Lo que el original deja flojo
La nota del «sexto caso» de clase no dice qué caso se dibujó. En la prueba de `aᵏbᵏcᵏ`, el apunte propone tomar `r` mayor que ambas constantes, más estricto que el `r = max(c, d)` impreso; contrástalo con el docente.

## Conexiones
- Tema 09: un lenguaje regular tiene un AFD de `n` estados; el bombeo sale del principio del palomar.
- Tema 03: `aⁿbⁿ` es libre de contexto pero no regular.

## Autoevaluación rápida
1. ¿Quién elige la partición?
2. ¿Por qué no se puede usar el lema para probar regularidad?
3. ¿Qué condición extra tiene el lema de los libres de contexto?

## Fuentes originales

- [[Humano/Materias/Automatas/Drawing 2025-11-18 09.59.36.excalidraw]]
- [[Humano/Materias/Automatas/segundo parcial/Drawing 2025-11-10 10.29.56.excalidraw]]
- [[Humano/Materias/Automatas/MAINt.pdf]]

## Retroalimentación

Crea un comentario con `./estudiar.sh comentar`. Los comentarios se conservan fuera de esta nota para no perderlos al regenerar.
