---
origen: ia
estado: pendiente_revision_humana
perfil: estudio
materia: automatas
tipo: observaciones
ejecucion: 20261126T133319-7c502b23
fuentes: ["Humano/Materias/Automatas/Gramáticas libres de contexto.md", "Humano/Materias/Automatas/primer parcial revisión/Drawing 2025-10-20 00.46.31.excalidraw.md", "Humano/Materias/Automatas/MAINt.pdf"]
tags: [dos-cerebros, ia, observaciones, automatas]
---
# Autómatas y Lenguajes Formales · 05 Transformaciones de gramáticas · Observaciones

> [!warning] Propuesta de IA
> Pendiente de revisión humana. No sustituye las fuentes ni acredita dominio.

[[Humano/Estudio/automatas/Autómatas - Mapa de estudio|Mapa de estudio]] · [[Humano/Estudio/automatas/Apuntes/Autómatas - 05 Transformaciones de gramáticas|Apunte]] · [[Humano/Estudio/automatas/Practicas/Autómatas - 05 Transformaciones de gramáticas - Práctica|Práctica]] · [[Humano/Estudio/automatas/Soluciones/Autómatas - 05 Transformaciones de gramáticas - Soluciones|Soluciones]]

## Ideas clave
- Las transformaciones cambian las reglas **sin cambiar el lenguaje**, para que la gramática sirva a un analizador descendente.
- **Factorización a la izquierda:** `A → αβ | αγ` pasa a `A → αZ`, `Z → β | γ`. Evita tener que adivinar la alternativa.
- **Eliminación de la recursión a la izquierda directa:** `A → Aα | β` pasa a `A → βR`, `R → αR | ε` (o `A → β | βR`, `R → α | αR`). Evita que el analizador descendente entre en un bucle infinito.
- Otras: eliminar reglas inútiles, sustituir no terminales, introducir prioridades.

## Confusiones y errores frecuentes
- Olvidar el caso de **cero repeticiones** al eliminar la recursión (perder `β` sola).
- Reutilizar un no terminal existente como auxiliar en lugar de crear uno nuevo.
- Cambiar un terminal por un no terminal sin justificarlo: en la revisión del primer parcial, `bbCB` frente a `bbcB` no son equivalentes.

## Lo que el original deja flojo
La revisión del parcial muestra un paso sin regla que lo justifique; el apunte lo marca. Practica ambas transformaciones con varios niveles.

## Conexiones
- Tema 07: los combinadores no admiten recursión a la izquierda.
- Tema 08: `chainl` resuelve la asociatividad izquierda sin escribir recursión a la izquierda.

## Autoevaluación rápida
1. ¿Por qué un analizador descendente no admite `A → Aα`?
2. Factoriza `S → if E then S | if E then S else S`.
3. ¿Qué lenguaje genera `A → Ab | a`?

## Fuentes originales

- [[Humano/Materias/Automatas/Gramáticas libres de contexto]]
- [[Humano/Materias/Automatas/primer parcial revisión/Drawing 2025-10-20 00.46.31.excalidraw]]
- [[Humano/Materias/Automatas/MAINt.pdf]]

## Retroalimentación

Crea un comentario con `./estudiar.sh comentar`. Los comentarios se conservan fuera de esta nota para no perderlos al regenerar.
