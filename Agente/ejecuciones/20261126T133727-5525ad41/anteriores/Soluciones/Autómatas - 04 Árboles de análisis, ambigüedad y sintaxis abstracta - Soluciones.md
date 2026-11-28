---
origen: ia
estado: pendiente_revision_humana
perfil: estudio
materia: automatas
tipo: soluciones
ejecucion: 20261126T133319-7c502b23
fuentes: ["Humano/Materias/Automatas/Gramáticas libres de contexto.md", "Humano/Materias/Automatas/Notebook/SintaxisConcretayAbscracta.excalidraw.md", "Humano/Materias/Automatas/Notebook/dearbolacadconcreta.excalidraw.md", "Humano/Materias/Automatas/MAINt.pdf"]
tags: [dos-cerebros, ia, soluciones, automatas]
---
# Autómatas y Lenguajes Formales · 04 Árboles de análisis, ambigüedad y sintaxis abstracta · Soluciones

> [!warning] Propuesta de IA
> Pendiente de revisión humana. No sustituye las fuentes ni acredita dominio.

[[Humano/Estudio/automatas/Autómatas - Mapa de estudio|Mapa de estudio]] · [[Humano/Estudio/automatas/Apuntes/Autómatas - 04 Árboles de análisis, ambigüedad y sintaxis abstracta|Apunte]] · [[Humano/Estudio/automatas/Observaciones/Autómatas - 04 Árboles de análisis, ambigüedad y sintaxis abstracta - Observaciones|Observaciones]] · [[Humano/Estudio/automatas/Practicas/Autómatas - 04 Árboles de análisis, ambigüedad y sintaxis abstracta - Práctica|Práctica]]

### Solución P1
- Agrupación `(ss)s`: `S ⇒ SS ⇒ SSS ⇒ sSS ⇒ ssS ⇒ sss` (la primera `S` se expande a `SS`).
- Agrupación `s(ss)`: `S ⇒ SS ⇒ sS ⇒ sSS ⇒ ssS ⇒ sss`.
Las dos son más a la izquierda y dan árboles distintos → **ambigua**.

### Solución P2
Árbol 1: `E + E` con el segundo `E` = `n * n` → `n + (n * n)` (interpretación habitual).
Árbol 2: `E * E` con el primer `E` = `n + n` → `(n + n) * n`.
Dos árboles para la misma frase → ambigua.

### Solución P3
```
E → E + T | T
T → T * F | F
F → n | ( E )
```
La recursión a la izquierda da asociatividad izquierda; el nivel `T` hace que `*` agrupe antes que `+`.

### Solución P4
```haskell
data Expr = Num Int | Suma Expr Expr | Mult Expr Expr
-- 2 + 3 * 4
Suma (Num 2) (Mult (Num 3) (Num 4))   -- valor 14
```

## Fuentes originales

- [[Humano/Materias/Automatas/Gramáticas libres de contexto]]
- [[Humano/Materias/Automatas/Notebook/SintaxisConcretayAbscracta.excalidraw]]
- [[Humano/Materias/Automatas/Notebook/dearbolacadconcreta.excalidraw]]
- [[Humano/Materias/Automatas/MAINt.pdf]]

## Retroalimentación

Crea un comentario con `./estudiar.sh comentar`. Los comentarios se conservan fuera de esta nota para no perderlos al regenerar.
