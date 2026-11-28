---
origen: ia
estado: pendiente_revision_humana
perfil: estudio
materia: estructura
tipo: practica
ejecucion: 20261126T133728-eea4097d
fuentes: ["Humano/Materias/EstructuraYSemantica22025/cap5/Cap 5. Estructuras y semántica de lenguajes de programación.md", "Humano/Materias/EstructuraYSemantica22025/cap5/Cap5_Subprogramas.pdf", "Humano/Materias/EstructuraYSemantica22025/cap5/introduccion.excalidraw.md", "Humano/Materias/EstructuraYSemantica22025/cap5/funcion.excalidraw.md", "Humano/Materias/EstructuraYSemantica22025/cap5/ParametrosyArgumentos.excalidraw.md", "Humano/Materias/EstructuraYSemantica22025/cap5/Mecanismodepasodeparametros.excalidraw.md", "Humano/Materias/EstructuraYSemantica22025/cap5/PasoDeParametrosPorDefinicion.excalidraw.md", "Humano/Materias/EstructuraYSemantica22025/Examenes pasados/EJERCICIOS_2025.pdf", "Humano/Materias/EstructuraYSemantica22025/Examenes pasados/ejemplo_examen1.pdf", "Humano/Materias/EstructuraYSemantica22025/Examenes pasados/ExamenPP1.excalidraw.md", "Humano/Materias/EstructuraYSemantica22025/Examenes pasados/Drawing 2025-09-29 11.40.02.excalidraw.md"]
tags: [dos-cerebros, ia, practica, estructura]
---
# Estructura y Semántica 2/2025 · 08 Subprogramas y paso de parámetros · Práctica

> [!warning] Propuesta de IA
> Pendiente de revisión humana. No sustituye las fuentes ni acredita dominio.

[[Humano/Estudio/estructura/Estructura 2-2025 - Mapa de estudio|Mapa de estudio]] · [[Humano/Estudio/estructura/Apuntes/Estructura 2-2025 - 08 Subprogramas y paso de parámetros|Apunte]] · [[Humano/Estudio/estructura/Observaciones/Estructura 2-2025 - 08 Subprogramas y paso de parámetros - Observaciones|Observaciones]] · [[Humano/Estudio/estructura/Soluciones/Estructura 2-2025 - 08 Subprogramas y paso de parámetros - Soluciones|Soluciones]]

Resuelve sin mirar el apunte. Niveles: ● recordar · ●● aplicar · ●●● analizar.

### P1 · ● Mecanismos
Describe los mecanismos valor, resultado, valor-resultado, referencia y nombre.
[[Humano/Estudio/estructura/Soluciones/Estructura 2-2025 - 08 Subprogramas y paso de parámetros - Soluciones#Solución P1|Ver solución]]

### P2 · ●●● Cuatro mecanismos, un programa
```
var i: integer; a: array[1..2] of integer
procedure p(x: integer)
begin  i := i + 1; x := x + 2  end
begin  i := 1; a[1] := 10; a[2] := 20; p(a[i]); print(a[1], a[2])  end
```
¿Qué imprime con paso por valor, referencia, valor-resultado y nombre?
[[Humano/Estudio/estructura/Soluciones/Estructura 2-2025 - 08 Subprogramas y paso de parámetros - Soluciones#Solución P2|Ver solución]]

### P3 · ●● Alias
```
procedure q(x, y)  begin  x := x + 1; y := y + 1  end
a := 0; q(a, a); print(a)
```
¿Qué imprime con referencia y con valor-resultado?
[[Humano/Estudio/estructura/Soluciones/Estructura 2-2025 - 08 Subprogramas y paso de parámetros - Soluciones#Solución P3|Ver solución]]

### P4 · ●● Intercambio
¿Funciona `swap(x, y)` con paso por valor? ¿Y por referencia? Escribe la versión de C que funciona.
[[Humano/Estudio/estructura/Soluciones/Estructura 2-2025 - 08 Subprogramas y paso de parámetros - Soluciones#Solución P4|Ver solución]]

## Fuentes originales

- [[Humano/Materias/EstructuraYSemantica22025/cap5/Cap 5. Estructuras y semántica de lenguajes de programación]]
- [[Humano/Materias/EstructuraYSemantica22025/cap5/Cap5_Subprogramas.pdf]]
- [[Humano/Materias/EstructuraYSemantica22025/cap5/introduccion.excalidraw]]
- [[Humano/Materias/EstructuraYSemantica22025/cap5/funcion.excalidraw]]
- [[Humano/Materias/EstructuraYSemantica22025/cap5/ParametrosyArgumentos.excalidraw]]
- [[Humano/Materias/EstructuraYSemantica22025/cap5/Mecanismodepasodeparametros.excalidraw]]
- [[Humano/Materias/EstructuraYSemantica22025/cap5/PasoDeParametrosPorDefinicion.excalidraw]]
- [[Humano/Materias/EstructuraYSemantica22025/Examenes pasados/EJERCICIOS_2025.pdf]]
- [[Humano/Materias/EstructuraYSemantica22025/Examenes pasados/ejemplo_examen1.pdf]]
- [[Humano/Materias/EstructuraYSemantica22025/Examenes pasados/ExamenPP1.excalidraw]]
- [[Humano/Materias/EstructuraYSemantica22025/Examenes pasados/Drawing 2025-09-29 11.40.02.excalidraw]]

## Retroalimentación

Crea un comentario con `./estudiar.sh comentar`. Los comentarios se conservan fuera de esta nota para no perderlos al regenerar.
