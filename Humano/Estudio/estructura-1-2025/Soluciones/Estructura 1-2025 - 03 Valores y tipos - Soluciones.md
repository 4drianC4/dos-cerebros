---
origen: ia
estado: pendiente_revision_humana
perfil: estudio
materia: estructura-1-2025
tipo: soluciones
ejecucion: 20261126T134048-0b37722f
fuentes: ["Humano/Materias/Estructura y Semantica/CAP2. TEORÍA DE VALORES Y TIPOS.md", "Humano/Materias/Estructura y Semantica/CAP3..md"]
tags: [dos-cerebros, ia, soluciones, estructura-1-2025]
---
# Estructura y Semántica 1/2025 · 03 Valores y tipos · Soluciones

> [!warning] Propuesta de IA
> Pendiente de revisión humana. No sustituye las fuentes ni acredita dominio.

[[Humano/Estudio/estructura-1-2025/Estructura 1-2025 - Mapa de estudio|Mapa de estudio]] · [[Humano/Estudio/estructura-1-2025/Apuntes/Estructura 1-2025 - 03 Valores y tipos|Apunte]] · [[Humano/Estudio/estructura-1-2025/Observaciones/Estructura 1-2025 - 03 Valores y tipos - Observaciones|Observaciones]] · [[Humano/Estudio/estructura-1-2025/Practicas/Estructura 1-2025 - 03 Valores y tipos - Práctica|Práctica]]

### Solución P1
a) `4 · 2 = 8` · b) `4 + 2 = 6` · c) `4² = 16` · d) `2⁴ = 16`.

### Solución P2
a) `Entero × Entero × Entero` · b) `{0, …, 29} → Entero` · c) `Entero + Cadena`.

### Solución P3
- **C:** no del todo; se pueden pasar y guardar **punteros** a funciones, pero no crear funciones nuevas en ejecución ni clausuras.
- **Python:** sí; las funciones se pasan, devuelven, guardan en listas y se crean con `lambda` o anidadas.
- **Haskell:** sí; es la base del lenguaje (currificación, orden superior).

### Solución P4
a) `α → α` · b) `(α, β) → α` · c) `[α] → Int` · d) `(α → β) → [α] → [β]`.
`(+)` solo tiene sentido para tipos numéricos: su tipo es `Num a ⇒ a → a → a` (polimorfismo **restringido** por una clase de tipos), no `∀α. α → α → α`.

## Fuentes originales

- [[Humano/Materias/Estructura y Semantica/CAP2. TEORÍA DE VALORES Y TIPOS]]
- [[Humano/Materias/Estructura y Semantica/CAP3.]]

## Retroalimentación

Crea un comentario con `./estudiar.sh comentar`. Los comentarios se conservan fuera de esta nota para no perderlos al regenerar.
