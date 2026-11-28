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
# Inteligencia Artificial 2 · 03 Redes neuronales y algoritmos genéticos · Observaciones

> [!warning] Propuesta de IA
> Pendiente de revisión humana. No sustituye las fuentes ni acredita dominio.

[[Humano/Estudio/ia2/IA 2 - Mapa de estudio|Mapa de estudio]] · [[Humano/Estudio/ia2/Apuntes/IA 2 - 03 Redes neuronales y algoritmos genéticos|Apunte]] · [[Humano/Estudio/ia2/Practicas/IA 2 - 03 Redes neuronales y algoritmos genéticos - Práctica|Práctica]] · [[Humano/Estudio/ia2/Soluciones/IA 2 - 03 Redes neuronales y algoritmos genéticos - Soluciones|Soluciones]]

## Ideas clave
- **Neurona artificial:** suma ponderada de entradas más un sesgo, seguida de una **función de activación** (escalón, sigmoide, ReLU).
- **Perceptrón:** una neurona con escalón; aprende con `wᵢ ← wᵢ + η (y − ŷ) xᵢ`. Solo separa clases **linealmente separables** (no puede con XOR).
- **Redes multicapa** con activaciones no lineales aproximan funciones complejas; se entrenan con **retropropagación** (regla de la cadena + descenso por gradiente).
- **Algoritmo genético:** población de soluciones codificadas (cromosomas), **aptitud**, **selección** (ruleta, torneo), **cruce** y **mutación**, repetidos por generaciones.

## Confusiones y errores frecuentes
- Pensar que un perceptrón de una capa resuelve XOR.
- Olvidar el sesgo (bias) en el cálculo de la neurona.
- En la ruleta, usar la aptitud sin normalizar por la suma total.
- Creer que el algoritmo genético garantiza el óptimo global.

## Lo que el original deja flojo
Ampliación del apunte. Los cálculos con números ayudan a fijar las fórmulas.

## Conexiones
- Tema 06: deep learning = redes con muchas capas.
- Algoritmos, temas 05 y 07: los genéticos son una búsqueda heurística, como alternativa al backtracking.

## Autoevaluación rápida
1. ¿Por qué el perceptrón no aprende XOR?
2. ¿Qué hace la función de activación?
3. ¿Para qué sirve la mutación?

## Fuentes originales

- [[Humano/Materias/Inteligencia Artificial 2/Inteligencia Artificial]]

## Retroalimentación

Crea un comentario con `./estudiar.sh comentar`. Los comentarios se conservan fuera de esta nota para no perderlos al regenerar.
