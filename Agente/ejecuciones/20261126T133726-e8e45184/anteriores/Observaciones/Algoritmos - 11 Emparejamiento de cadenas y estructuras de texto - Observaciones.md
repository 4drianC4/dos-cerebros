---
origen: ia
estado: pendiente_revision_humana
perfil: estudio
materia: algoritmos
tipo: observaciones
ejecucion: 20261126T132925-5463afde
fuentes: ["Humano/Materias/Algoritmos/Teoria/10.1 String Matching.md", "Humano/Materias/Algoritmos/Teoria/10.2 String Matching.md", "Humano/Materias/Algoritmos/Practica para parciales/Practica tercer parcial/2. Cadenas.md", "Humano/Materias/Algoritmos/Practica para parciales/Practica tercer parcial/MapaConceptualCadenas.excalidraw.md"]
tags: [dos-cerebros, ia, observaciones, algoritmos]
---
# Algoritmos Avanzados · 11 Emparejamiento de cadenas y estructuras de texto · Observaciones

> [!warning] Propuesta de IA
> Pendiente de revisión humana. No sustituye las fuentes ni acredita dominio.

[[Humano/Estudio/algoritmos/Algoritmos - Mapa de estudio|Mapa de estudio]] · [[Humano/Estudio/algoritmos/Apuntes/Algoritmos - 11 Emparejamiento de cadenas y estructuras de texto|Apunte]] · [[Humano/Estudio/algoritmos/Practicas/Algoritmos - 11 Emparejamiento de cadenas y estructuras de texto - Práctica|Práctica]] · [[Humano/Estudio/algoritmos/Soluciones/Algoritmos - 11 Emparejamiento de cadenas y estructuras de texto - Soluciones|Soluciones]]

## Ideas clave
- Problema: encontrar todas las apariciones de un patrón `P` (longitud `m`) en un texto `T` (longitud `n`).
- **Ingenuo:** probar cada desplazamiento, `O((n−m+1)·m)`.
- **Rabin-Karp:** comparar **hashes** (huella numérica) con hash rodante; promedio `O(n+m)`, peor caso `O(nm)` por coincidencias espurias.
- **KMP:** precalcula la **función de prefijos** `π` (el borde más largo de cada prefijo) para no retroceder en el texto; `O(n+m)` garantizado.
- La **distancia de edición** mide cuántas inserciones, borrados y sustituciones separan dos cadenas (PD).
- Trie / árbol de sufijos: estructuras para muchas búsquedas sobre el mismo texto o diccionario.

## Confusiones y errores frecuentes
- Aceptar una coincidencia de hash sin verificar carácter por carácter.
- Calcular `π[i]` como «prefijo que también es sufijo» incluyendo la cadena completa (debe ser **propio**).
- Confundir subsecuencia (no contigua) con subcadena (contigua).

## Lo que el original deja flojo
La clase cubre el mapa conceptual de técnicas; el apunte añadió KMP y Rabin-Karp con ejemplos. Falta práctica con la función de prefijos.

## Conexiones
- Tema 08: distancia de edición y subsecuencia común más larga son PD.
- Autómatas (otra materia): el autómata de emparejamiento es un AFD.

## Autoevaluación rápida
1. ¿Qué ventaja da `π` a KMP?
2. ¿Qué es una coincidencia espuria en Rabin-Karp?
3. ¿Qué tres operaciones cuenta Levenshtein?

## Fuentes originales

- [[Humano/Materias/Algoritmos/Teoria/10.1 String Matching]]
- [[Humano/Materias/Algoritmos/Teoria/10.2 String Matching]]
- [[Humano/Materias/Algoritmos/Practica para parciales/Practica tercer parcial/2. Cadenas]]
- [[Humano/Materias/Algoritmos/Practica para parciales/Practica tercer parcial/MapaConceptualCadenas.excalidraw]]

## Retroalimentación

Crea un comentario con `./estudiar.sh comentar`. Los comentarios se conservan fuera de esta nota para no perderlos al regenerar.
