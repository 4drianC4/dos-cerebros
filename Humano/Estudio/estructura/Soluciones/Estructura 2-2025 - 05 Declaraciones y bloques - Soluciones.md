---
origen: ia
estado: pendiente_revision_humana
perfil: estudio
materia: estructura
tipo: soluciones
ejecucion: 20261126T133728-eea4097d
fuentes: ["Humano/Materias/EstructuraYSemantica22025/cap3/Cap3. Nombres, enlaces y ambientes.md", "Humano/Materias/EstructuraYSemantica22025/cap3/declaracionColateral.excalidraw.md", "Humano/Materias/EstructuraYSemantica22025/cap3/DeclaracionSecuencial.excalidraw.md", "Humano/Materias/EstructuraYSemantica22025/cap3/DeclaracionesRecursivas.excalidraw.md", "Humano/Materias/EstructuraYSemantica22025/cap3/BloqueComando.excalidraw.md", "Humano/Materias/EstructuraYSemantica22025/cap3/bloqueExpresion.excalidraw.md"]
tags: [dos-cerebros, ia, soluciones, estructura]
---
# Estructura y Semántica 2/2025 · 05 Declaraciones y bloques · Soluciones

> [!warning] Propuesta de IA
> Pendiente de revisión humana. No sustituye las fuentes ni acredita dominio.

[[Humano/Estudio/estructura/Estructura 2-2025 - Mapa de estudio|Mapa de estudio]] · [[Humano/Estudio/estructura/Apuntes/Estructura 2-2025 - 05 Declaraciones y bloques|Apunte]] · [[Humano/Estudio/estructura/Observaciones/Estructura 2-2025 - 05 Declaraciones y bloques - Observaciones|Observaciones]] · [[Humano/Estudio/estructura/Practicas/Estructura 2-2025 - 05 Declaraciones y bloques - Práctica|Práctica]]

### Solución P1
a) Colateral: `y = x + 1` usa la `x` **exterior** (10) → `y = 11`; resultado `2 + 11 = 13`.
b) Secuencial: `y` ve la `x = 2` → `y = 3`; resultado `5`.

### Solución P2
`let` = colateral, `let*` = secuencial, `letrec` = recursiva.
```scheme
(define x 10)
(let  ((x 2) (y (+ x 1))) (+ x y))   ; 13
(let* ((x 2) (y (+ x 1))) (+ x y))   ; 5
```

### Solución P3
```haskell
par 0 = True
par n = impar (n - 1)
impar 0 = False
impar n = par (n - 1)
```
Hace falta una declaración **recursiva** que abarque a las dos (cada una usa a la otra). En ML: `fun par … and impar …`.

### Solución P4
`{ n ↦ 3 (constante), v ↦ variable compuesta de 3 enteros (ubicaciones en el almacén), f ↦ función int → int que calcula x · 3 }`, más los enlaces exteriores. Como la composición es secuencial, `v` puede usar `n` para su tamaño y `f` puede usar `n` en su cuerpo.

## Fuentes originales

- [[Humano/Materias/EstructuraYSemantica22025/cap3/Cap3. Nombres, enlaces y ambientes]]
- [[Humano/Materias/EstructuraYSemantica22025/cap3/declaracionColateral.excalidraw]]
- [[Humano/Materias/EstructuraYSemantica22025/cap3/DeclaracionSecuencial.excalidraw]]
- [[Humano/Materias/EstructuraYSemantica22025/cap3/DeclaracionesRecursivas.excalidraw]]
- [[Humano/Materias/EstructuraYSemantica22025/cap3/BloqueComando.excalidraw]]
- [[Humano/Materias/EstructuraYSemantica22025/cap3/bloqueExpresion.excalidraw]]

## Retroalimentación

Crea un comentario con `./estudiar.sh comentar`. Los comentarios se conservan fuera de esta nota para no perderlos al regenerar.
