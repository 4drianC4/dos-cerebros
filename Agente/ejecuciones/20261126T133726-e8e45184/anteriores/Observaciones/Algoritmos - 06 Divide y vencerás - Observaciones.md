---
origen: ia
estado: pendiente_revision_humana
perfil: estudio
materia: algoritmos
tipo: observaciones
ejecucion: 20261126T132925-5463afde
fuentes: ["Humano/Materias/Algoritmos/Teoria/9.2 Divide para vencer.md", "Humano/Materias/Algoritmos/Practica para parciales/Practica segundo parcial/Problemas Resueltos.md"]
tags: [dos-cerebros, ia, observaciones, algoritmos]
---
# Algoritmos Avanzados · 06 Divide y vencerás · Observaciones

> [!warning] Propuesta de IA
> Pendiente de revisión humana. No sustituye las fuentes ni acredita dominio.

[[Humano/Estudio/algoritmos/Algoritmos - Mapa de estudio|Mapa de estudio]] · [[Humano/Estudio/algoritmos/Apuntes/Algoritmos - 06 Divide y vencerás|Apunte]] · [[Humano/Estudio/algoritmos/Practicas/Algoritmos - 06 Divide y vencerás - Práctica|Práctica]] · [[Humano/Estudio/algoritmos/Soluciones/Algoritmos - 06 Divide y vencerás - Soluciones|Soluciones]]

## Ideas clave
- Tres pasos: **dividir** en subproblemas del mismo tipo, **vencer** (recursión hasta el caso base) y **combinar**.
- Funciona bien cuando los subproblemas **no se solapan**; si se repiten, conviene programación dinámica.
- Dónde está el trabajo: en MergeSort, al **combinar**; en QuickSort, al **dividir**; en búsqueda binaria, casi en ningún lado (solo se sigue una mitad).
- El costo se obtiene con el teorema maestro (tema 03).

## Confusiones y errores frecuentes
- Llamar divide y vencerás a cualquier recursión: la recursión de Fibonacci solapa subproblemas y es exponencial.
- En la moneda falsa, dividir siempre en dos: la balanza tiene **tres** resultados, por eso conviene dividir en tres grupos (`⌈log₃ n⌉` pesadas).
- En Quickselect, olvidar ajustar `k` al buscar en la parte derecha (`k − pos − 1`).

## Lo que el original deja flojo
Los ejemplos de examen (moneda, k-ésimo, divisibilidad por 11) están resueltos sin justificar el costo. El comentario C-218e4d1df3 pidió el paso a paso de combinar en MergeSort; ya está en el apunte.

## Conexiones
- Tema 04: MergeSort, QuickSort y búsqueda binaria.
- Tema 08: Kadane resuelve en Θ(n) el subarreglo máximo que DyV resuelve en Θ(n log n).
- Tema 13: la envolvente convexa también tiene versión divide y vencerás.

## Autoevaluación rápida
1. ¿Por qué combinar dos listas ordenadas cuesta Θ(n)?
2. ¿Cuántas pesadas necesitas para 27 monedas con una más liviana?
3. ¿Qué recurrencia tiene Quickselect en el caso promedio?

## Fuentes originales

- [[Humano/Materias/Algoritmos/Teoria/9.2 Divide para vencer]]
- [[Humano/Materias/Algoritmos/Practica para parciales/Practica segundo parcial/Problemas Resueltos]]

## Retroalimentación

Crea un comentario con `./estudiar.sh comentar`. Los comentarios se conservan fuera de esta nota para no perderlos al regenerar.
