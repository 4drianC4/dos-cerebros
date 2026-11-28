---
origen: ia
estado: pendiente_revision_humana
perfil: estudio
materia: automatas
tipo: soluciones
ejecucion: 20261126T133319-7c502b23
fuentes: ["Humano/Materias/Automatas/Drawing 2025-11-18 09.59.36.excalidraw.md", "Humano/Materias/Automatas/segundo parcial/Drawing 2025-11-10 10.29.56.excalidraw.md", "Humano/Materias/Automatas/MAINt.pdf"]
tags: [dos-cerebros, ia, soluciones, automatas]
---
# Autómatas y Lenguajes Formales · 10 Lemas de bombeo · Soluciones

> [!warning] Propuesta de IA
> Pendiente de revisión humana. No sustituye las fuentes ni acredita dominio.

[[Humano/Estudio/automatas/Autómatas - Mapa de estudio|Mapa de estudio]] · [[Humano/Estudio/automatas/Apuntes/Autómatas - 10 Lemas de bombeo|Apunte]] · [[Humano/Estudio/automatas/Observaciones/Autómatas - 10 Lemas de bombeo - Observaciones|Observaciones]] · [[Humano/Estudio/automatas/Practicas/Autómatas - 10 Lemas de bombeo - Práctica|Práctica]]

### Solución P1
`L` regular ⇒ **∃** `n ≥ 1` **∀** `z ∈ L` con `|z| ≥ n` **∃** `u, v, w` con `z = uvw`, `|uv| ≤ n`, `|v| ≥ 1`, tales que **∀** `i ≥ 0`: `uvⁱw ∈ L`.

### Solución P2
Supongamos `L` regular con constante `n`. Sea `z = aⁿbⁿ ∈ L`. Toda partición con `|uv| ≤ n` tiene `v = a^q`, `q ≥ 1`. Con `i = 2`: `a^{n+q} bⁿ`, y `n + q > n`, así que no está en `L`. Contradicción.

### Solución P3
Supongamos `L` regular con constante `n`. Sea `z = aⁿb aⁿb ∈ L`. Como `|uv| ≤ n`, `v = a^q` está en el primer bloque. Con `i = 0`: `a^{n−q} b aⁿ b`, que no es de la forma `ww` (las dos mitades tendrían distinto número de `a`). Contradicción.

### Solución P4
Supongamos que es LC con constante `d`. Sea `z = a^d b^d c^d`. Como `|vwx| ≤ d`, `vwx` toca a lo sumo **dos** bloques consecutivos. Con `i = 0` se reduce al menos un bloque (`|vx| > 0`) y el bloque no tocado sigue con `d` símbolos: las tres cantidades ya no son iguales. (Si `v` o `x` mezclaran letras, al bombear con `i = 2` el orden `a…b…c` se rompería.) Contradicción.

### Solución P5
Eligió **él** la partición. El lema garantiza que **existe** alguna partición que bombea: para `a*` cualquier `v = a^q` sirve, porque `a^{n+(i−1)q}` está en `a*`. Además `aⁿ⁻¹` **sí** está en `a*`. No hay contradicción.

## Fuentes originales

- [[Humano/Materias/Automatas/Drawing 2025-11-18 09.59.36.excalidraw]]
- [[Humano/Materias/Automatas/segundo parcial/Drawing 2025-11-10 10.29.56.excalidraw]]
- [[Humano/Materias/Automatas/MAINt.pdf]]

## Retroalimentación

Crea un comentario con `./estudiar.sh comentar`. Los comentarios se conservan fuera de esta nota para no perderlos al regenerar.
