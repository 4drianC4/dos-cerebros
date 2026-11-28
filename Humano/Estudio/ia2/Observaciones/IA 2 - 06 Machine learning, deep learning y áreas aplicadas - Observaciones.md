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
# Inteligencia Artificial 2 · 06 Machine learning, deep learning y áreas aplicadas · Observaciones

> [!warning] Propuesta de IA
> Pendiente de revisión humana. No sustituye las fuentes ni acredita dominio.

[[Humano/Estudio/ia2/IA 2 - Mapa de estudio|Mapa de estudio]] · [[Humano/Estudio/ia2/Apuntes/IA 2 - 06 Machine learning, deep learning y áreas aplicadas|Apunte]] · [[Humano/Estudio/ia2/Practicas/IA 2 - 06 Machine learning, deep learning y áreas aplicadas - Práctica|Práctica]] · [[Humano/Estudio/ia2/Soluciones/IA 2 - 06 Machine learning, deep learning y áreas aplicadas - Soluciones|Soluciones]]

## Ideas clave
- **Machine learning:** algoritmos que aprenden de datos (supervisado, no supervisado, refuerzo). Flujo: datos → preparación → entrenamiento → **validación** → prueba → despliegue.
- **Sobreajuste:** el modelo memoriza el entrenamiento y generaliza mal; se combate con más datos, regularización, validación cruzada y modelos más simples.
- Métricas de clasificación: **exactitud**, **precisión** `TP/(TP+FP)`, **exhaustividad** (recall) `TP/(TP+FN)` y **F1** (media armónica).
- **Deep learning:** redes con muchas capas que aprenden representaciones: **CNN** (imágenes), **RNN/LSTM** y **transformers** (secuencias y lenguaje).
- Áreas: visión artificial, PLN, robótica. Riesgos: sesgo, privacidad, explicabilidad, uso indebido.

## Confusiones y errores frecuentes
- Evaluar con los mismos datos de entrenamiento.
- Usar la exactitud con clases muy desbalanceadas (un modelo que siempre dice «no fraude» tiene 99 %).
- Confundir precisión con exactitud.

## Lo que el original deja flojo
Ampliación del apunte; la idea para el proyecto del curso es una propuesta, no un requisito del docente.

## Conexiones
- Temas 02–03: fundamentos del aprendizaje y de las redes.
- PLN: embeddings y modelos de lenguaje. Robótica: percepción y control.

## Autoevaluación rápida
1. ¿Qué es el sobreajuste?
2. ¿Cuándo importa más el recall que la precisión?
3. ¿Qué tipo de red se usa para imágenes?

## Fuentes originales

- [[Humano/Materias/Inteligencia Artificial 2/Inteligencia Artificial]]

## Retroalimentación

Crea un comentario con `./estudiar.sh comentar`. Los comentarios se conservan fuera de esta nota para no perderlos al regenerar.
