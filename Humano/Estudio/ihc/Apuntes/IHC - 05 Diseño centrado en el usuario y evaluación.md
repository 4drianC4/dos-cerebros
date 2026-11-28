---
origen: ia
estado: pendiente_revision_humana
perfil: estudio
materia: ihc
tipo: apunte
ejecucion: 20261126T134832-bc30aba2
fuentes: ["Humano/Materias/Interacción Humano Computador/DISEÑO CENTRADO EN EL USUARIO.md", "Humano/Materias/Interacción Humano Computador/DCU como Proceso.md"]
tags: [dos-cerebros, ia, apunte, ihc]
---
# Interacción Humano Computador · 05 Diseño centrado en el usuario y evaluación

> [!info] Apunte mejorado por IA
> Reescrito y ampliado a partir de tus apuntes originales (lista al final). Las secciones con ➕ añaden conocimiento que no estaba en clase. Pendiente de revisión humana.

[[Humano/Estudio/ihc/IHC - Mapa de estudio|Mapa de estudio]] · [[Humano/Estudio/ihc/Observaciones/IHC - 05 Diseño centrado en el usuario y evaluación - Observaciones|Observaciones]] · [[Humano/Estudio/ihc/Practicas/IHC - 05 Diseño centrado en el usuario y evaluación - Práctica|Práctica]] · [[Humano/Estudio/ihc/Soluciones/IHC - 05 Diseño centrado en el usuario y evaluación - Soluciones|Soluciones]]

## Qué es el DCU
El **diseño centrado en el usuario** puede entenderse como una **filosofía** (poner al usuario en el centro de las decisiones) y como una **metodología de desarrollo**. Se aplica a cualquier producto, pero sobre todo a los de fuerte componente tecnológico.

Es un proceso **iterativo** que implica la **participación del usuario** para lograr productos **útiles y usables**. Responde preguntas como: ¿**quién** usará el sistema?, ¿para **qué** tareas?, ¿en qué **contexto**?

**Objetivo principal:** crear productos que los usuarios consideren **útiles** (resuelven su necesidad) y **usables** (fáciles de usar).

La **usabilidad** es un concepto **central e inherente** al DCU, pero no son lo mismo: la usabilidad es un **atributo** del producto; el DCU es el **proceso** para lograrla.

> [!warning] Corrección
> El apunte dice que el DCU es un proceso «interactivo»; el término correcto es **iterativo** (se repiten ciclos de diseño y evaluación).

## Fases del DCU (ISO 9241-210) ➕
(La nota «DCU como proceso» solo conserva el título «4. Fase de evaluación».)
1. **Comprender y especificar el contexto de uso:** usuarios, tareas, entorno. Técnicas: entrevistas, observación, encuestas, **personas** (perfiles ficticios basados en datos) y escenarios.
2. **Especificar los requisitos** del usuario y de la organización.
3. **Producir soluciones de diseño:** bocetos, **prototipos** de baja fidelidad (papel) y alta fidelidad (Figma), arquitectura de información (tema 06).
4. **Evaluar el diseño** contra los requisitos, con usuarios reales: **pruebas de usabilidad**, evaluación heurística, recorrido cognitivo, cuestionarios. Si no se cumplen, se **itera** volviendo a las fases anteriores.

```
contexto → requisitos → diseño (prototipo) → evaluación ─┐
   ↑                                                       │ no cumple
   └───────────────────────────────────────────────────────┘
```

## Fase de evaluación ➕

| Método | Quién | Qué obtiene |
|---|---|---|
| Prueba de usabilidad | usuarios reales con tareas | problemas reales, tiempos, errores |
| Evaluación heurística | 3–5 expertos | violaciones de las 10 heurísticas (tema 03) |
| Recorrido cognitivo | expertos que simulan a un usuario nuevo | dificultades de aprendizaje |
| Cuestionarios (SUS) | usuarios | satisfacción comparable |
| Pruebas A/B | muchos usuarios en producción | qué versión rinde mejor |
Se detalla en la materia de Evaluación y Auditoría: [[Humano/Estudio/auditoria/Apuntes/Auditoría - 06 Pruebas de sistema, aceptación y usabilidad|pruebas de usabilidad]].

## ➕ Ejemplo de ciclo
App de turnos médicos: 1) se entrevista a pacientes mayores y recepcionistas; 2) requisito: reservar en menos de 2 minutos sin ayuda; 3) prototipo en papel con letras grandes y tres pasos; 4) 5 pacientes lo prueban: 3 no encuentran el botón de confirmar → se rediseña con un botón grande y contrastado y se vuelve a probar.

## Fuentes originales

- [[Humano/Materias/Interacción Humano Computador/DISEÑO CENTRADO EN EL USUARIO]]
- [[Humano/Materias/Interacción Humano Computador/DCU como Proceso]]

## Retroalimentación

Crea un comentario con `./estudiar.sh comentar`. Los comentarios se conservan fuera de esta nota para no perderlos al regenerar.
