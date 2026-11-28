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
# Procesamiento de Lenguaje Natural · 01 Representar texto con vectores · Observaciones

> [!warning] Propuesta de IA
> Pendiente de revisión humana. No sustituye las fuentes ni acredita dominio.

[[Humano/Estudio/npl/PLN - Mapa de estudio|Mapa de estudio]] · [[Humano/Estudio/npl/Apuntes/PLN - 01 Representar texto con vectores|Apunte]] · [[Humano/Estudio/npl/Practicas/PLN - 01 Representar texto con vectores - Práctica|Práctica]] · [[Humano/Estudio/npl/Soluciones/PLN - 01 Representar texto con vectores - Soluciones|Soluciones]]

## Ideas clave
- Los algoritmos trabajan con números: para procesar texto hay que **representarlo como vectores**.
- Un vector de una palabra o documento es una lista de números; cada posición corresponde a una dimensión (una palabra del vocabulario, o una característica aprendida).
- **Similitud del coseno:** `cos(a, b) = a·b / (‖a‖ ‖b‖)`; mide el ángulo entre vectores, sin importar su longitud. Para conteos (no negativos) va de 0 a 1.
- Representaciones **dispersas** (one-hot, conteos: muchas dimensiones, casi todo ceros) frente a **densas** (embeddings: pocas dimensiones, todas con valores, capturan significado).

## Confusiones y errores frecuentes
- Usar la distancia euclidiana para comparar documentos de distinta longitud (un documento largo parece lejano aunque trate lo mismo).
- Creer que en one-hot «perro» y «gato» son parecidos: todos los vectores one-hot son ortogonales.
- Confundir la dimensión del vector con el número de documentos.

## Lo que el original deja flojo
La nota de clase introduce la idea de vector; la similitud y las representaciones densas las añadió el apunte. PLN tiene poco material de clase: revisa esta materia con más cuidado.

## Conexiones
- Tema 03: BoW y TF-IDF producen vectores dispersos. Tema 04: embeddings densos.
- IHC, tema 06: los buscadores comparan vectores.

## Autoevaluación rápida
1. ¿Por qué hay que vectorizar el texto?
2. ¿Qué mide la similitud del coseno?
3. ¿Qué problema tiene la representación one-hot?

## Fuentes originales

- [[Humano/Materias/NPL/Teoría]]

## Retroalimentación

Crea un comentario con `./estudiar.sh comentar`. Los comentarios se conservan fuera de esta nota para no perderlos al regenerar.
