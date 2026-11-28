---
origen: ia
estado: pendiente_revision_humana
perfil: estudio
materia: estructura
tipo: practica
ejecucion: 20261126T133640-714b85b8
fuentes: ["Humano/Materias/EstructuraYSemantica22025/cap2/Cap 2. Teoría de valores y tipos.md", "Humano/Materias/EstructuraYSemantica22025/cap2/cap2_Tipos.pdf", "Humano/Materias/EstructuraYSemantica22025/cap2/Cap2p1.excalidraw.md", "Humano/Materias/EstructuraYSemantica22025/cap2/TiposCompuestos.excalidraw.md", "Humano/Materias/EstructuraYSemantica22025/cap2/productoCartesiano.excalidraw.md", "Humano/Materias/EstructuraYSemantica22025/cap2/Union Disyunta.excalidraw.md", "Humano/Materias/EstructuraYSemantica22025/cap2/UnionDisyuntaRep.excalidraw.md", "Humano/Materias/EstructuraYSemantica22025/cap2/Mapeos.excalidraw.md", "Humano/Materias/EstructuraYSemantica22025/cap2/ConjuntoPotencia.excalidraw.md", "Humano/Materias/EstructuraYSemantica22025/cap2/Division de tipos.canvas", "Humano/Materias/EstructuraYSemantica22025/cap2/ResolPractica.excalidraw.md", "Humano/Materias/EstructuraYSemantica22025/Examenes pasados/Ejercicios_pp.pdf"]
tags: [dos-cerebros, ia, practica, estructura]
---
# Estructura y Semántica 2/2025 · 02 Valores y tipos compuestos · Práctica

> [!warning] Propuesta de IA
> Pendiente de revisión humana. No sustituye las fuentes ni acredita dominio.

[[Humano/Estudio/estructura/Estructura 2-2025 - Mapa de estudio|Mapa de estudio]] · [[Humano/Estudio/estructura/Apuntes/Estructura 2-2025 - 02 Valores y tipos compuestos|Apunte]] · [[Humano/Estudio/estructura/Observaciones/Estructura 2-2025 - 02 Valores y tipos compuestos - Observaciones|Observaciones]] · [[Humano/Estudio/estructura/Soluciones/Estructura 2-2025 - 02 Valores y tipos compuestos - Soluciones|Soluciones]]

Resuelve sin mirar el apunte. Niveles: ● recordar · ●● aplicar · ●●● analizar.

### P1 · ●● Cardinalidades
Con `Bool = {V, F}` y `Color = {rojo, verde, azul}`, calcula: (a) `#(Bool × Color)`; (b) `#(Bool + Color)`; (c) `#(Color → Bool)`; (d) `#(Bool → Color)`; (e) `#℘(Color)`.
[[Humano/Estudio/estructura/Soluciones/Estructura 2-2025 - 02 Valores y tipos compuestos - Soluciones#Solución P1|Ver solución]]

### P2 · ●● Representación formal
Escribe el tipo formal de:
```c
enum Forma {CIRCULO, RECTANGULO};
struct Figura { enum Forma f; union { float radio; struct { float b, h; } rect; } d; };
```
[[Humano/Estudio/estructura/Soluciones/Estructura 2-2025 - 02 Valores y tipos compuestos - Soluciones#Solución P2|Ver solución]]

### P3 · ●● Arreglos como mapeos
¿Qué mapeo representa `bool m[3][2]`? ¿Cuántos valores posibles tiene?
[[Humano/Estudio/estructura/Soluciones/Estructura 2-2025 - 02 Valores y tipos compuestos - Soluciones#Solución P3|Ver solución]]

### P4 · ●●● Diseño con tipos
Modela en Haskell (con `data`) una figura que puede ser círculo (radio) o rectángulo (base, altura) y escribe `area`. Relaciónalo con P2: ¿qué ventaja tiene la suma etiquetada frente a la `union` de C?
[[Humano/Estudio/estructura/Soluciones/Estructura 2-2025 - 02 Valores y tipos compuestos - Soluciones#Solución P4|Ver solución]]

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
