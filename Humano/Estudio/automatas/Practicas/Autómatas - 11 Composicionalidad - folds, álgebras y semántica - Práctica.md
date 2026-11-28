---
origen: ia
estado: pendiente_revision_humana
perfil: estudio
materia: automatas
tipo: practica
ejecucion: 20261126T133727-5525ad41
fuentes: ["Humano/Materias/Automatas/MAINt.pdf"]
tags: [dos-cerebros, ia, practica, automatas]
---
# Autómatas y Lenguajes Formales · 11 Composicionalidad - folds, álgebras y semántica · Práctica

> [!warning] Propuesta de IA
> Pendiente de revisión humana. No sustituye las fuentes ni acredita dominio.

[[Humano/Estudio/automatas/Autómatas - Mapa de estudio|Mapa de estudio]] · [[Humano/Estudio/automatas/Apuntes/Autómatas - 11 Composicionalidad - folds, álgebras y semántica|Apunte]] · [[Humano/Estudio/automatas/Observaciones/Autómatas - 11 Composicionalidad - folds, álgebras y semántica - Observaciones|Observaciones]] · [[Humano/Estudio/automatas/Soluciones/Autómatas - 11 Composicionalidad - folds, álgebras y semántica - Soluciones|Soluciones]]

Resuelve sin mirar el apunte. Niveles: ● recordar · ●● aplicar · ●●● analizar.

### P1 · ●● foldr
Define con `foldr`: (a) `map`; (b) `filter`; (c) `reverse` (aunque sea cuadrático).
[[Humano/Estudio/automatas/Soluciones/Autómatas - 11 Composicionalidad - folds, álgebras y semántica - Soluciones#Solución P1|Ver solución]]

### P2 · ●● Álgebra de árboles
Para `data Arbol = Hoja Int | Nodo Arbol Arbol`, escribe `foldArbol` y úsalo para sumar las hojas y calcular la altura.
[[Humano/Estudio/automatas/Soluciones/Autómatas - 11 Composicionalidad - folds, álgebras y semántica - Soluciones#Solución P2|Ver solución]]

### P3 · ●● Paréntesis
Para `data Parens = Match Parens Parens | Empty`, da las álgebras de profundidad, de ancho exterior y de concreción (volver a la cadena).
[[Humano/Estudio/automatas/Soluciones/Autómatas - 11 Composicionalidad - folds, álgebras y semántica - Soluciones#Solución P3|Ver solución]]

### P4 · ●●● Compilar a pila
Para `data Expr = Num Int | Add Expr Expr | Mul Expr Expr`, escribe con un fold un compilador a instrucciones `Push n`, `IAdd`, `IMul` y compila `2 * (3 + 4)`.
[[Humano/Estudio/automatas/Soluciones/Autómatas - 11 Composicionalidad - folds, álgebras y semántica - Soluciones#Solución P4|Ver solución]]

## Fuentes originales

- [[Humano/Materias/Automatas/MAINt.pdf]]

## Retroalimentación

Crea un comentario con `./estudiar.sh comentar`. Los comentarios se conservan fuera de esta nota para no perderlos al regenerar.
