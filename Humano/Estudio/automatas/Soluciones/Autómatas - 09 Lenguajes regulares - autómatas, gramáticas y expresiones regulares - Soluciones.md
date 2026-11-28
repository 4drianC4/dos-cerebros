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
# Autómatas y Lenguajes Formales · 09 Lenguajes regulares - autómatas, gramáticas y expresiones regulares · Soluciones

> [!warning] Propuesta de IA
> Pendiente de revisión humana. No sustituye las fuentes ni acredita dominio.

[[Humano/Estudio/automatas/Autómatas - Mapa de estudio|Mapa de estudio]] · [[Humano/Estudio/automatas/Apuntes/Autómatas - 09 Lenguajes regulares - autómatas, gramáticas y expresiones regulares|Apunte]] · [[Humano/Estudio/automatas/Observaciones/Autómatas - 09 Lenguajes regulares - autómatas, gramáticas y expresiones regulares - Observaciones|Observaciones]] · [[Humano/Estudio/automatas/Practicas/Autómatas - 09 Lenguajes regulares - autómatas, gramáticas y expresiones regulares - Práctica|Práctica]]

### Solución P1
Estados: `q0` (no se vio nada útil), `q1` (termina en `a`), `q2` (termina en `ab`, final).

| | a | b |
|---|---|---|
| →q0 | q1 | q0 |
| q1 | q1 | q2 |
| *q2 | q1 | q0 |

### Solución P2
a) `b* (a b* a b*)*`
b) `(a + b)* aa (a + b)*`
c) `(a + ba)* (ε + b)`

### Solución P3

| Estado AFD | a | b |
|---|---|---|
| →{0} | {0,1} | {0} |
| {0,1} | {0,1} | {0,2} |
| *{0,2} | {0,1} | {0} |
Es el mismo AFD de P1: el AFN «adivina» dónde empieza el `ab` final.

### Solución P4
`S → aS | bS | aA`, `A → b`.
`S ⇒ bS ⇒ baA ⇒ bab`.

## Fuentes originales

- [[Humano/Materias/Automatas/MAINt.pdf]]

## Retroalimentación

Crea un comentario con `./estudiar.sh comentar`. Los comentarios se conservan fuera de esta nota para no perderlos al regenerar.
