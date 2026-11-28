---
origen: ia
estado: pendiente_revision_humana
perfil: estudio
materia: estructura-1-2025
tipo: soluciones
ejecucion: 20261126T134048-0b37722f
fuentes: ["Humano/Materias/Estructura y Semantica/Apuntes de clases.md", "Humano/Materias/Estructura y Semantica/CAP3..md"]
tags: [dos-cerebros, ia, soluciones, estructura-1-2025]
---
# Estructura y Semántica 1/2025 · 04 Ámbito, declaraciones y expresiones · Soluciones

> [!warning] Propuesta de IA
> Pendiente de revisión humana. No sustituye las fuentes ni acredita dominio.

[[Humano/Estudio/estructura-1-2025/Estructura 1-2025 - Mapa de estudio|Mapa de estudio]] · [[Humano/Estudio/estructura-1-2025/Apuntes/Estructura 1-2025 - 04 Ámbito, declaraciones y expresiones|Apunte]] · [[Humano/Estudio/estructura-1-2025/Observaciones/Estructura 1-2025 - 04 Ámbito, declaraciones y expresiones - Observaciones|Observaciones]] · [[Humano/Estudio/estructura-1-2025/Practicas/Estructura 1-2025 - 04 Ámbito, declaraciones y expresiones - Práctica|Práctica]]

### Solución P1
- **Estático:** `mostrar` siempre ve la `n` global → imprime `10 10`.
- **Dinámico:** `b → a → mostrar`: la `n` más reciente es la de `a` → 20; luego `mostrar()` desde `main` → 10. Imprime `20 10`.

### Solución P2
Colateral: `y = x * 2` usa la `x` exterior (1) → `y = 2`; resultado `5 + 2 = 7`. Secuencial: `y = 10`; resultado `15`.

### Solución P3
Si se evalúa primero `k`: `1 + 3 = 4`. Si primero `f()`: `k = 3` → `3 + 3 = 6`. El lenguaje no especifica el **orden de evaluación de los operandos**, y `f` tiene un efecto colateral sobre `k`.

### Solución P4
**Formal:** el nombre en la definición (`void f(int x)`); **actual:** la expresión en la llamada (`f(a + 1)`).
Por **valor**, `f` recibe una copia y no cambia la variable de quien llama. Por **referencia** (en C++ `void g(int &x)`), `x` es un alias: `g(a)` puede modificar `a`.

## Fuentes originales

- [[Humano/Materias/Estructura y Semantica/Apuntes de clases]]
- [[Humano/Materias/Estructura y Semantica/CAP3.]]

## Retroalimentación

Crea un comentario con `./estudiar.sh comentar`. Los comentarios se conservan fuera de esta nota para no perderlos al regenerar.
