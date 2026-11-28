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
# Procesamiento de Lenguaje Natural · 04 Embeddings y modelos de lenguaje · Práctica

> [!warning] Propuesta de IA
> Pendiente de revisión humana. No sustituye las fuentes ni acredita dominio.

[[Humano/Estudio/npl/PLN - Mapa de estudio|Mapa de estudio]] · [[Humano/Estudio/npl/Apuntes/PLN - 04 Embeddings y modelos de lenguaje|Apunte]] · [[Humano/Estudio/npl/Observaciones/PLN - 04 Embeddings y modelos de lenguaje - Observaciones|Observaciones]] · [[Humano/Estudio/npl/Soluciones/PLN - 04 Embeddings y modelos de lenguaje - Soluciones|Soluciones]]

Resuelve sin mirar el apunte. Niveles: ● recordar · ●● aplicar · ●●● analizar.

### P1 · ●● Analogías
Con los embeddings de dos dimensiones `rey = (5, 5)`, `hombre = (4, 1)`, `mujer = (4, 3)` y `reina = (5, 7)`, calcula `rey − hombre + mujer` y comprueba qué palabra está más cerca.
[[Humano/Estudio/npl/Soluciones/PLN - 04 Embeddings y modelos de lenguaje - Soluciones#Solución P1|Ver solución]]

### P2 · ●● Modelo de bigramas
Corpus: «el gato come», «el perro come», «el gato duerme» (con marcas de inicio `<s>` y fin `</s>`). Estima `P(gato | el)`, `P(come | gato)` y la probabilidad de la oración «el gato come».
[[Humano/Estudio/npl/Soluciones/PLN - 04 Embeddings y modelos de lenguaje - Soluciones#Solución P2|Ver solución]]

### P3 · ●● Polisemia
Explica qué vector asigna word2vec y qué vectores asigna BERT a «banco» en «me senté en el banco del parque» y «deposité en el banco».
[[Humano/Estudio/npl/Soluciones/PLN - 04 Embeddings y modelos de lenguaje - Soluciones#Solución P3|Ver solución]]

### P4 · ●●● Elegir enfoque
Para clasificar 500 reclamos en 5 categorías, compara TF-IDF + regresión logística frente a ajustar un modelo tipo BERT: datos necesarios, costo y precisión esperada.
[[Humano/Estudio/npl/Soluciones/PLN - 04 Embeddings y modelos de lenguaje - Soluciones#Solución P4|Ver solución]]

## Fuentes originales

- [[Humano/Materias/NPL/Teoría]]

## Retroalimentación

Crea un comentario con `./estudiar.sh comentar`. Los comentarios se conservan fuera de esta nota para no perderlos al regenerar.
