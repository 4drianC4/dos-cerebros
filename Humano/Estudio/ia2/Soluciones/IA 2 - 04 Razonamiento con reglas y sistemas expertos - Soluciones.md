---
origen: ia
estado: pendiente_revision_humana
perfil: estudio
materia: ia2
tipo: soluciones
ejecucion: 20261126T134832-e86a4d44
fuentes: ["Humano/Materias/Inteligencia Artificial 2/Inteligencia Artificial.md"]
tags: [dos-cerebros, ia, soluciones, ia2]
---
# Inteligencia Artificial 2 · 04 Razonamiento con reglas y sistemas expertos · Soluciones

> [!warning] Propuesta de IA
> Pendiente de revisión humana. No sustituye las fuentes ni acredita dominio.

[[Humano/Estudio/ia2/IA 2 - Mapa de estudio|Mapa de estudio]] · [[Humano/Estudio/ia2/Apuntes/IA 2 - 04 Razonamiento con reglas y sistemas expertos|Apunte]] · [[Humano/Estudio/ia2/Observaciones/IA 2 - 04 Razonamiento con reglas y sistemas expertos - Observaciones|Observaciones]] · [[Humano/Estudio/ia2/Practicas/IA 2 - 04 Razonamiento con reglas y sistemas expertos - Práctica|Práctica]]

### Solución P1
- R1 dispara (fiebre, tos) → `gripe`.
- R2 dispara (gripe, dolor_muscular) → `reposo`.
- R3 no (falta `manchas`); R4 no.
Hechos finales: `fiebre, tos, dolor_muscular, gripe, reposo`.

### Solución P2
`reposo` ← R2: necesita `gripe` y `dolor_muscular` (hecho). `gripe` ← R1: `fiebre` y `tos` (hechos). **Probado.**
`aislamiento` ← R4: `sarampion` ← R3: `fiebre` (hecho) y `manchas` (no está y ninguna regla lo concluye). **No se puede probar.**

### Solución P3
a) Sí (un positivo, `c`): equivale a `a ∧ b → c`. b) No (dos positivos). c) Sí (ninguno positivo: restricción). d) Sí (hecho).

### Solución P4
- Componentes: base de reglas, memoria de trabajo con las respuestas, motor hacia atrás, explicación, interfaz de preguntas.
- Reglas: `gusta_matematicas ∧ gusta_computadoras → informatica`; `gusta_biologia ∧ quiere_ayudar → medicina`; `gusta_dibujo ∧ gusta_matematicas → arquitectura`; `gusta_leyes ∧ buena_oratoria → derecho`.
- Pregunta: «¿Te gustan las matemáticas? (sí/no)».
- Explicación: «Recomiendo Informática porque respondiste que te gustan las matemáticas y las computadoras (regla 1).»

## Fuentes originales

- [[Humano/Materias/Inteligencia Artificial 2/Inteligencia Artificial]]

## Retroalimentación

Crea un comentario con `./estudiar.sh comentar`. Los comentarios se conservan fuera de esta nota para no perderlos al regenerar.
