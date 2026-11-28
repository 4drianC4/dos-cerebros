---
origen: ia
estado: pendiente_revision_humana
perfil: estudio
materia: automatas
tipo: soluciones
ejecucion: 20261126T133727-5525ad41
fuentes: ["Humano/Materias/Automatas/Gramáticas libres de contexto.md", "Humano/Materias/Automatas/primer parcial revisión/Drawing 2025-10-20 00.46.31.excalidraw.md", "Humano/Materias/Automatas/MAINt.pdf"]
tags: [dos-cerebros, ia, soluciones, automatas]
---
# Autómatas y Lenguajes Formales · 05 Transformaciones de gramáticas · Soluciones

> [!warning] Propuesta de IA
> Pendiente de revisión humana. No sustituye las fuentes ni acredita dominio.

[[Humano/Estudio/automatas/Autómatas - Mapa de estudio|Mapa de estudio]] · [[Humano/Estudio/automatas/Apuntes/Autómatas - 05 Transformaciones de gramáticas|Apunte]] · [[Humano/Estudio/automatas/Observaciones/Autómatas - 05 Transformaciones de gramáticas - Observaciones|Observaciones]] · [[Humano/Estudio/automatas/Practicas/Autómatas - 05 Transformaciones de gramáticas - Práctica|Práctica]]

### Solución P1
a) `A → aZ | d`, `Z → b | c`.
b) `S → if E then S Z | x`, `Z → else S | ε`. (La ambigüedad del «else colgante» sigue presente; factorizar no la resuelve.)

### Solución P2
`B → aR`, `R → bR | ε` (o `B → a | aR`, `R → b | bR`). Lenguaje: `ab*`.

### Solución P3
```
E  → T E'
E' → + T E' | ε
T  → F T'
T' → * F T' | ε
F  → n | ( E )
```

### Solución P4
`A → cR | dR`, `R → aR | bR | ε`. Lenguaje: `(c | d)(a | b)*`.

## Fuentes originales

- [[Humano/Materias/Automatas/Gramáticas libres de contexto]]
- [[Humano/Materias/Automatas/primer parcial revisión/Drawing 2025-10-20 00.46.31.excalidraw]]
- [[Humano/Materias/Automatas/MAINt.pdf]]

## Retroalimentación

Crea un comentario con `./estudiar.sh comentar`. Los comentarios se conservan fuera de esta nota para no perderlos al regenerar.
