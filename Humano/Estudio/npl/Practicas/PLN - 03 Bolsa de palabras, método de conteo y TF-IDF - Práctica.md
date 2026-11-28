---
origen: ia
estado: pendiente_revision_humana
perfil: estudio
materia: npl
tipo: practica
ejecucion: 20261126T134833-09fdfbf6
fuentes: ["Humano/Materias/NPL/Teoría.md"]
tags: [dos-cerebros, ia, practica, npl]
---
# Procesamiento de Lenguaje Natural · 03 Bolsa de palabras, método de conteo y TF-IDF · Práctica

> [!warning] Propuesta de IA
> Pendiente de revisión humana. No sustituye las fuentes ni acredita dominio.

[[Humano/Estudio/npl/PLN - Mapa de estudio|Mapa de estudio]] · [[Humano/Estudio/npl/Apuntes/PLN - 03 Bolsa de palabras, método de conteo y TF-IDF|Apunte]] · [[Humano/Estudio/npl/Observaciones/PLN - 03 Bolsa de palabras, método de conteo y TF-IDF - Observaciones|Observaciones]] · [[Humano/Estudio/npl/Soluciones/PLN - 03 Bolsa de palabras, método de conteo y TF-IDF - Soluciones|Soluciones]]

Resuelve sin mirar el apunte. Niveles: ● recordar · ●● aplicar · ●●● analizar.

### P1 · ●● Matriz de conteo
Documentos: d1 «el gato come», d2 «el perro come», d3 «el gato duerme». Construye el vocabulario y la matriz de conteo.
[[Humano/Estudio/npl/Soluciones/PLN - 03 Bolsa de palabras, método de conteo y TF-IDF - Soluciones#Solución P1|Ver solución]]

### P2 · ●● TF-IDF
Con los documentos de P1, TF = conteo bruto e IDF = `log₁₀(N / df)`, calcula el vector TF-IDF de d1 y de d2.
[[Humano/Estudio/npl/Soluciones/PLN - 03 Bolsa de palabras, método de conteo y TF-IDF - Soluciones#Solución P2|Ver solución]]

### P3 · ●● Orden
Muestra dos frases con significados opuestos que tengan el mismo vector BoW.
[[Humano/Estudio/npl/Soluciones/PLN - 03 Bolsa de palabras, método de conteo y TF-IDF - Soluciones#Solución P3|Ver solución]]

### P4 · ●●● Buscador
Con la consulta «gato come», ¿qué documento de P1 es más similar según el coseno sobre los vectores TF-IDF? Explica el resultado.
[[Humano/Estudio/npl/Soluciones/PLN - 03 Bolsa de palabras, método de conteo y TF-IDF - Soluciones#Solución P4|Ver solución]]

## Fuentes originales

- [[Humano/Materias/NPL/Teoría]]

## Retroalimentación

Crea un comentario con `./estudiar.sh comentar`. Los comentarios se conservan fuera de esta nota para no perderlos al regenerar.
