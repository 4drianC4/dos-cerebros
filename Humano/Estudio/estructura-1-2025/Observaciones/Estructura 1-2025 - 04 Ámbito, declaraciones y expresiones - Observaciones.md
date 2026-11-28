---
origen: ia
estado: pendiente_revision_humana
perfil: estudio
materia: estructura-1-2025
tipo: observaciones
ejecucion: 20261126T134048-0b37722f
fuentes: ["Humano/Materias/Estructura y Semantica/Apuntes de clases.md", "Humano/Materias/Estructura y Semantica/CAP3..md"]
tags: [dos-cerebros, ia, observaciones, estructura-1-2025]
---
# Estructura y Semántica 1/2025 · 04 Ámbito, declaraciones y expresiones · Observaciones

> [!warning] Propuesta de IA
> Pendiente de revisión humana. No sustituye las fuentes ni acredita dominio.

[[Humano/Estudio/estructura-1-2025/Estructura 1-2025 - Mapa de estudio|Mapa de estudio]] · [[Humano/Estudio/estructura-1-2025/Apuntes/Estructura 1-2025 - 04 Ámbito, declaraciones y expresiones|Apunte]] · [[Humano/Estudio/estructura-1-2025/Practicas/Estructura 1-2025 - 04 Ámbito, declaraciones y expresiones - Práctica|Práctica]] · [[Humano/Estudio/estructura-1-2025/Soluciones/Estructura 1-2025 - 04 Ámbito, declaraciones y expresiones - Soluciones|Soluciones]]

## Ideas clave
- **Ámbito estático:** los identificadores libres se resuelven según la estructura **textual** del programa. **Dinámico:** según la cadena de **llamadas** en ejecución.
- Una **declaración** liga identificadores a entidades; puede ser simple, colateral, secuencial o recursiva.
- Un **bloque** delimita el ámbito de sus declaraciones; una declaración interna oculta a la externa del mismo nombre.
- Una **expresión** produce un valor; puede tener **efectos colaterales** si además cambia el estado.
- Con efectos colaterales y orden de evaluación no especificado, el resultado puede ser **no determinista**.

## Confusiones y errores frecuentes
- Resolver el ámbito dinámico por la posición textual de la llamada.
- Suponer que `f(x) + g(x)` se evalúa siempre de izquierda a derecha.
- Confundir parámetro formal y actual.

## Lo que el original deja flojo
El tema cierra con parámetros, que en Estructura 2-2025 se estudian en detalle (tema 08). Aquí basta distinguir formales de actuales y el paso por valor del paso por referencia.

## Conexiones
- Estructura 2-2025, temas 04–09.
- Tema 02: los efectos colaterales reducen la legibilidad y la fiabilidad.

## Autoevaluación rápida
1. ¿Qué imprime una función que usa una variable global ocultada en quien la llama, con ámbito estático?
2. ¿Qué es un efecto colateral?
3. ¿Por qué el efecto colateral puede producir no determinismo?

## Fuentes originales

- [[Humano/Materias/Estructura y Semantica/Apuntes de clases]]
- [[Humano/Materias/Estructura y Semantica/CAP3.]]

## Retroalimentación

Crea un comentario con `./estudiar.sh comentar`. Los comentarios se conservan fuera de esta nota para no perderlos al regenerar.
