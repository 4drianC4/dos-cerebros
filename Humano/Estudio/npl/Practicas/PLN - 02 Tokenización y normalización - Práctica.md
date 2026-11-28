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
# Procesamiento de Lenguaje Natural · 02 Tokenización y normalización · Práctica

> [!warning] Propuesta de IA
> Pendiente de revisión humana. No sustituye las fuentes ni acredita dominio.

[[Humano/Estudio/npl/PLN - Mapa de estudio|Mapa de estudio]] · [[Humano/Estudio/npl/Apuntes/PLN - 02 Tokenización y normalización|Apunte]] · [[Humano/Estudio/npl/Observaciones/PLN - 02 Tokenización y normalización - Observaciones|Observaciones]] · [[Humano/Estudio/npl/Soluciones/PLN - 02 Tokenización y normalización - Soluciones|Soluciones]]

Resuelve sin mirar el apunte. Niveles: ● recordar · ●● aplicar · ●●● analizar.

### P1 · ●● Pipeline
Aplica minúsculas, tokenización por palabras y eliminación de signos y stopwords (`el, la, de, en, y, a, los`) a: «Los estudiantes de la UMSA llegaron a la Biblioteca y estudiaron en grupo.»
[[Humano/Estudio/npl/Soluciones/PLN - 02 Tokenización y normalización - Soluciones#Solución P1|Ver solución]]

### P2 · ●● Stemming y lematización
Da el resultado aproximado de stemming y de lematización para: corriendo, corrieron, mejores, estudiantes, fue.
[[Humano/Estudio/npl/Soluciones/PLN - 02 Tokenización y normalización - Soluciones#Solución P2|Ver solución]]

### P3 · ●● N-gramas
Escribe los bigramas y trigramas de «el gato no come pescado». ¿Cuántos hay de cada uno?
[[Humano/Estudio/npl/Soluciones/PLN - 02 Tokenización y normalización - Soluciones#Solución P3|Ver solución]]

### P4 · ●●● Decisiones según la tarea
Para (a) un clasificador de temas de noticias y (b) un analizador de sentimiento de reseñas, decide si quitas stopwords, si usas n-gramas y si lematizas. Justifica.
[[Humano/Estudio/npl/Soluciones/PLN - 02 Tokenización y normalización - Soluciones#Solución P4|Ver solución]]

## Fuentes originales

- [[Humano/Materias/NPL/Teoría]]

## Retroalimentación

Crea un comentario con `./estudiar.sh comentar`. Los comentarios se conservan fuera de esta nota para no perderlos al regenerar.
