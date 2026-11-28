---
origen: ia
estado: pendiente_revision_humana
perfil: estudio
materia: automatas
tipo: soluciones
ejecucion: 20261126T133319-7c502b23
fuentes: ["Humano/Materias/Automatas/3..md", "Humano/Materias/Automatas/MAINt.pdf"]
tags: [dos-cerebros, ia, soluciones, automatas]
---
# Autómatas y Lenguajes Formales · 01 Haskell para el curso · Soluciones

> [!warning] Propuesta de IA
> Pendiente de revisión humana. No sustituye las fuentes ni acredita dominio.

[[Humano/Estudio/automatas/Autómatas - Mapa de estudio|Mapa de estudio]] · [[Humano/Estudio/automatas/Apuntes/Autómatas - 01 Haskell para el curso|Apunte]] · [[Humano/Estudio/automatas/Observaciones/Autómatas - 01 Haskell para el curso - Observaciones|Observaciones]] · [[Humano/Estudio/automatas/Practicas/Autómatas - 01 Haskell para el curso - Práctica|Práctica]]

### Solución P1
`data` crea un tipo nuevo con el constructor `P`: el valor se escribe `P 3 4`, y el tipo no es intercambiable con una tupla. `type` es solo otro nombre para `(Int, Int)`: el valor se escribe `(3, 4)` y cualquier función sobre pares le sirve.

### Solución P2
a) `a -> a` · b) `(a -> b) -> [a] -> [b]` · c) `(a -> Bool) -> [a] -> [a]` · d) `(a -> a) -> a -> a`.

### Solución P3
```haskell
longitud []     = 0
longitud (_:xs) = 1 + longitud xs
suma []     = 0
suma (x:xs) = x + suma xs

longitud' = foldr (\_ n -> 1 + n) 0
suma'     = foldr (+) 0
```

### Solución P4
a) `[4, 8, 12]` · b) `"aabb"` · c) `[1, 3, 9]` (la lista infinita no se calcula entera gracias a la pereza).

### Solución P5
```haskell
data Arbol a = Hoja a | Nodo (Arbol a) (Arbol a)
hojas (Hoja _)   = 1
hojas (Nodo l r) = hojas l + hojas r
aplanar (Hoja x)   = [x]
aplanar (Nodo l r) = aplanar l ++ aplanar r
```
Ambas siguen el mismo esquema (un caso por constructor): eso es lo que el tema 11 llama un fold.

## Fuentes originales

- [[Humano/Materias/Automatas/3.]]
- [[Humano/Materias/Automatas/MAINt.pdf]]

## Retroalimentación

Crea un comentario con `./estudiar.sh comentar`. Los comentarios se conservan fuera de esta nota para no perderlos al regenerar.
