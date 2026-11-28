---
origen: ia
estado: pendiente_revision_humana
perfil: estudio
materia: npl
tipo: observaciones
ejecucion: 20261126T134833-09fdfbf6
fuentes: ["Humano/Materias/NPL/Teoría.md"]
tags: [dos-cerebros, ia, observaciones, npl]
---
# Procesamiento de Lenguaje Natural · 04 Embeddings y modelos de lenguaje · Observaciones

> [!warning] Propuesta de IA
> Pendiente de revisión humana. No sustituye las fuentes ni acredita dominio.

[[Humano/Estudio/npl/PLN - Mapa de estudio|Mapa de estudio]] · [[Humano/Estudio/npl/Apuntes/PLN - 04 Embeddings y modelos de lenguaje|Apunte]] · [[Humano/Estudio/npl/Practicas/PLN - 04 Embeddings y modelos de lenguaje - Práctica|Práctica]] · [[Humano/Estudio/npl/Soluciones/PLN - 04 Embeddings y modelos de lenguaje - Soluciones|Soluciones]]

## Ideas clave
- **Embeddings de palabras** (word2vec, GloVe, fastText): vectores densos aprendidos de modo que palabras que aparecen en contextos parecidos queden cerca (hipótesis distribucional). Permiten analogías: `rey − hombre + mujer ≈ reina`.
- word2vec: **CBOW** (predice la palabra a partir del contexto) y **skip-gram** (predice el contexto a partir de la palabra).
- **Embeddings contextuales** (ELMo, BERT, GPT): el vector depende de la oración; «banco» tiene vectores distintos en «banco de peces» y «banco financiero». Los **transformers** usan **atención** para relacionar todas las palabras.
- **Modelo de lenguaje:** asigna probabilidad a secuencias o predice la siguiente palabra. Los n-gramas estiman `P(wᵢ | wᵢ₋₁)` con conteos; los grandes modelos actuales usan transformers.
- Tareas: clasificación, análisis de sentimiento, reconocimiento de entidades, traducción, resumen, preguntas y respuestas.

## Confusiones y errores frecuentes
- Creer que word2vec distingue los sentidos de una palabra polisémica (asigna un solo vector).
- Pensar que un modelo de lenguaje «sabe» lo que dice: predice texto probable y puede inventar datos.
- Olvidar el suavizado en los modelos de n-gramas (un bigrama no visto da probabilidad 0).

## Lo que el original deja flojo
La clase llega a la idea de embedding; los transformers y modelos de lenguaje son ampliación del apunte.

## Conexiones
- Tema 01: vectores densos. IA 2, tema 06: deep learning.

## Autoevaluación rápida
1. ¿Qué dice la hipótesis distribucional?
2. ¿Qué diferencia hay entre CBOW y skip-gram?
3. ¿Por qué BERT resuelve mejor la polisemia que word2vec?

## Fuentes originales

- [[Humano/Materias/NPL/Teoría]]

## Retroalimentación

Crea un comentario con `./estudiar.sh comentar`. Los comentarios se conservan fuera de esta nota para no perderlos al regenerar.
