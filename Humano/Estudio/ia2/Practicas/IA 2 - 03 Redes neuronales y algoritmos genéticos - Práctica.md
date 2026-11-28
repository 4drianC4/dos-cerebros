---
origen: ia
estado: pendiente_revision_humana
perfil: estudio
materia: ia2
tipo: practica
ejecucion: 20261126T134832-e86a4d44
fuentes: ["Humano/Materias/Inteligencia Artificial 2/Inteligencia Artificial.md"]
tags: [dos-cerebros, ia, practica, ia2]
---
# Inteligencia Artificial 2 · 03 Redes neuronales y algoritmos genéticos · Práctica

> [!warning] Propuesta de IA
> Pendiente de revisión humana. No sustituye las fuentes ni acredita dominio.

[[Humano/Estudio/ia2/IA 2 - Mapa de estudio|Mapa de estudio]] · [[Humano/Estudio/ia2/Apuntes/IA 2 - 03 Redes neuronales y algoritmos genéticos|Apunte]] · [[Humano/Estudio/ia2/Observaciones/IA 2 - 03 Redes neuronales y algoritmos genéticos - Observaciones|Observaciones]] · [[Humano/Estudio/ia2/Soluciones/IA 2 - 03 Redes neuronales y algoritmos genéticos - Soluciones|Soluciones]]

Resuelve sin mirar el apunte. Niveles: ● recordar · ●● aplicar · ●●● analizar.

### P1 · ●● Salida de una neurona
Entradas `x = (1, 0, 1)`, pesos `w = (0,5, −0,4, 0,3)`, sesgo `b = −0,6`. Calcula la salida con escalón (umbral 0) y con sigmoide.
[[Humano/Estudio/ia2/Soluciones/IA 2 - 03 Redes neuronales y algoritmos genéticos - Soluciones#Solución P1|Ver solución]]

### P2 · ●● Entrenar un perceptrón
Entrena un perceptrón para AND con `η = 0,5`, pesos iniciales `w₁ = w₂ = 0`, `b = 0`, escalón `ŷ = 1 si z > 0`. Haz una época con el orden (0,0), (0,1), (1,0), (1,1).
[[Humano/Estudio/ia2/Soluciones/IA 2 - 03 Redes neuronales y algoritmos genéticos - Soluciones#Solución P2|Ver solución]]

### P3 · ●● XOR
Explica gráficamente por qué un perceptrón no aprende XOR y cómo lo resuelve una red con una capa oculta.
[[Humano/Estudio/ia2/Soluciones/IA 2 - 03 Redes neuronales y algoritmos genéticos - Soluciones#Solución P3|Ver solución]]

### P4 · ●● Ruleta
Maximizar `f(x) = x²` con población `x = 13, 24, 8, 19`. Calcula la aptitud y la probabilidad de selección por ruleta de cada individuo.
[[Humano/Estudio/ia2/Soluciones/IA 2 - 03 Redes neuronales y algoritmos genéticos - Soluciones#Solución P4|Ver solución]]

### P5 · ●●● Cruce y mutación
Con codificación de 5 bits, cruza 13 y 24 en el punto 2 (después del segundo bit) y aplica una mutación en el último bit del primer hijo. ¿Mejoró la aptitud?
[[Humano/Estudio/ia2/Soluciones/IA 2 - 03 Redes neuronales y algoritmos genéticos - Soluciones#Solución P5|Ver solución]]

## Fuentes originales

- [[Humano/Materias/Inteligencia Artificial 2/Inteligencia Artificial]]

## Retroalimentación

Crea un comentario con `./estudiar.sh comentar`. Los comentarios se conservan fuera de esta nota para no perderlos al regenerar.
