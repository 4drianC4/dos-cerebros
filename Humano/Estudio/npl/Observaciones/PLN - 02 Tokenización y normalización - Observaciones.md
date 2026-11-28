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
# Procesamiento de Lenguaje Natural · 02 Tokenización y normalización · Observaciones

> [!warning] Propuesta de IA
> Pendiente de revisión humana. No sustituye las fuentes ni acredita dominio.

[[Humano/Estudio/npl/PLN - Mapa de estudio|Mapa de estudio]] · [[Humano/Estudio/npl/Apuntes/PLN - 02 Tokenización y normalización|Apunte]] · [[Humano/Estudio/npl/Practicas/PLN - 02 Tokenización y normalización - Práctica|Práctica]] · [[Humano/Estudio/npl/Soluciones/PLN - 02 Tokenización y normalización - Soluciones|Soluciones]]

## Ideas clave
- **Tokenizar** es dividir el texto en unidades (tokens): palabras, signos, subpalabras o caracteres.
- **Normalizar** reduce la variación: minúsculas, quitar tildes (con cuidado), números y signos, **palabras vacías** (stopwords), **stemming** (cortar a la raíz: «corriendo» → «corr») y **lematización** (forma de diccionario: «corriendo» → «correr»).
- Pipeline típico: limpieza → tokenización → normalización → representación (BoW, TF-IDF, embeddings).
- **N-gramas:** secuencias de `n` tokens consecutivos; capturan algo de orden («no bueno»). Un texto de `N` tokens tiene `N − n + 1` n-gramas.

## Confusiones y errores frecuentes
- Quitar las stopwords siempre: en análisis de sentimiento, «no» cambia el sentido.
- Confundir stemming con lematización.
- Quitar tildes en español sin pensar: «papá» y «papa» son palabras distintas.

## Lo que el original deja flojo
La clase menciona la tokenización; la normalización, el pipeline y los n-gramas son añadidos del apunte.

## Conexiones
- Tema 03: los tokens normalizados forman el vocabulario de BoW.
- Tema 04: los transformers usan tokenización por subpalabras.

## Autoevaluación rápida
1. ¿Qué diferencia hay entre stemming y lematización?
2. ¿Cuántos bigramas tiene una frase de 6 palabras?
3. ¿Cuándo no conviene quitar las stopwords?

## Fuentes originales

- [[Humano/Materias/NPL/Teoría]]

## Retroalimentación

Crea un comentario con `./estudiar.sh comentar`. Los comentarios se conservan fuera de esta nota para no perderlos al regenerar.
