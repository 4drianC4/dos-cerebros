---
origen: ia
estado: pendiente_revision_humana
perfil: estudio
materia: algoritmos
tipo: observaciones
ejecucion: 20261126T133726-e8e45184
fuentes: ["Humano/Materias/Algoritmos/Teoria/9.3 Algoritmos Avaros (Greedy Algorithms).md", "Humano/Materias/Algoritmos/Practica para parciales/Practica segundo parcial/Problemas Resueltos.md"]
tags: [dos-cerebros, ia, observaciones, algoritmos]
---
# Algoritmos Avanzados · 07 Algoritmos voraces · Observaciones

> [!warning] Propuesta de IA
> Pendiente de revisión humana. No sustituye las fuentes ni acredita dominio.

[[Humano/Estudio/algoritmos/Algoritmos - Mapa de estudio|Mapa de estudio]] · [[Humano/Estudio/algoritmos/Apuntes/Algoritmos - 07 Algoritmos voraces|Apunte]] · [[Humano/Estudio/algoritmos/Practicas/Algoritmos - 07 Algoritmos voraces - Práctica|Práctica]] · [[Humano/Estudio/algoritmos/Soluciones/Algoritmos - 07 Algoritmos voraces - Soluciones|Soluciones]]

## Ideas clave
- Un voraz construye la solución tomando en cada paso la **mejor opción local** y **nunca se arrepiente**.
- Componentes: conjunto de candidatos, función de **selección**, función de **factibilidad**, función **solución** y función objetivo.
- Es correcto solo si el problema tiene **propiedad de elección voraz** y **subestructura óptima**; se demuestra con un argumento de intercambio.
- Clásicos correctos: mochila **fraccionaria**, Huffman, Kruskal/Prim, Dijkstra (pesos no negativos), selección de actividades por fin más temprano.

## Confusiones y errores frecuentes
- Creer que el cambio de monedas voraz siempre es óptimo: con `{1, 3, 4}` y 6 falla (da 4+1+1).
- Aplicar el criterio de razón valor/peso a la mochila **0/1**: no es óptimo.
- En selección de actividades, ordenar por inicio o por duración en vez de por **fin**.

## Lo que el original deja flojo
La clase lista las funciones del voraz, pero no explica cómo saber si es correcto. El apunte añade el argumento de intercambio; practícalo con contraejemplos.

## Conexiones
- Tema 08: cuando el voraz falla, la PD resuelve (monedas, mochila 0/1).
- Tema 09: Dijkstra, Prim y Kruskal son voraces sobre grafos.

## Autoevaluación rápida
1. ¿Qué dos propiedades garantizan que un voraz es óptimo?
2. Da un contraejemplo del voraz de monedas.
3. ¿Por qué Huffman une siempre los dos símbolos menos frecuentes?

## Fuentes originales

- [[Humano/Materias/Algoritmos/Teoria/9.3 Algoritmos Avaros (Greedy Algorithms)]]
- [[Humano/Materias/Algoritmos/Practica para parciales/Practica segundo parcial/Problemas Resueltos]]

## Retroalimentación

Crea un comentario con `./estudiar.sh comentar`. Los comentarios se conservan fuera de esta nota para no perderlos al regenerar.
