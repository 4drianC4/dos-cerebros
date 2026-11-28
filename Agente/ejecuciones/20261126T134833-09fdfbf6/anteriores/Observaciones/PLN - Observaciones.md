---
origen: ia
estado: pendiente_revision_humana
perfil: estudio
materia: npl
tipo: observaciones
ejecucion: 20261126T095622-4400e6d2
fuentes: ["Humano/Materias/NPL/Teoría.md"]
tags: [dos-cerebros, ia, observaciones, npl]
---
# Procesamiento de Lenguaje Natural: observaciones

> [!warning] Propuesta de IA
> Pendiente de revisión humana. No sustituye las fuentes ni acredita dominio.

[[Humano/Estudio/npl/PLN - Mapa de estudio|Mapa de estudio]] · [[Humano/Estudio/npl/Practicas/PLN - Práctica|Práctica]] · [[Humano/Estudio/npl/Simulacros/PLN - Simulacro|Simulacro]] · [[Humano/Estudio/npl/Soluciones/PLN - Soluciones|Soluciones]]

## Evidencia
Una sola nota breve: [[Humano/Materias/NPL/Teoría]]. Define conceptos, pero sin ejemplos ni fórmulas.

## Imprecisiones posibles
- «Bolsa de palabras … donde un conjunto de palabras se transforma en números diferentes»: la idea usual es que cada palabra del vocabulario corresponde a una posición del vector y su valor es la frecuencia o presencia (Propuesta de IA pendiente de contrastar).
- «Método de conteo … sirve para procesar el tamaño de vocabulario»: el tamaño del vocabulario determina la **dimensión** del vector; la frase de la fuente es ambigua.
- Bolsa de palabras y método de conteo aparecen como técnicas separadas; en la práctica el conteo es una forma de construir la bolsa de palabras.
- El nombre de la carpeta es «NPL»; la sigla habitual en español es PLN y en inglés NLP.

## Vacíos
N-gramas, normalización, stopwords, TF-IDF, embeddings, modelos de lenguaje y métricas de evaluación no aparecen.

## Pautas
1. Practicar a mano la construcción de vocabulario y vectores de conteo con 2–3 frases.
2. Comprobar con un ejemplo que el orden se pierde.
3. Calcular una similitud del coseno sencilla.
4. Añadir a la carpeta de la materia cualquier diapositiva o código de clase y regenerar.

## Fuentes originales

- [[Humano/Materias/NPL/Teoría]]

## Retroalimentación

Crea un comentario con `./estudiar.sh comentar`. Los comentarios se conservan fuera de esta nota para no perderlos al regenerar.
