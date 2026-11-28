---
origen: ia
estado: pendiente_revision_humana
perfil: estudio
materia: npl
tipo: soluciones
ejecucion: 20261126T134833-09fdfbf6
fuentes: ["Humano/Materias/NPL/Teoría.md"]
tags: [dos-cerebros, ia, soluciones, npl]
---
# Procesamiento de Lenguaje Natural · 04 Embeddings y modelos de lenguaje · Soluciones

> [!warning] Propuesta de IA
> Pendiente de revisión humana. No sustituye las fuentes ni acredita dominio.

[[Humano/Estudio/npl/PLN - Mapa de estudio|Mapa de estudio]] · [[Humano/Estudio/npl/Apuntes/PLN - 04 Embeddings y modelos de lenguaje|Apunte]] · [[Humano/Estudio/npl/Observaciones/PLN - 04 Embeddings y modelos de lenguaje - Observaciones|Observaciones]] · [[Humano/Estudio/npl/Practicas/PLN - 04 Embeddings y modelos de lenguaje - Práctica|Práctica]]

### Solución P1
`(5, 5) − (4, 1) + (4, 3) = (5, 7)` → coincide con **reina**.

### Solución P2
Bigramas con `el`: `el gato` 2, `el perro` 1 → `P(gato | el) = 2/3`. `gato come` 1, `gato duerme` 1 → `P(come | gato) = 1/2`.
`P(<s> el gato come </s>) = P(el | <s>) · P(gato | el) · P(come | gato) · P(</s> | come) = 1 · 2/3 · 1/2 · 1 =` **1/3**.

### Solución P3
word2vec da **un solo** vector a «banco», mezcla de ambos sentidos. BERT calcula un vector **por ocurrencia** según el contexto: el de «parque» queda cerca de «asiento» y el de «deposité» cerca de «entidad financiera».

### Solución P4
- **TF-IDF + regresión logística:** funciona con pocos datos, entrena en segundos, es interpretable; precisión aceptable si las categorías tienen palabras distintivas.
- **BERT ajustado:** mejor con sinónimos y contexto; necesita GPU y más tiempo; con 500 ejemplos puede sobreajustar si no se cuida.
Recomendación: empezar con TF-IDF como línea base y pasar a BERT si el error es alto.

## Fuentes originales

- [[Humano/Materias/NPL/Teoría]]

## Retroalimentación

Crea un comentario con `./estudiar.sh comentar`. Los comentarios se conservan fuera de esta nota para no perderlos al regenerar.
