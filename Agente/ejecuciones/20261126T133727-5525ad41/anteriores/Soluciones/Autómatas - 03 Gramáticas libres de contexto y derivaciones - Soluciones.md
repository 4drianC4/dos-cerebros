---
origen: ia
estado: pendiente_revision_humana
perfil: estudio
materia: automatas
tipo: soluciones
ejecucion: 20261126T133319-7c502b23
fuentes: ["Humano/Materias/Automatas/Gramáticas libres de contexto.md", "Humano/Materias/Automatas/Notebook/AutomatasPractica2.excalidraw.md", "Humano/Materias/Automatas/MAINt.pdf"]
tags: [dos-cerebros, ia, soluciones, automatas]
---
# Autómatas y Lenguajes Formales · 03 Gramáticas libres de contexto y derivaciones · Soluciones

> [!warning] Propuesta de IA
> Pendiente de revisión humana. No sustituye las fuentes ni acredita dominio.

[[Humano/Estudio/automatas/Autómatas - Mapa de estudio|Mapa de estudio]] · [[Humano/Estudio/automatas/Apuntes/Autómatas - 03 Gramáticas libres de contexto y derivaciones|Apunte]] · [[Humano/Estudio/automatas/Observaciones/Autómatas - 03 Gramáticas libres de contexto y derivaciones - Observaciones|Observaciones]] · [[Humano/Estudio/automatas/Practicas/Autómatas - 03 Gramáticas libres de contexto y derivaciones - Práctica|Práctica]]

### Solución P1
a) `S → aSb | ε`
b) `P → ε | a | b | aPa | bPb`
c) `S → (S)S | ε`
d) `S → aSb | aS | ε`

### Solución P2
`P ⇒ aPa ⇒ abPba ⇒ abba` (regla `ε` al final). `P ⇒ aPa ⇒ aba` (regla `b` en el centro).

### Solución P3
`{aⁿbᵐ | n ≥ m ≥ 0}`: cada `aSb` empareja una `a` con una `b`, y `aS` agrega `a` sobrantes, siempre a la izquierda.

### Solución P4
- **Consistencia** (inducción sobre la derivación): `ε = a⁰b⁰`; si `S` deriva `aᵏbᵏ`, entonces `aSb` deriva `aᵏ⁺¹bᵏ⁺¹`.
- **Completitud** (inducción sobre `n`): `a⁰b⁰ = ε` se obtiene con `S → ε`; si `aⁿbⁿ` es derivable, `aⁿ⁺¹bⁿ⁺¹ = a(aⁿbⁿ)b` se obtiene aplicando primero `S → aSb`.

### Solución P5
Tipo 3 regulares (autómata finito) ⊂ tipo 2 libres de contexto (autómata de pila) ⊂ tipo 1 sensibles al contexto (autómata linealmente acotado) ⊂ tipo 0 sin restricciones (máquina de Turing).

## Fuentes originales

- [[Humano/Materias/Automatas/Gramáticas libres de contexto]]
- [[Humano/Materias/Automatas/Notebook/AutomatasPractica2.excalidraw]]
- [[Humano/Materias/Automatas/MAINt.pdf]]

## Retroalimentación

Crea un comentario con `./estudiar.sh comentar`. Los comentarios se conservan fuera de esta nota para no perderlos al regenerar.
