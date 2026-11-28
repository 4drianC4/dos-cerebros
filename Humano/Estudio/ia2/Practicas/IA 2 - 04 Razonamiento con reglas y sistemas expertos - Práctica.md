---
origen: ia
estado: pendiente_revision_humana
perfil: estudio
materia: ia2
tipo: practica
ejecucion: 20261126T134832-e86a4d44
fuentes: ["Humano/Materias/Inteligencia Artificial 2/Inteligencia Artificial.md"]
tags: [dos-cerebros, ia, practica, ia2]
---
# Inteligencia Artificial 2 · 04 Razonamiento con reglas y sistemas expertos · Práctica

> [!warning] Propuesta de IA
> Pendiente de revisión humana. No sustituye las fuentes ni acredita dominio.

[[Humano/Estudio/ia2/IA 2 - Mapa de estudio|Mapa de estudio]] · [[Humano/Estudio/ia2/Apuntes/IA 2 - 04 Razonamiento con reglas y sistemas expertos|Apunte]] · [[Humano/Estudio/ia2/Observaciones/IA 2 - 04 Razonamiento con reglas y sistemas expertos - Observaciones|Observaciones]] · [[Humano/Estudio/ia2/Soluciones/IA 2 - 04 Razonamiento con reglas y sistemas expertos - Soluciones|Soluciones]]

Resuelve sin mirar el apunte. Niveles: ● recordar · ●● aplicar · ●●● analizar.

### P1 · ●● Hacia adelante
Reglas: R1 `fiebre ∧ tos → gripe`; R2 `gripe ∧ dolor_muscular → reposo`; R3 `fiebre ∧ manchas → sarampion`; R4 `sarampion → aislamiento`. Hechos: `fiebre, tos, dolor_muscular`. Aplica encadenamiento hacia adelante y da todo lo que se deduce.
[[Humano/Estudio/ia2/Soluciones/IA 2 - 04 Razonamiento con reglas y sistemas expertos - Soluciones#Solución P1|Ver solución]]

### P2 · ●● Hacia atrás
Con las reglas y hechos de P1, ¿se puede probar `reposo` con encadenamiento hacia atrás? ¿Y `aislamiento`? Muestra el árbol de metas.
[[Humano/Estudio/ia2/Soluciones/IA 2 - 04 Razonamiento con reglas y sistemas expertos - Soluciones#Solución P2|Ver solución]]

### P3 · ●● Horn
¿Cuáles son cláusulas de Horn? (a) `¬a ∨ ¬b ∨ c`; (b) `a ∨ b`; (c) `¬a ∨ ¬b`; (d) `c`.
[[Humano/Estudio/ia2/Soluciones/IA 2 - 04 Razonamiento con reglas y sistemas expertos - Soluciones#Solución P3|Ver solución]]

### P4 · ●●● Sistema experto
Diseña un sistema experto pequeño para recomendar una carrera universitaria: componentes, cuatro reglas, una pregunta al usuario y una explicación que daría.
[[Humano/Estudio/ia2/Soluciones/IA 2 - 04 Razonamiento con reglas y sistemas expertos - Soluciones#Solución P4|Ver solución]]

## Fuentes originales

- [[Humano/Materias/Inteligencia Artificial 2/Inteligencia Artificial]]

## Retroalimentación

Crea un comentario con `./estudiar.sh comentar`. Los comentarios se conservan fuera de esta nota para no perderlos al regenerar.
