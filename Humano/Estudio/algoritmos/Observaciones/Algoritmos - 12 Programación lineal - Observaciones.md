---
origen: ia
estado: pendiente_revision_humana
perfil: estudio
materia: algoritmos
tipo: observaciones
ejecucion: 20261126T133726-e8e45184
fuentes: ["Humano/Materias/Algoritmos/Practica para parciales/Practica tercer parcial/5. Informe de Briefing Fundamentos y Aplicación de la Programación Lineal.md", "Humano/Materias/Algoritmos/Practica para parciales/Practica tercer parcial/6. Guía de Estudio Fundamentos de la Programación Lineal.md"]
tags: [dos-cerebros, ia, observaciones, algoritmos]
---
# Algoritmos Avanzados · 12 Programación lineal · Observaciones

> [!warning] Propuesta de IA
> Pendiente de revisión humana. No sustituye las fuentes ni acredita dominio.

[[Humano/Estudio/algoritmos/Algoritmos - Mapa de estudio|Mapa de estudio]] · [[Humano/Estudio/algoritmos/Apuntes/Algoritmos - 12 Programación lineal|Apunte]] · [[Humano/Estudio/algoritmos/Practicas/Algoritmos - 12 Programación lineal - Práctica|Práctica]] · [[Humano/Estudio/algoritmos/Soluciones/Algoritmos - 12 Programación lineal - Soluciones|Soluciones]]

## Ideas clave
- Un modelo de PL tiene **variables de decisión**, una **función objetivo lineal** (maximizar o minimizar) y **restricciones lineales** (más no negatividad).
- La **región factible** es un polígono convexo (poliedro); si existe óptimo, hay uno en un **vértice**.
- Método gráfico: dibujar restricciones, identificar vértices, evaluar `z` en cada uno (o desplazar la recta de nivel).
- **Simplex:** recorre vértices adyacentes mejorando `z` hasta que ningún movimiento mejora. Requiere forma estándar (variables de **holgura**).
- Casos especiales: **infactible** (región vacía), **no acotado**, **óptimos múltiples** (la recta objetivo es paralela a un lado).

## Confusiones y errores frecuentes
- Evaluar `z` en puntos interiores: el óptimo está en la frontera.
- Olvidar la no negatividad al dibujar.
- Plantear como lineal un modelo con productos de variables o variables enteras sin aclararlo (eso es PL entera).

## Lo que el original deja flojo
Los apuntes dan la idea y aplicaciones; el apunte añadió un ejemplo resuelto. Practica también la formulación a partir de un enunciado.

## Conexiones
- Tema 10: flujo máximo como PL. Tema 05: ramificación y poda para PL entera.
- BI y Big Data / Simulación: optimización de recursos.

## Autoevaluación rápida
1. ¿Por qué el óptimo está en un vértice?
2. ¿Qué es una variable de holgura?
3. ¿Cómo se reconoce gráficamente un problema no acotado?

## Fuentes originales

- [[Humano/Materias/Algoritmos/Practica para parciales/Practica tercer parcial/5. Informe de Briefing Fundamentos y Aplicación de la Programación Lineal]]
- [[Humano/Materias/Algoritmos/Practica para parciales/Practica tercer parcial/6. Guía de Estudio Fundamentos de la Programación Lineal]]

## Retroalimentación

Crea un comentario con `./estudiar.sh comentar`. Los comentarios se conservan fuera de esta nota para no perderlos al regenerar.
