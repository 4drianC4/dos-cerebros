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
# Autómatas y Lenguajes Formales · 07 Combinadores de análisis sintáctico · Práctica

> [!warning] Propuesta de IA
> Pendiente de revisión humana. No sustituye las fuentes ni acredita dominio.

[[Humano/Estudio/automatas/Autómatas - Mapa de estudio|Mapa de estudio]] · [[Humano/Estudio/automatas/Apuntes/Autómatas - 07 Combinadores de análisis sintáctico|Apunte]] · [[Humano/Estudio/automatas/Observaciones/Autómatas - 07 Combinadores de análisis sintáctico - Observaciones|Observaciones]] · [[Humano/Estudio/automatas/Soluciones/Autómatas - 07 Combinadores de análisis sintáctico - Soluciones|Soluciones]]

Resuelve sin mirar el apunte. Niveles: ● recordar · ●● aplicar · ●●● analizar.

### P1 · ● El tipo Parser
Explica cada parte de `Parser s a = [s] -> [(a, [s])]`. ¿Por qué una **lista** de resultados?
[[Humano/Estudio/automatas/Soluciones/Autómatas - 07 Combinadores de análisis sintáctico - Soluciones#Solución P1|Ver solución]]

### P2 · ●● Elementales
Calcula: (a) `symbol 'a' "abc"`; (b) `symbol 'a' "bc"`; (c) `succeed 1 "xy"`; (d) `(symbol 'a' <|> symbol 'b') "bz"`.
[[Humano/Estudio/automatas/Soluciones/Autómatas - 07 Combinadores de análisis sintáctico - Soluciones#Solución P2|Ver solución]]

### P3 · ●● Secuencia
Calcula `((\x y -> [x, y]) <$> symbol 'a' <*> symbol 'b') "abc"`.
[[Humano/Estudio/automatas/Soluciones/Autómatas - 07 Combinadores de análisis sintáctico - Soluciones#Solución P3|Ver solución]]

### P4 · ●●● De gramática a analizador
Escribe un analizador para `P → ( P ) P | ε` que devuelva la profundidad máxima de anidamiento.
[[Humano/Estudio/automatas/Soluciones/Autómatas - 07 Combinadores de análisis sintáctico - Soluciones#Solución P4|Ver solución]]

### P5 · ●● Entrada completa
Escribe `parseCompleto :: Parser s a -> [s] -> [a]`, que devuelve solo los resultados que consumieron toda la entrada.
[[Humano/Estudio/automatas/Soluciones/Autómatas - 07 Combinadores de análisis sintáctico - Soluciones#Solución P5|Ver solución]]

## Fuentes originales

- [[Humano/Materias/Automatas/MAINt.pdf]]

## Retroalimentación

Crea un comentario con `./estudiar.sh comentar`. Los comentarios se conservan fuera de esta nota para no perderlos al regenerar.
