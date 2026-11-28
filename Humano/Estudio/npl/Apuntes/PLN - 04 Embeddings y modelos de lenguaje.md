---
origen: ia
estado: pendiente_revision_humana
perfil: estudio
materia: npl
tipo: apunte
ejecucion: 20261126T134833-09fdfbf6
fuentes: ["Humano/Materias/NPL/Teoría.md"]
tags: [dos-cerebros, ia, apunte, npl]
---
# Procesamiento de Lenguaje Natural · 04 Embeddings y modelos de lenguaje

> [!info] Apunte mejorado por IA
> Reescrito y ampliado a partir de tus apuntes originales (lista al final). Las secciones con ➕ añaden conocimiento que no estaba en clase. Pendiente de revisión humana.

[[Humano/Estudio/npl/PLN - Mapa de estudio|Mapa de estudio]] · [[Humano/Estudio/npl/Observaciones/PLN - 04 Embeddings y modelos de lenguaje - Observaciones|Observaciones]] · [[Humano/Estudio/npl/Practicas/PLN - 04 Embeddings y modelos de lenguaje - Práctica|Práctica]] · [[Humano/Estudio/npl/Soluciones/PLN - 04 Embeddings y modelos de lenguaje - Soluciones|Soluciones]]

> [!note] Este tema no está en la nota de clase; amplía hacia dónde lleva lo visto (vectores, tokens, bolsa de palabras) ➕.

## Embeddings de palabras
Vectores **densos** (por ejemplo, de 300 dimensiones) aprendidos de grandes corpus, donde palabras usadas en contextos parecidos quedan **cerca**. Hipótesis distribucional: «conocerás una palabra por las compañías que frecuenta» (Firth).
- **Word2Vec** (2013): predice palabras vecinas (skip-gram) o la palabra central (CBOW).
- **GloVe:** a partir de estadísticas de coocurrencia.
- **FastText:** usa subpalabras, así representa palabras nuevas.
Propiedad famosa: `rey − hombre + mujer ≈ reina` (las relaciones se vuelven direcciones del espacio).

## Embeddings contextuales y transformers
En Word2Vec «banco» tiene un único vector (de sentarse o de dinero). Los modelos **contextuales** (ELMo, **BERT**) dan un vector distinto según la oración. Se basan en el **transformer** (2017) y su mecanismo de **atención**, que pondera qué otras palabras importan para interpretar cada una.

## Modelos de lenguaje
Estiman la probabilidad de la siguiente palabra (token) dado el contexto: `P(wₙ | w₁ … wₙ₋₁)`.
- Clásicos: **n-gramas** con conteos (`P(café | el) = conteo(el café) / conteo(el)`).
- Neuronales: RNN, LSTM y hoy **modelos de lenguaje grandes** (GPT, Claude, Llama), entrenados con enormes corpus de **tokens de subpalabras** (tema 02).

## Tareas de PLN
Clasificación de texto (spam, sentimiento), reconocimiento de entidades (personas, lugares), traducción automática, resumen, respuesta a preguntas, chatbots, búsqueda semántica (comparar embeddings con la similitud del coseno del tema 01).

## Del curso a la práctica

| Paso | Clase | Hoy |
|---|---|---|
| Dividir texto | tokenización por palabras | subpalabras (BPE) |
| Representar | bolsa de palabras / conteo | embeddings contextuales |
| Comparar | vectores de conteo | coseno entre embeddings |

## Fuentes originales

- [[Humano/Materias/NPL/Teoría]]

## Retroalimentación

Crea un comentario con `./estudiar.sh comentar`. Los comentarios se conservan fuera de esta nota para no perderlos al regenerar.
