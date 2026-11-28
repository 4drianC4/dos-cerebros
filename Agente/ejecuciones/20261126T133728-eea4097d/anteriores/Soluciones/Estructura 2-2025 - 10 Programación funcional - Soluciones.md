---
origen: ia
estado: pendiente_revision_humana
perfil: estudio
materia: estructura
tipo: soluciones
ejecucion: 20261126T133640-714b85b8
fuentes: ["Humano/Materias/EstructuraYSemantica22025/cap6/Cap6. Lenguajes de programación funcional.md", "Humano/Materias/EstructuraYSemantica22025/cap6/LP_Funcional.pdf", "Humano/Materias/EstructuraYSemantica22025/cap6/Programación imperativa - Programación funcional.excalidraw.md", "Humano/Materias/EstructuraYSemantica22025/cap6/Recursividad.excalidraw.md", "Humano/Materias/EstructuraYSemantica22025/cap6/ML.excalidraw.md", "Humano/Materias/EstructuraYSemantica22025/Practica Segundo Parcial/EJERCICIOS_SEGUNDOP.pdf", "Humano/Materias/EstructuraYSemantica22025/Practica Segundo Parcial/ejemplo_segundo.pdf", "Humano/Materias/EstructuraYSemantica22025/Practica Segundo Parcial/spejemplo1.excalidraw.md"]
tags: [dos-cerebros, ia, soluciones, estructura]
---
# Estructura y Semántica 2/2025 · 10 Programación funcional · Soluciones

> [!warning] Propuesta de IA
> Pendiente de revisión humana. No sustituye las fuentes ni acredita dominio.

[[Humano/Estudio/estructura/Estructura 2-2025 - Mapa de estudio|Mapa de estudio]] · [[Humano/Estudio/estructura/Apuntes/Estructura 2-2025 - 10 Programación funcional|Apunte]] · [[Humano/Estudio/estructura/Observaciones/Estructura 2-2025 - 10 Programación funcional - Observaciones|Observaciones]] · [[Humano/Estudio/estructura/Practicas/Estructura 2-2025 - 10 Programación funcional - Práctica|Práctica]]

### Solución P1
```haskell
sumaCuadPares = foldr (+) 0 . map (^2) . filter even
-- sumaCuadPares [1..5] = 4 + 16 = 20
```

### Solución P2
```scheme
(define (factorial n) (if (= n 0) 1 (* n (factorial (- n 1)))))
(define (longitud l) (if (null? l) 0 (+ 1 (longitud (cdr l)))))
(filter odd? '(1 2 3 4 5))   ; => (1 3 5)
```

### Solución P3
```scheme
(define (fact-it n acc) (if (= n 0) acc (fact-it (- n 1) (* n acc))))
(define (factorial n) (fact-it n 1))
```
La llamada recursiva es lo **último** que se hace: no queda trabajo pendiente, así que el marco actual puede reutilizarse (el intérprete de Scheme está obligado a hacerlo).

### Solución P4
```haskell
componer f g = \x -> f (g x)
sumador n    = \x -> x + n
componer (sumador 3) (*2) 5   -- (5 * 2) + 3 = 13
```

## Fuentes originales

- [[Humano/Materias/EstructuraYSemantica22025/cap6/Cap6. Lenguajes de programación funcional]]
- [[Humano/Materias/EstructuraYSemantica22025/cap6/LP_Funcional.pdf]]
- [[Humano/Materias/EstructuraYSemantica22025/cap6/Programación imperativa - Programación funcional.excalidraw]]
- [[Humano/Materias/EstructuraYSemantica22025/cap6/Recursividad.excalidraw]]
- [[Humano/Materias/EstructuraYSemantica22025/cap6/ML.excalidraw]]
- [[Humano/Materias/EstructuraYSemantica22025/Practica Segundo Parcial/EJERCICIOS_SEGUNDOP.pdf]]
- [[Humano/Materias/EstructuraYSemantica22025/Practica Segundo Parcial/ejemplo_segundo.pdf]]
- [[Humano/Materias/EstructuraYSemantica22025/Practica Segundo Parcial/spejemplo1.excalidraw]]

## Retroalimentación

Crea un comentario con `./estudiar.sh comentar`. Los comentarios se conservan fuera de esta nota para no perderlos al regenerar.
