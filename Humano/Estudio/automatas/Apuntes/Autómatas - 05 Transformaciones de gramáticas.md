---
origen: ia
estado: pendiente_revision_humana
perfil: estudio
materia: automatas
tipo: apunte
ejecucion: 20261126T133727-5525ad41
fuentes: ["Humano/Materias/Automatas/Gramáticas libres de contexto.md", "Humano/Materias/Automatas/primer parcial revisión/Drawing 2025-10-20 00.46.31.excalidraw.md", "Humano/Materias/Automatas/MAINt.pdf"]
tags: [dos-cerebros, ia, apunte, automatas]
---
# Autómatas y Lenguajes Formales · 05 Transformaciones de gramáticas

> [!info] Apunte mejorado por IA
> Reescrito y ampliado a partir de tus apuntes originales (lista al final). Las secciones con ➕ añaden conocimiento que no estaba en clase. Pendiente de revisión humana.

[[Humano/Estudio/automatas/Autómatas - Mapa de estudio|Mapa de estudio]] · [[Humano/Estudio/automatas/Observaciones/Autómatas - 05 Transformaciones de gramáticas - Observaciones|Observaciones]] · [[Humano/Estudio/automatas/Practicas/Autómatas - 05 Transformaciones de gramáticas - Práctica|Práctica]] · [[Humano/Estudio/automatas/Soluciones/Autómatas - 05 Transformaciones de gramáticas - Soluciones|Soluciones]]

Transformar una gramática cambia sus reglas **sin cambiar el lenguaje**. Se hace para poder construir un analizador descendente (que no tolera recursión izquierda ni prefijos comunes) o para eliminar ambigüedad.

## Factorización a la izquierda
Si varias alternativas de A comparten un prefijo α, se deja α y se crea un no terminal nuevo para «lo que sigue»:
```
A → αβ₁ | αβ₂ | γ        ⟹        A  → αA' | γ
                                   A' → β₁ | β₂
```
Ejemplo: `S → if E then S | if E then S else S` ⟹ `S → if E then S S'`, `S' → else S | ε`.

## Eliminación de la recursión a la izquierda
Recursión izquierda directa: `A → Aα₁ | … | Aαₙ | β₁ | … | βₘ` (las β no empiezan con A). Un analizador descendente entraría en ciclo infinito. Se reemplaza por recursión derecha:
```
A  → β₁A' | … | βₘA'
A' → α₁A' | … | αₙA' | ε
```
Ejemplo: `E → E + T | T` ⟹ `E → T E'`, `E' → + T E' | ε`. El lenguaje es el mismo (T seguido de cero o más «+ T»), pero hay que cuidar que la **asociatividad** se recupere en la semántica (chainl, tema 08).

## Otras transformaciones
- **Eliminar reglas ε** y **reglas unitarias** (`A → B`).
- **Eliminar no terminales inútiles** (inalcanzables o que no producen cadenas terminales).
- **Sustituir** un no terminal por sus alternativas (*inlining*).
- **Asociatividad y prioridad** para quitar ambigüedad (tema 04).

## Ejercicio resuelto: revisión del primer parcial
```
S → Sac | SSccA | ScSa | bbcB | bbcS
A → bbcS | BBBb | bAAA | bAc | BccA
B → ba | BBBa
```
(El dibujo escribe `bbCB`; se interpreta como `bbcB`, porque no existe el no terminal C.)

**Paso 1, ordenar** las reglas por no terminal. **Paso 2, identificar problemas:** recursión izquierda en S y en B; prefijos comunes en S (`bbc`) y en A (`b…`, `B…`).

**Paso 3, eliminar recursión izquierda en S** (recursivas: `ac`, `SccA`, `cSa`; no recursivas: `bbcB`, `bbcS`):
```
S  → bbcB S₁ | bbcS S₁
S₁ → ac S₁ | SccA S₁ | cSa S₁ | ε
```
**Factorizar S:**
```
S  → bbc S₂
S₂ → B S₁ | S S₁
```
**Factorizar A** (`bbcS`, `bAAA`, `bAc` empiezan con b; `BBBb`, `BccA` con B):
```
A  → b A₁ | B A₃
A₁ → bcS | A A₂
A₂ → AA | c
A₃ → BBb | ccA
```
**Eliminar recursión izquierda en B:**
```
B  → ba B₁
B₁ → BBa B₁ | ε
```

## ➕ ¿Por qué importa? Gramáticas LL(1)
Un analizador descendente predictivo decide la regla mirando **un** símbolo. Necesita que, para cada A, los conjuntos **FIRST** de sus alternativas sean disjuntos (y FIRST/FOLLOW si hay ε). La factorización y la eliminación de recursión izquierda son los pasos previos para conseguirlo, aunque no siempre bastan (en el ejemplo, `S₂ → B S₁ | S S₁` sigue teniendo ambas alternativas empezando con `b`).

## Fuentes originales

- [[Humano/Materias/Automatas/Gramáticas libres de contexto]]
- [[Humano/Materias/Automatas/primer parcial revisión/Drawing 2025-10-20 00.46.31.excalidraw]]
- [[Humano/Materias/Automatas/MAINt.pdf]]

## Retroalimentación

Crea un comentario con `./estudiar.sh comentar`. Los comentarios se conservan fuera de esta nota para no perderlos al regenerar.
