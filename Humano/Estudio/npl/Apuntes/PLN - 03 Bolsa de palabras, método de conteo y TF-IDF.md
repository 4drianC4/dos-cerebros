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
# Procesamiento de Lenguaje Natural · 03 Bolsa de palabras, método de conteo y TF-IDF

> [!info] Apunte mejorado por IA
> Reescrito y ampliado a partir de tus apuntes originales (lista al final). Las secciones con ➕ añaden conocimiento que no estaba en clase. Pendiente de revisión humana.

[[Humano/Estudio/npl/PLN - Mapa de estudio|Mapa de estudio]] · [[Humano/Estudio/npl/Observaciones/PLN - 03 Bolsa de palabras, método de conteo y TF-IDF - Observaciones|Observaciones]] · [[Humano/Estudio/npl/Practicas/PLN - 03 Bolsa de palabras, método de conteo y TF-IDF - Práctica|Práctica]] · [[Humano/Estudio/npl/Soluciones/PLN - 03 Bolsa de palabras, método de conteo y TF-IDF - Soluciones|Soluciones]]

## Bolsa de palabras (Bag of Words, BoW)
Técnica que **transforma texto en números**: cada documento se representa por las palabras que contiene, **sin considerar el orden**. Sirve para buscar palabras y comparar documentos.

## Método de conteo
Convierte texto en vectores donde **cada palabra del vocabulario es una dimensión**; el valor es cuántas veces aparece. El **tamaño del vocabulario** determina la **dimensión** de los vectores.

### Ejemplo
D1 = «el gato come», D2 = «el perro come el hueso». Vocabulario ordenado: `[come, el, gato, hueso, perro]`.

| | come | el | gato | hueso | perro |
|---|---:|---:|---:|---:|---:|
| D1 | 1 | 1 | 1 | 0 | 0 |
| D2 | 1 | 2 | 0 | 1 | 1 |

**Pérdida del orden:** «el perro come el hueso» y «el hueso come el perro» tienen el **mismo vector**, aunque significan cosas distintas.

> [!warning] Precisión
> La nota dice que en la bolsa de palabras «un conjunto de palabras se transforma en números diferentes» y que el conteo «sirve para procesar el tamaño del vocabulario». Más preciso: **cada palabra del vocabulario ocupa una posición fija** del vector y su valor es la frecuencia; el tamaño del vocabulario es la **dimensión** del vector. El método de conteo es una forma de **construir** la bolsa de palabras.

➕ Variantes: **binaria** (1 si aparece, 0 si no) y **frecuencia normalizada** (conteo / total de palabras del documento).

## ➕ TF-IDF
Las palabras que aparecen en casi todos los documentos («el») no ayudan a distinguirlos. TF-IDF pondera:
- `tf(t, d)`: frecuencia del término t en el documento d.
- `idf(t) = log(N / df(t))`: N documentos, df = cuántos contienen t.
- `tfidf(t, d) = tf(t, d) · idf(t)`.
En el ejemplo (N = 2): «el» y «come» aparecen en ambos → idf = log(2/2) = 0 → peso 0. «gato» solo en D1 → idf = log 2 ≈ 0,69 (logaritmo natural).

## ➕ Limitaciones de BoW y TF-IDF
1. Pierden el **orden** (se mitiga con n-gramas).
2. Vectores **enormes y dispersos**.
3. No captan **sinónimos**: «auto» y «coche» son dimensiones distintas sin relación.
Estas limitaciones motivan los **embeddings** (tema 04).

## ➕ En código
```python
from sklearn.feature_extraction.text import CountVectorizer, TfidfVectorizer
docs = ["el gato come", "el perro come el hueso"]
cv = CountVectorizer(); X = cv.fit_transform(docs)
print(cv.get_feature_names_out(), X.toarray())
```

## Fuentes originales

- [[Humano/Materias/NPL/Teoría]]

## Retroalimentación

Crea un comentario con `./estudiar.sh comentar`. Los comentarios se conservan fuera de esta nota para no perderlos al regenerar.
