---
origen: ia
estado: pendiente_revision_humana
perfil: estudio
materia: npl
tipo: apunte
ejecucion: 20261120T181712-430c6f92
fuentes: ["Humano/Materias/NPL/Teoría.md"]
tags: [dos-cerebros, ia, apunte]
---
# Procesamiento de Lenguaje Natural: apunte integrado

> [!warning] Propuesta de IA
> Pendiente de revisión humana. No sustituye las fuentes ni acredita dominio.

[[Humano/Estudio/npl/00 - Mapa de estudio|Mapa de estudio]]

[[Humano/Estudio/npl/Observaciones/curso-integrado|Observaciones]] · [[Humano/Estudio/npl/Practicas/curso-integrado|Practicas]] · [[Humano/Estudio/npl/Simulacros/curso-integrado|Simulacros]] · [[Humano/Estudio/npl/Soluciones/curso-integrado|Soluciones]]

## Alcance y procedencia

Fuente única: [[Humano/Materias/NPL/Teoría]] (vectores, bolsa de palabras, método de conteo y tokenización). Las secciones marcadas **Propuesta de IA pendiente de contrastar** amplían lo visto en clase con conocimiento general; no provienen de la fuente.

## 1. Vectores

**Fuente:** los vectores son representaciones numéricas de datos; son la forma de traducir la información a un lenguaje que el modelo entienda. Se definen como una cantidad con magnitud y dirección, o como una matriz de escalares. En PLN sirven para separar (clasificar) texto según un vector y para agrupar documentos. [[Humano/Materias/NPL/Teoría#Vectores]] [[Humano/Materias/NPL/Teoría#Utilidad de vectores en PLN]]

**Propuesta de IA pendiente de contrastar:**
- Un documento se representa como `v = (v1, …, vn)`, donde `n` es el tamaño del vocabulario.
- La similitud entre documentos se mide con el **coseno**: `cos(a,b) = (a·b) / (‖a‖·‖b‖)`. Vale 1 si apuntan en la misma dirección y 0 si no comparten palabras (con conteos no negativos).
- «Matriz de escalares» es precisa para un vector fila o columna (matriz 1×n o n×1).

## 2. Tokenización

**Fuente:** dividir un texto en partes pequeñas para comprender mejor el lenguaje. Tipos: por palabras (`hola`, `mundo`), por caracteres (`a`, `!`, `=`) y por subpalabras (`automóvil` → `auto` + `móvil`). [[Humano/Materias/NPL/Teoría#Tokenización]]

**Propuesta de IA pendiente de contrastar:** la tokenización suele ir acompañada de normalización (minúsculas, quitar signos, eliminar *stopwords*, lematizar o derivar). Las subpalabras (BPE, WordPiece) equilibran vocabulario pequeño y capacidad de representar palabras nuevas; es lo que usan los modelos tipo transformer.

| Tipo | Ventaja | Desventaja |
|---|---|---|
| Palabras | Interpretables | Vocabulario enorme; palabras desconocidas |
| Caracteres | Vocabulario mínimo | Secuencias largas; poco significado por token |
| Subpalabras | Compromiso; maneja palabras nuevas | Tokens menos intuitivos |

## 3. Bolsa de palabras (Bag of Words)

**Fuente:** técnica que transforma texto en números; **no considera el orden de las palabras**; ayuda a buscar palabras. [[Humano/Materias/NPL/Teoría#Bolsa de Palabras]]

## 4. Método de conteo

**Fuente:** conversión de texto a vectores donde cada palabra representa una dimensión del vector; sirve para procesar el tamaño del vocabulario. [[Humano/Materias/NPL/Teoría#Metodo de conteo]]

**Ejemplo (Propuesta de IA pendiente de contrastar):**

Documentos: D1 = «el gato come», D2 = «el perro come el hueso».
Vocabulario ordenado: `[come, el, gato, hueso, perro]`.

| | come | el | gato | hueso | perro |
|---|---:|---:|---:|---:|---:|
| D1 | 1 | 1 | 1 | 0 | 0 |
| D2 | 1 | 2 | 0 | 1 | 1 |

«el perro come el hueso» y «el hueso come el perro» producen el **mismo vector**: así se ve que la bolsa de palabras ignora el orden.

**Ampliación (propuesta de IA):** TF-IDF pondera cada conteo por la rareza de la palabra: `tfidf(t,d) = tf(t,d) · log(N / df(t))`. Las palabras presentes en todos los documentos (como «el») reciben peso cercano a 0.

## 5. Relación entre los conceptos

Texto → **tokenización** → vocabulario → **método de conteo / bolsa de palabras** → **vectores** → similitud, clasificación o agrupamiento.

## Información que falta

La fuente no incluye ejercicios, fórmulas, n-gramas, embeddings (Word2Vec) ni evaluación. Todo ejemplo numérico de este apunte es propuesta de IA.

## Fuentes registradas

- [[Humano/Materias/NPL/Teoría]]

## Retroalimentación

Crea un comentario con el script `comentar`. Los comentarios se conservan fuera de esta nota para no perderlos al regenerar.
