---
origen: ia
estado: pendiente_revision_humana
perfil: estudio
materia: simulacion
tipo: observaciones
ejecucion: 20261126T135327-35a3f48e
fuentes: ["Humano/Materias/Simulación de sistemas/Etapas para seguir un proyecto de simulación..md", "Humano/Materias/Simulación de sistemas/Factores a considerar en un estudio de simulación.md"]
tags: [dos-cerebros, ia, observaciones, simulacion]
---
# Simulación de Sistemas · 02 Proyecto de simulación - etapas y factores · Observaciones

> [!warning] Propuesta de IA
> Pendiente de revisión humana. No sustituye las fuentes ni acredita dominio.

[[Humano/Estudio/simulacion/Simulación - Mapa de estudio|Mapa de estudio]] · [[Humano/Estudio/simulacion/Apuntes/Simulación - 02 Proyecto de simulación - etapas y factores|Apunte]] · [[Humano/Estudio/simulacion/Practicas/Simulación - 02 Proyecto de simulación - etapas y factores - Práctica|Práctica]] · [[Humano/Estudio/simulacion/Soluciones/Simulación - 02 Proyecto de simulación - etapas y factores - Soluciones|Soluciones]]

## Ideas clave
- Etapas: (1) formular el problema y objetivos; (2) recolectar datos y definir el modelo conceptual; (3) construir el modelo computacional; (4) **verificar** (el programa hace lo que el modelo dice); (5) **validar** (el modelo representa al sistema real); (6) diseñar experimentos; (7) ejecutar y analizar; (8) documentar e implementar.
- Factores: lenguaje o herramienta (lenguaje general, lenguaje de simulación, software como Arena o AnyLogic), **variables aleatorias** con distribuciones ajustadas a datos, **diseño de experimentos**, **tamaño de muestra** (número de réplicas) y **condiciones iniciales**.
- **Estado transitorio** (al inicio, influido por las condiciones iniciales) frente a **estable**; se descarta un periodo de calentamiento.
- Tamaño de muestra para estimar una media con error `e` y confianza `1 − α`: `n = (z_{α/2} · σ / e)²`.

## Confusiones y errores frecuentes
- Confundir verificar con validar.
- Analizar resultados incluyendo el periodo transitorio.
- Hacer una sola corrida y tomar su resultado como verdad.

## Lo que el original deja flojo
La fórmula del tamaño de muestra no aparece completa en las fotos de pizarra; la práctica usa la forma estándar.

## Conexiones
- Tema 04: validar los generadores. Tema 05: variables aleatorias.

## Autoevaluación rápida
1. ¿Qué diferencia hay entre verificación y validación?
2. ¿Qué es el periodo de calentamiento?
3. ¿Qué pasa con `n` si se quiere la mitad del error?

## Fuentes originales

- [[Humano/Materias/Simulación de sistemas/Etapas para seguir un proyecto de simulación.]]
- [[Humano/Materias/Simulación de sistemas/Factores a considerar en un estudio de simulación]]

## Retroalimentación

Crea un comentario con `./estudiar.sh comentar`. Los comentarios se conservan fuera de esta nota para no perderlos al regenerar.
