---
origen: ia
estado: pendiente_revision_humana
perfil: estudio
materia: estructura
tipo: soluciones
ejecucion: 20261126T133728-eea4097d
fuentes: ["Humano/Materias/EstructuraYSemantica22025/cap2/Cap 2. Teoría de valores y tipos.md", "Humano/Materias/EstructuraYSemantica22025/cap2/cap2_Tipos.pdf", "Humano/Materias/EstructuraYSemantica22025/cap2/Cap2p1.excalidraw.md", "Humano/Materias/EstructuraYSemantica22025/cap2/TiposCompuestos.excalidraw.md", "Humano/Materias/EstructuraYSemantica22025/cap2/productoCartesiano.excalidraw.md", "Humano/Materias/EstructuraYSemantica22025/cap2/Union Disyunta.excalidraw.md", "Humano/Materias/EstructuraYSemantica22025/cap2/UnionDisyuntaRep.excalidraw.md", "Humano/Materias/EstructuraYSemantica22025/cap2/Mapeos.excalidraw.md", "Humano/Materias/EstructuraYSemantica22025/cap2/ConjuntoPotencia.excalidraw.md", "Humano/Materias/EstructuraYSemantica22025/cap2/Division de tipos.canvas", "Humano/Materias/EstructuraYSemantica22025/cap2/ResolPractica.excalidraw.md", "Humano/Materias/EstructuraYSemantica22025/Examenes pasados/Ejercicios_pp.pdf"]
tags: [dos-cerebros, ia, soluciones, estructura]
---
# Estructura y Semántica 2/2025 · 02 Valores y tipos compuestos · Soluciones

> [!warning] Propuesta de IA
> Pendiente de revisión humana. No sustituye las fuentes ni acredita dominio.

[[Humano/Estudio/estructura/Estructura 2-2025 - Mapa de estudio|Mapa de estudio]] · [[Humano/Estudio/estructura/Apuntes/Estructura 2-2025 - 02 Valores y tipos compuestos|Apunte]] · [[Humano/Estudio/estructura/Observaciones/Estructura 2-2025 - 02 Valores y tipos compuestos - Observaciones|Observaciones]] · [[Humano/Estudio/estructura/Practicas/Estructura 2-2025 - 02 Valores y tipos compuestos - Práctica|Práctica]]

### Solución P1
a) `2 · 3 = 6` · b) `2 + 3 = 5` · c) `2³ = 8` · d) `3² = 9` · e) `2³ = 8`.

### Solución P2
`Figura = Forma × (Real + (Real × Real))`, con `Forma = {CIRCULO, RECTANGULO}`. El `struct` es producto; la `union`, suma; el `struct` interno, otro producto.

### Solución P3
`{0, 1, 2} → ({0, 1} → Bool)`: tres filas, cada una un mapeo de dos columnas a `Bool`. Valores: `(2²)³ = 2⁶ = 64`.

### Solución P4
```haskell
data Figura = Circulo Float | Rectangulo Float Float
area (Circulo r)      = pi * r * r
area (Rectangulo b h) = b * h
```
Es `Real + (Real × Real)` y la etiqueta (el constructor) va **incluida**: el compilador impide leer `b` de un círculo. En C la etiqueta `f` es un campo aparte y nada impide leer `d.rect` cuando la figura es un círculo.

## Fuentes originales

- [[Humano/Materias/EstructuraYSemantica22025/cap2/Cap 2. Teoría de valores y tipos]]
- [[Humano/Materias/EstructuraYSemantica22025/cap2/cap2_Tipos.pdf]]
- [[Humano/Materias/EstructuraYSemantica22025/cap2/Cap2p1.excalidraw]]
- [[Humano/Materias/EstructuraYSemantica22025/cap2/TiposCompuestos.excalidraw]]
- [[Humano/Materias/EstructuraYSemantica22025/cap2/productoCartesiano.excalidraw]]
- [[Humano/Materias/EstructuraYSemantica22025/cap2/Union Disyunta.excalidraw]]
- [[Humano/Materias/EstructuraYSemantica22025/cap2/UnionDisyuntaRep.excalidraw]]
- [[Humano/Materias/EstructuraYSemantica22025/cap2/Mapeos.excalidraw]]
- [[Humano/Materias/EstructuraYSemantica22025/cap2/ConjuntoPotencia.excalidraw]]
- [[Humano/Materias/EstructuraYSemantica22025/cap2/Division de tipos.canvas]]
- [[Humano/Materias/EstructuraYSemantica22025/cap2/ResolPractica.excalidraw]]
- [[Humano/Materias/EstructuraYSemantica22025/Examenes pasados/Ejercicios_pp.pdf]]

## Retroalimentación

Crea un comentario con `./estudiar.sh comentar`. Los comentarios se conservan fuera de esta nota para no perderlos al regenerar.
