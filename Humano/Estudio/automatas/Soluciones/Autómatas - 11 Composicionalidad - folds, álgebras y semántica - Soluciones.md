---
origen: ia
estado: pendiente_revision_humana
perfil: estudio
materia: automatas
tipo: soluciones
ejecucion: 20261126T133727-5525ad41
fuentes: ["Humano/Materias/Automatas/MAINt.pdf"]
tags: [dos-cerebros, ia, soluciones, automatas]
---
# Autómatas y Lenguajes Formales · 11 Composicionalidad - folds, álgebras y semántica · Soluciones

> [!warning] Propuesta de IA
> Pendiente de revisión humana. No sustituye las fuentes ni acredita dominio.

[[Humano/Estudio/automatas/Autómatas - Mapa de estudio|Mapa de estudio]] · [[Humano/Estudio/automatas/Apuntes/Autómatas - 11 Composicionalidad - folds, álgebras y semántica|Apunte]] · [[Humano/Estudio/automatas/Observaciones/Autómatas - 11 Composicionalidad - folds, álgebras y semántica - Observaciones|Observaciones]] · [[Humano/Estudio/automatas/Practicas/Autómatas - 11 Composicionalidad - folds, álgebras y semántica - Práctica|Práctica]]

### Solución P1
```haskell
map f    = foldr (\x acc -> f x : acc) []
filter p = foldr (\x acc -> if p x then x : acc else acc) []
reverse  = foldr (\x acc -> acc ++ [x]) []
```

### Solución P2
```haskell
foldArbol (h, n) (Hoja x)   = h x
foldArbol (h, n) (Nodo l r) = n (foldArbol (h, n) l) (foldArbol (h, n) r)
suma   = foldArbol (id, (+))
altura = foldArbol (const 0, \a b -> 1 + max a b)
```

### Solución P3
- Profundidad: `(\l r -> max (1 + l) r, 0)`
- Ancho exterior: `(\_ r -> 1 + r, 0)`
- Concreción: `(\l r -> "(" ++ l ++ ")" ++ r, "")`
El primer campo es el interior; el segundo, lo que sigue al mismo nivel.

### Solución P4
```haskell
compilar = foldExpr (\n -> [Push n], \a b -> a ++ b ++ [IAdd], \a b -> a ++ b ++ [IMul])
-- 2 * (3 + 4)
[Push 2, Push 3, Push 4, IAdd, IMul]
```
Ejecución: pila `[2]` → `[3,2]` → `[4,3,2]` → `IAdd` `[7,2]` → `IMul` `[14]`.

## Fuentes originales

- [[Humano/Materias/Automatas/MAINt.pdf]]

## Retroalimentación

Crea un comentario con `./estudiar.sh comentar`. Los comentarios se conservan fuera de esta nota para no perderlos al regenerar.
