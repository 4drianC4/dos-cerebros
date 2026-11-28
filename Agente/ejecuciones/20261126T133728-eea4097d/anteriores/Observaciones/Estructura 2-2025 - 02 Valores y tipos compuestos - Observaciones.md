---
origen: ia
estado: pendiente_revision_humana
perfil: estudio
materia: estructura
tipo: observaciones
ejecucion: 20261126T133640-714b85b8
fuentes: ["Humano/Materias/EstructuraYSemantica22025/cap2/Cap 2. Teoría de valores y tipos.md", "Humano/Materias/EstructuraYSemantica22025/cap2/cap2_Tipos.pdf", "Humano/Materias/EstructuraYSemantica22025/cap2/Cap2p1.excalidraw.md", "Humano/Materias/EstructuraYSemantica22025/cap2/TiposCompuestos.excalidraw.md", "Humano/Materias/EstructuraYSemantica22025/cap2/productoCartesiano.excalidraw.md", "Humano/Materias/EstructuraYSemantica22025/cap2/Union Disyunta.excalidraw.md", "Humano/Materias/EstructuraYSemantica22025/cap2/UnionDisyuntaRep.excalidraw.md", "Humano/Materias/EstructuraYSemantica22025/cap2/Mapeos.excalidraw.md", "Humano/Materias/EstructuraYSemantica22025/cap2/ConjuntoPotencia.excalidraw.md", "Humano/Materias/EstructuraYSemantica22025/cap2/Division de tipos.canvas", "Humano/Materias/EstructuraYSemantica22025/cap2/ResolPractica.excalidraw.md", "Humano/Materias/EstructuraYSemantica22025/Examenes pasados/Ejercicios_pp.pdf"]
tags: [dos-cerebros, ia, observaciones, estructura]
---
# Estructura y Semántica 2/2025 · 02 Valores y tipos compuestos · Observaciones

> [!warning] Propuesta de IA
> Pendiente de revisión humana. No sustituye las fuentes ni acredita dominio.

[[Humano/Estudio/estructura/Estructura 2-2025 - Mapa de estudio|Mapa de estudio]] · [[Humano/Estudio/estructura/Apuntes/Estructura 2-2025 - 02 Valores y tipos compuestos|Apunte]] · [[Humano/Estudio/estructura/Practicas/Estructura 2-2025 - 02 Valores y tipos compuestos - Práctica|Práctica]] · [[Humano/Estudio/estructura/Soluciones/Estructura 2-2025 - 02 Valores y tipos compuestos - Soluciones|Soluciones]]

## Ideas clave
- Un **tipo** es un conjunto de valores con sus operaciones. La **cardinalidad** `#T` es su número de valores.
- **Producto cartesiano** `S × T` (registros, `struct`, tuplas): `#(S × T) = #S · #T`.
- **Unión disyunta** `S + T` (`union` etiquetada, variantes, `data` con alternativas): `#(S + T) = #S + #T`.
- **Mapeo** `S → T` (arreglos y funciones): `#(S → T) = #T^{#S}`.
- **Conjunto potencia** `℘(S)` (`set`): `#℘(S) = 2^{#S}`.
- **Polimorfismo:** un politipo como `∀α. α → α` describe una familia de tipos.

## Confusiones y errores frecuentes
- Invertir la base y el exponente en el mapeo: `#(Dia → Bool) = 2³`, no `3²`.
- Tratar una `union` de C sin etiqueta como suma disyunta: sin etiqueta no se sabe qué variante está activa.
- Olvidar que un arreglo `T[n]` es un mapeo `{0, …, n−1} → T`.

## Lo que el original deja flojo
La clase presenta las construcciones; las cardinalidades y el polimorfismo los añadió el apunte. Practica la representación formal de declaraciones reales, que es lo que pide el examen.

## Conexiones
- Tema 03: tipos recursivos (listas, árboles) se definen con suma y producto.
- Autómatas, tema 01: `data` de Haskell es una suma de productos.

## Autoevaluación rápida
1. ¿Qué construcción representa un `struct`? ¿Y una `union`?
2. ¿Cuántos valores tiene `Bool × Bool × Bool`?
3. ¿Qué tipo formal tiene `int a[5]`?

## Fuentes originales

- [[Humano/Materias/EstructuraYSemantica22025/cap2/Cap 2. Teoría de valores y tipos]]
- [[Humano/Materias/EstructuraYSemantica22025/cap2/cap2_Tipos.pdf]]
- [[Humano/Materias/EstructuraYSemantica22025/cap2/Cap2p1.excalidraw]]
- [[Humano/Materias/EstructuraYSemantica22025/cap2/TiposCompuestos.excalidraw]]
- [[Humano/Materias/EstructuraYSemantica22025/cap2/productoCartesiano.excalidraw]]
- [[Humano/Materias/EstructuraYSemantica22025/cap2/Union Disyunta.excalidraw]]
- [[Humano/Materias/EstructuraYSemantica22025/cap2/UnionDisyuntaRep.excalidraw]]
- [[Humano/Materias/EstructuraYSemantica22025/cap2/Mapeos.excalidraw]]
- [[Humano/Materias/EstructuraYSemantica22025/cap2/ConjuntoPotencia.excalidraw]]
- [[Humano/Materias/EstructuraYSemantica22025/cap2/Division de tipos.canvas]]
- [[Humano/Materias/EstructuraYSemantica22025/cap2/ResolPractica.excalidraw]]
- [[Humano/Materias/EstructuraYSemantica22025/Examenes pasados/Ejercicios_pp.pdf]]

## Retroalimentación

Crea un comentario con `./estudiar.sh comentar`. Los comentarios se conservan fuera de esta nota para no perderlos al regenerar.
