---
origen: ia
estado: pendiente_revision_humana
perfil: estudio
materia: algoritmos
tipo: soluciones
ejecucion: 20261126T132925-5463afde
fuentes: ["Humano/Materias/Algoritmos/Teoria/9.1 Busqueda Exaustiva.md"]
tags: [dos-cerebros, ia, soluciones, algoritmos]
---
# Algoritmos Avanzados · 05 Búsqueda exhaustiva y backtracking · Soluciones

> [!warning] Propuesta de IA
> Pendiente de revisión humana. No sustituye las fuentes ni acredita dominio.

[[Humano/Estudio/algoritmos/Algoritmos - Mapa de estudio|Mapa de estudio]] · [[Humano/Estudio/algoritmos/Apuntes/Algoritmos - 05 Búsqueda exhaustiva y backtracking|Apunte]] · [[Humano/Estudio/algoritmos/Observaciones/Algoritmos - 05 Búsqueda exhaustiva y backtracking - Observaciones|Observaciones]] · [[Humano/Estudio/algoritmos/Practicas/Algoritmos - 05 Búsqueda exhaustiva y backtracking - Práctica|Práctica]]

### Solución P1
La fuerza bruta genera **todos** los candidatos completos y luego los verifica. El backtracking construye la solución paso a paso y, en cuanto una solución parcial viola una restricción, **no la extiende**: esa rama completa se poda.

### Solución P2
a) `5! = 120` · b) `2¹⁰ = 1024` · c) `3⁶ = 729`.

### Solución P3
Notación: columna de la reina de cada fila.
- Fila 1 en col 1; fila 2: col 1 y 2 atacadas → col 3; fila 3: todas atacadas → **retroceso**; fila 2 en col 4; fila 3 en col 2; fila 4: todas atacadas → **retroceso**; fila 3 sin más opciones → **retroceso**; fila 2 sin más → **retroceso**.
- Fila 1 en col 2; fila 2 en col 4; fila 3 en col 1; fila 4 en col 3. ✔
Primera solución: **(2, 4, 1, 3)**, tras 4 retrocesos (puede variar en 1 según cómo se cuenten).

### Solución P4
Orden: 3, 5, 6, 7 (suma total 21).
- Incluir 3 (3) → incluir 5 (8) → incluir 6 (14) → incluir 7 (21 > 15, poda 1); excluir 7 (14 ≠ 15, sin más elementos).
- Excluir 6 (8) → incluir 7 (15) ✔ **{3, 5, 7}**.
Con la regla 2 se podan ramas como «excluir 3 y 5» (0 + 6 + 7 = 13 < 15) sin explorarlas.

### Solución P5
```
colorear(v):
    si v = n: reportar solución; return
    para c en 1..m:
        si factible(v, c):      # ningún vecino ya coloreado tiene color c
            color[v] := c
            colorear(v + 1)
            color[v] := 0       # deshacer
```
Factibilidad: para todo vecino `u` de `v` con `u < v`, `color[u] ≠ c`. Peor caso `O(mⁿ)`.

## Fuentes originales

- [[Humano/Materias/Algoritmos/Teoria/9.1 Busqueda Exaustiva]]

## Retroalimentación

Crea un comentario con `./estudiar.sh comentar`. Los comentarios se conservan fuera de esta nota para no perderlos al regenerar.
