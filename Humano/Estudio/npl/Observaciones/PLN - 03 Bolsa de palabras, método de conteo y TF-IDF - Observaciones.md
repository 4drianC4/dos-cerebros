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
# Procesamiento de Lenguaje Natural · 03 Bolsa de palabras, método de conteo y TF-IDF · Observaciones

> [!warning] Propuesta de IA
> Pendiente de revisión humana. No sustituye las fuentes ni acredita dominio.

[[Humano/Estudio/npl/PLN - Mapa de estudio|Mapa de estudio]] · [[Humano/Estudio/npl/Apuntes/PLN - 03 Bolsa de palabras, método de conteo y TF-IDF|Apunte]] · [[Humano/Estudio/npl/Practicas/PLN - 03 Bolsa de palabras, método de conteo y TF-IDF - Práctica|Práctica]] · [[Humano/Estudio/npl/Soluciones/PLN - 03 Bolsa de palabras, método de conteo y TF-IDF - Soluciones|Soluciones]]

## Ideas clave
- **Bolsa de palabras (BoW):** cada documento es un vector con una posición por palabra del vocabulario; se ignora el orden.
- **Método de conteo:** el valor es cuántas veces aparece la palabra (o 0/1 en la versión binaria).
- **TF-IDF:** pondera cada palabra por su frecuencia en el documento (**TF**) y por su rareza en la colección (**IDF** `= log(N / df)`). Las palabras que aparecen en todos los documentos pesan 0.
- Limitaciones: ignora el orden y el contexto, vocabularios enormes y dispersos, no captura sinónimos.

## Confusiones y errores frecuentes
- Calcular IDF con el número de apariciones totales en lugar del número de **documentos** que contienen la palabra.
- Olvidar que la base del logaritmo cambia los valores, pero no el orden.
- Creer que TF-IDF entiende el significado: solo pondera coincidencias.

## Lo que el original deja flojo
El ejemplo de conteo es de clase; TF-IDF y el código los añadió el apunte. La práctica incluye un cálculo completo.

## Conexiones
- Tema 02: el vocabulario sale del pipeline de normalización. Tema 04: los embeddings resuelven sinónimos.

## Autoevaluación rápida
1. ¿Qué información pierde la bolsa de palabras?
2. ¿Cuánto vale el IDF de una palabra que aparece en todos los documentos?
3. ¿Qué es `df` en la fórmula de IDF?

## Fuentes originales

- [[Humano/Materias/NPL/Teoría]]

## Retroalimentación

Crea un comentario con `./estudiar.sh comentar`. Los comentarios se conservan fuera de esta nota para no perderlos al regenerar.
