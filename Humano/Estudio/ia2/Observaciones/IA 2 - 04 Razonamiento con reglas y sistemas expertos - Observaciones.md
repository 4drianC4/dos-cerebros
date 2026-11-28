---
origen: ia
estado: pendiente_revision_humana
perfil: estudio
materia: ia2
tipo: observaciones
ejecucion: 20261126T134832-e86a4d44
fuentes: ["Humano/Materias/Inteligencia Artificial 2/Inteligencia Artificial.md"]
tags: [dos-cerebros, ia, observaciones, ia2]
---
# Inteligencia Artificial 2 · 04 Razonamiento con reglas y sistemas expertos · Observaciones

> [!warning] Propuesta de IA
> Pendiente de revisión humana. No sustituye las fuentes ni acredita dominio.

[[Humano/Estudio/ia2/IA 2 - Mapa de estudio|Mapa de estudio]] · [[Humano/Estudio/ia2/Apuntes/IA 2 - 04 Razonamiento con reglas y sistemas expertos|Apunte]] · [[Humano/Estudio/ia2/Practicas/IA 2 - 04 Razonamiento con reglas y sistemas expertos - Práctica|Práctica]] · [[Humano/Estudio/ia2/Soluciones/IA 2 - 04 Razonamiento con reglas y sistemas expertos - Soluciones|Soluciones]]

## Ideas clave
- Las reglas `SI condiciones ENTONCES conclusión` son **cláusulas de Horn** (a lo sumo un literal positivo), que permiten inferencia eficiente.
- **Encadenamiento hacia adelante:** de los hechos a las conclusiones (dirigido por datos). **Hacia atrás:** de la meta a los hechos que la prueban (dirigido por objetivos, como Prolog).
- Un **sistema experto** tiene base de conocimiento (reglas), base de hechos (memoria de trabajo), **motor de inferencia**, módulo de explicación e interfaz; lo construye un **ingeniero del conocimiento** con expertos.
- **Mantenimiento de la verdad (TMS):** cuando un hecho se retira, se retiran también las conclusiones que dependían de él (razonamiento no monótono).

## Confusiones y errores frecuentes
- Confundir hacia adelante (genera todo lo deducible) con hacia atrás (solo lo necesario para la meta).
- Olvidar la **resolución de conflictos** cuando varias reglas aplican a la vez (prioridad, especificidad, recencia).
- Pensar que un sistema experto aprende solo: tradicionalmente su conocimiento se escribe a mano.

## Lo que el original deja flojo
Ampliación del apunte. Practica las dos estrategias de encadenamiento con la misma base.

## Conexiones
- Estructura 2-2025, tema 12: Prolog usa encadenamiento hacia atrás.
- Tema 05: cuando las reglas son inciertas, se pasa a probabilidad.

## Autoevaluación rápida
1. ¿Qué es una cláusula de Horn?
2. ¿Cuándo conviene el encadenamiento hacia atrás?
3. Nombra los componentes de un sistema experto.

## Fuentes originales

- [[Humano/Materias/Inteligencia Artificial 2/Inteligencia Artificial]]

## Retroalimentación

Crea un comentario con `./estudiar.sh comentar`. Los comentarios se conservan fuera de esta nota para no perderlos al regenerar.
