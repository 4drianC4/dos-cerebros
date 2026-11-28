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
# Procesamiento de Lenguaje Natural · 01 Representar texto con vectores

> [!info] Apunte mejorado por IA
> Reescrito y ampliado a partir de tus apuntes originales (lista al final). Las secciones con ➕ añaden conocimiento que no estaba en clase. Pendiente de revisión humana.

[[Humano/Estudio/npl/PLN - Mapa de estudio|Mapa de estudio]] · [[Humano/Estudio/npl/Observaciones/PLN - 01 Representar texto con vectores - Observaciones|Observaciones]] · [[Humano/Estudio/npl/Practicas/PLN - 01 Representar texto con vectores - Práctica|Práctica]] · [[Humano/Estudio/npl/Soluciones/PLN - 01 Representar texto con vectores - Soluciones|Soluciones]]

## Por qué vectores
Los modelos solo operan con números. Los **vectores** son **representaciones numéricas** de los datos: la forma de **traducir la información a un lenguaje que el modelo entienda**.

## Definición
- En física: cantidad con **magnitud y dirección**.
- En álgebra: una **matriz de escalares** de una fila o una columna (1 × n o n × 1).
- En PLN ➕: cada documento (o palabra) es un punto `v = (v₁, …, vₙ)` en un espacio de n dimensiones; cada dimensión representa una característica (por ejemplo, una palabra del vocabulario).

## Utilidad en PLN
- **Separar o clasificar textos** con una frontera definida en el espacio vectorial (spam / no spam).
- **Agrupar documentos** parecidos (noticias del mismo tema quedan cerca).
- ➕ Buscar documentos relevantes para una consulta (la consulta también se vuelve vector).

## ➕ Similitud entre vectores
**Similitud del coseno:** `cos(a, b) = (a · b) / (‖a‖ · ‖b‖)`
- 1: misma dirección (mismo contenido proporcional).
- 0: ortogonales (no comparten palabras, con conteos no negativos).
Se prefiere al producto punto porque no depende de la **longitud** del documento.

Ejemplo: `a = (1, 1, 0)`, `b = (1, 0, 1)` → `a · b = 1`; `‖a‖ = ‖b‖ = √2` → `cos = 1/2 = 0,5`.

**Distancia euclidiana:** `√Σ (aᵢ − bᵢ)²`; sensible a la longitud del texto.

## ➕ Representaciones dispersas y densas

| | Dispersa (one-hot, bolsa de palabras) | Densa (embeddings) |
|---|---|---|
| Dimensión | tamaño del vocabulario (miles) | 100–1000 |
| Valores | casi todo ceros | todos con valor |
| Significado | no capta sinónimos | palabras parecidas quedan cerca |
Los temas 03 y 04 desarrollan cada una.

## Fuentes originales

- [[Humano/Materias/NPL/Teoría]]

## Retroalimentación

Crea un comentario con `./estudiar.sh comentar`. Los comentarios se conservan fuera de esta nota para no perderlos al regenerar.
