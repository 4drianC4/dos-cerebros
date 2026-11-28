---
origen: ia
estado: pendiente_revision_humana
perfil: estudio
materia: automatas
tipo: practica
ejecucion: 20261126T133727-5525ad41
fuentes: ["Humano/Materias/Automatas/3..md", "Humano/Materias/Automatas/MAINt.pdf"]
tags: [dos-cerebros, ia, practica, automatas]
---
# Autómatas y Lenguajes Formales · 01 Haskell para el curso · Práctica

> [!warning] Propuesta de IA
> Pendiente de revisión humana. No sustituye las fuentes ni acredita dominio.

[[Humano/Estudio/automatas/Autómatas - Mapa de estudio|Mapa de estudio]] · [[Humano/Estudio/automatas/Apuntes/Autómatas - 01 Haskell para el curso|Apunte]] · [[Humano/Estudio/automatas/Observaciones/Autómatas - 01 Haskell para el curso - Observaciones|Observaciones]] · [[Humano/Estudio/automatas/Soluciones/Autómatas - 01 Haskell para el curso - Soluciones|Soluciones]]

Resuelve sin mirar el apunte. Niveles: ● recordar · ●● aplicar · ●●● analizar.

### P1 · ● data y type
Explica la diferencia entre `data Punto = P Int Int` y `type Punto2 = (Int, Int)`. ¿Cómo se construye un valor de cada uno?
[[Humano/Estudio/automatas/Soluciones/Autómatas - 01 Haskell para el curso - Soluciones#Solución P1|Ver solución]]

### P2 · ●● Tipos
Da el tipo más general de: (a) `\x -> x`; (b) `map`; (c) `filter`; (d) `\f x -> f (f x)`.
[[Humano/Estudio/automatas/Soluciones/Autómatas - 01 Haskell para el curso - Soluciones#Solución P2|Ver solución]]

### P3 · ●● Recursión con patrones
Define recursivamente `longitud :: [a] -> Int` y `suma :: [Int] -> Int`. Luego redefine ambas con `foldr`.
[[Humano/Estudio/automatas/Soluciones/Autómatas - 01 Haskell para el curso - Soluciones#Solución P3|Ver solución]]

### P4 · ●● Evaluar
¿Qué devuelven? (a) `map (*2) (filter even [1..6])`; (b) `foldr (\x acc -> x : x : acc) [] "ab"`; (c) `take 3 (iterate (*3) 1)`.
[[Humano/Estudio/automatas/Soluciones/Autómatas - 01 Haskell para el curso - Soluciones#Solución P4|Ver solución]]

### P5 · ●●● Tipo de datos propio
Define `data Arbol a = Hoja a | Nodo (Arbol a) (Arbol a)` y escribe `hojas :: Arbol a -> Int` y `aplanar :: Arbol a -> [a]`.
[[Humano/Estudio/automatas/Soluciones/Autómatas - 01 Haskell para el curso - Soluciones#Solución P5|Ver solución]]

## Fuentes originales

- [[Humano/Materias/Automatas/3.]]
- [[Humano/Materias/Automatas/MAINt.pdf]]

## Retroalimentación

Crea un comentario con `./estudiar.sh comentar`. Los comentarios se conservan fuera de esta nota para no perderlos al regenerar.
