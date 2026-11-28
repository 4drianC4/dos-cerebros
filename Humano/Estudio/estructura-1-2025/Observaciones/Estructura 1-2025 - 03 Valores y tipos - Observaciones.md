---
origen: ia
estado: pendiente_revision_humana
perfil: estudio
materia: estructura-1-2025
tipo: observaciones
ejecucion: 20261126T134048-0b37722f
fuentes: ["Humano/Materias/Estructura y Semantica/CAP2. TEORÍA DE VALORES Y TIPOS.md", "Humano/Materias/Estructura y Semantica/CAP3..md"]
tags: [dos-cerebros, ia, observaciones, estructura-1-2025]
---
# Estructura y Semántica 1/2025 · 03 Valores y tipos · Observaciones

> [!warning] Propuesta de IA
> Pendiente de revisión humana. No sustituye las fuentes ni acredita dominio.

[[Humano/Estudio/estructura-1-2025/Estructura 1-2025 - Mapa de estudio|Mapa de estudio]] · [[Humano/Estudio/estructura-1-2025/Apuntes/Estructura 1-2025 - 03 Valores y tipos|Apunte]] · [[Humano/Estudio/estructura-1-2025/Practicas/Estructura 1-2025 - 03 Valores y tipos - Práctica|Práctica]] · [[Humano/Estudio/estructura-1-2025/Soluciones/Estructura 1-2025 - 03 Valores y tipos - Soluciones|Soluciones]]

## Ideas clave
- Un **valor** es cualquier entidad que puede evaluarse, almacenarse o pasarse como argumento. Un **tipo** es un conjunto de valores con operaciones uniformes.
- **Valores de primera clase:** pueden pasarse como argumento, devolverse, guardarse en variables y en estructuras. En Haskell las funciones lo son; en C, solo a través de punteros.
- Primitivos (enteros, reales, caracteres, booleanos) y compuestos: **producto** `×`, **unión disyunta** `+`, **mapeo** `→`.
- **Politipo:** tipo con variables de tipo, como `α → α` para la identidad; una sola función sirve para muchos tipos.

## Confusiones y errores frecuentes
- Invertir las potencias en la cardinalidad del mapeo (`#(S → T) = #T^{#S}`).
- Creer que en C las funciones son de primera clase porque existen punteros a funciones: no se pueden crear funciones nuevas en tiempo de ejecución.
- Confundir politipo (una definición para muchos tipos) con sobrecarga (varias definiciones con el mismo nombre).

## Lo que el original deja flojo
El ejercicio de cardinalidades lo añadió el apunte; la clase no tiene ejercicios de tipos compuestos con declaraciones reales.

## Conexiones
- Estructura 2-2025, temas 02–03: amplía con conjunto potencia y tipos recursivos.
- Tema 04: los valores se ligan a nombres mediante declaraciones.

## Autoevaluación rápida
1. ¿Qué es un valor de primera clase?
2. ¿Cuántos valores tiene `Bool → Bool`?
3. ¿Qué tipo tiene `length` en Haskell?

## Fuentes originales

- [[Humano/Materias/Estructura y Semantica/CAP2. TEORÍA DE VALORES Y TIPOS]]
- [[Humano/Materias/Estructura y Semantica/CAP3.]]

## Retroalimentación

Crea un comentario con `./estudiar.sh comentar`. Los comentarios se conservan fuera de esta nota para no perderlos al regenerar.
