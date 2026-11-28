---
origen: ia
estado: pendiente_revision_humana
perfil: estudio
materia: estructura
tipo: practica
ejecucion: 20261126T133640-714b85b8
fuentes: ["Humano/Materias/EstructuraYSemantica22025/cap2/Cap 2. Teoría de valores y tipos.md", "Humano/Materias/EstructuraYSemantica22025/cap2/TiposRecursivos.excalidraw.md", "Humano/Materias/EstructuraYSemantica22025/cap2/Ejemplo cadena.excalidraw.md", "Humano/Materias/EstructuraYSemantica22025/cap2/VerificacionDeTipos.excalidraw.md", "Humano/Materias/EstructuraYSemantica22025/cap2/cap2_Tipos.pdf"]
tags: [dos-cerebros, ia, practica, estructura]
---
# Estructura y Semántica 2/2025 · 03 Tipos recursivos, cadenas y verificación de tipos · Práctica

> [!warning] Propuesta de IA
> Pendiente de revisión humana. No sustituye las fuentes ni acredita dominio.

[[Humano/Estudio/estructura/Estructura 2-2025 - Mapa de estudio|Mapa de estudio]] · [[Humano/Estudio/estructura/Apuntes/Estructura 2-2025 - 03 Tipos recursivos, cadenas y verificación de tipos|Apunte]] · [[Humano/Estudio/estructura/Observaciones/Estructura 2-2025 - 03 Tipos recursivos, cadenas y verificación de tipos - Observaciones|Observaciones]] · [[Humano/Estudio/estructura/Soluciones/Estructura 2-2025 - 03 Tipos recursivos, cadenas y verificación de tipos - Soluciones|Soluciones]]

Resuelve sin mirar el apunte. Niveles: ● recordar · ●● aplicar · ●●● analizar.

### P1 · ●● Ecuaciones de tipos
Escribe la ecuación de tipo de: (a) lista de enteros; (b) árbol binario con enteros en los nodos; (c) números naturales de Peano.
[[Humano/Estudio/estructura/Soluciones/Estructura 2-2025 - 03 Tipos recursivos, cadenas y verificación de tipos - Soluciones#Solución P1|Ver solución]]

### P2 · ●● Clasificar lenguajes
Clasifica como estático o dinámico y fuerte o débil: C, Java, Python, JavaScript, Haskell.
[[Humano/Estudio/estructura/Soluciones/Estructura 2-2025 - 03 Tipos recursivos, cadenas y verificación de tipos - Soluciones#Solución P2|Ver solución]]

### P3 · ●● ¿Error de tipos?
¿Qué ocurre en cada caso? (a) `"3" + 4` en Python; (b) `"3" + 4` en JavaScript; (c) `int x = 3.7;` en C; (d) `1 + True` en Haskell.
[[Humano/Estudio/estructura/Soluciones/Estructura 2-2025 - 03 Tipos recursivos, cadenas y verificación de tipos - Soluciones#Solución P3|Ver solución]]

### P4 · ●●● Equivalencia
```c
struct A { int x; int y; };
struct B { int x; int y; };
typedef struct A C;
```
¿Qué tipos son equivalentes con equivalencia estructural? ¿Y con nominal? ¿Cuál usa C?
[[Humano/Estudio/estructura/Soluciones/Estructura 2-2025 - 03 Tipos recursivos, cadenas y verificación de tipos - Soluciones#Solución P4|Ver solución]]

## Fuentes originales

- [[Humano/Materias/EstructuraYSemantica22025/cap2/Cap 2. Teoría de valores y tipos]]
- [[Humano/Materias/EstructuraYSemantica22025/cap2/TiposRecursivos.excalidraw]]
- [[Humano/Materias/EstructuraYSemantica22025/cap2/Ejemplo cadena.excalidraw]]
- [[Humano/Materias/EstructuraYSemantica22025/cap2/VerificacionDeTipos.excalidraw]]
- [[Humano/Materias/EstructuraYSemantica22025/cap2/cap2_Tipos.pdf]]

## Retroalimentación

Crea un comentario con `./estudiar.sh comentar`. Los comentarios se conservan fuera de esta nota para no perderlos al regenerar.
