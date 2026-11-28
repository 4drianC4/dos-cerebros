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
# Procesamiento de Lenguaje Natural · 01 Representar texto con vectores · Práctica

> [!warning] Propuesta de IA
> Pendiente de revisión humana. No sustituye las fuentes ni acredita dominio.

[[Humano/Estudio/npl/PLN - Mapa de estudio|Mapa de estudio]] · [[Humano/Estudio/npl/Apuntes/PLN - 01 Representar texto con vectores|Apunte]] · [[Humano/Estudio/npl/Observaciones/PLN - 01 Representar texto con vectores - Observaciones|Observaciones]] · [[Humano/Estudio/npl/Soluciones/PLN - 01 Representar texto con vectores - Soluciones|Soluciones]]

Resuelve sin mirar el apunte. Niveles: ● recordar · ●● aplicar · ●●● analizar.

### P1 · ●● One-hot
Con el vocabulario `[gato, perro, come, duerme]`, escribe los vectores one-hot de cada palabra. ¿Cuál es la similitud del coseno entre «gato» y «perro»?
[[Humano/Estudio/npl/Soluciones/PLN - 01 Representar texto con vectores - Soluciones#Solución P1|Ver solución]]

### P2 · ●● Coseno
Calcula la similitud del coseno entre `a = (1, 2, 0)` y `b = (2, 1, 1)`, y entre `a` y `c = (2, 4, 0)`.
[[Humano/Estudio/npl/Soluciones/PLN - 01 Representar texto con vectores - Soluciones#Solución P2|Ver solución]]

### P3 · ●● Coseno o euclidiana
Un documento A tiene los conteos `(1, 1, 0)` y un documento B, diez veces más largo, `(10, 10, 0)`. Calcula la distancia euclidiana y el coseno. ¿Cuál refleja mejor que tratan el mismo tema?
[[Humano/Estudio/npl/Soluciones/PLN - 01 Representar texto con vectores - Soluciones#Solución P3|Ver solución]]

### P4 · ●●● Dispersa o densa
Compara una representación de conteos con un vocabulario de 50 000 palabras y un embedding de 300 dimensiones: tamaño, significado y palabras fuera del vocabulario.
[[Humano/Estudio/npl/Soluciones/PLN - 01 Representar texto con vectores - Soluciones#Solución P4|Ver solución]]

## Fuentes originales

- [[Humano/Materias/NPL/Teoría]]

## Retroalimentación

Crea un comentario con `./estudiar.sh comentar`. Los comentarios se conservan fuera de esta nota para no perderlos al regenerar.
