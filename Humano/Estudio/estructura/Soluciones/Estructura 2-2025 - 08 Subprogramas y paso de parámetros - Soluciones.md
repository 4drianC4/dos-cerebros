---
origen: ia
estado: pendiente_revision_humana
perfil: estudio
materia: estructura
tipo: soluciones
ejecucion: 20261126T133728-eea4097d
fuentes: ["Humano/Materias/EstructuraYSemantica22025/cap5/Cap 5. Estructuras y semántica de lenguajes de programación.md", "Humano/Materias/EstructuraYSemantica22025/cap5/Cap5_Subprogramas.pdf", "Humano/Materias/EstructuraYSemantica22025/cap5/introduccion.excalidraw.md", "Humano/Materias/EstructuraYSemantica22025/cap5/funcion.excalidraw.md", "Humano/Materias/EstructuraYSemantica22025/cap5/ParametrosyArgumentos.excalidraw.md", "Humano/Materias/EstructuraYSemantica22025/cap5/Mecanismodepasodeparametros.excalidraw.md", "Humano/Materias/EstructuraYSemantica22025/cap5/PasoDeParametrosPorDefinicion.excalidraw.md", "Humano/Materias/EstructuraYSemantica22025/Examenes pasados/EJERCICIOS_2025.pdf", "Humano/Materias/EstructuraYSemantica22025/Examenes pasados/ejemplo_examen1.pdf", "Humano/Materias/EstructuraYSemantica22025/Examenes pasados/ExamenPP1.excalidraw.md", "Humano/Materias/EstructuraYSemantica22025/Examenes pasados/Drawing 2025-09-29 11.40.02.excalidraw.md"]
tags: [dos-cerebros, ia, soluciones, estructura]
---
# Estructura y Semántica 2/2025 · 08 Subprogramas y paso de parámetros · Soluciones

> [!warning] Propuesta de IA
> Pendiente de revisión humana. No sustituye las fuentes ni acredita dominio.

[[Humano/Estudio/estructura/Estructura 2-2025 - Mapa de estudio|Mapa de estudio]] · [[Humano/Estudio/estructura/Apuntes/Estructura 2-2025 - 08 Subprogramas y paso de parámetros|Apunte]] · [[Humano/Estudio/estructura/Observaciones/Estructura 2-2025 - 08 Subprogramas y paso de parámetros - Observaciones|Observaciones]] · [[Humano/Estudio/estructura/Practicas/Estructura 2-2025 - 08 Subprogramas y paso de parámetros - Práctica|Práctica]]

### Solución P1
- **Valor:** el formal recibe una copia; los cambios no salen.
- **Resultado:** el formal empieza sin valor; al terminar, su valor se copia al actual.
- **Valor-resultado:** copia al entrar y copia de vuelta al salir.
- **Referencia:** el formal es un alias de la variable actual; los cambios se ven de inmediato.
- **Nombre:** el argumento se sustituye textualmente y se **reevalúa** en cada uso.

### Solución P2

| Mecanismo | Qué pasa con `x` | Imprime |
|---|---|---|
| Valor | copia de `a[1] = 10`; cambia solo la copia | 10 20 |
| Referencia | alias de `a[1]` (dirección fijada al llamar) | 12 20 |
| Valor-resultado | copia 10 → 12, se copia a `a[1]` (dirección calculada al llamar) | 12 20 |
| Nombre | cada uso reevalúa `a[i]`; tras `i := 2`, `x` es `a[2]` | 10 22 |
(Si la implementación de valor-resultado recalcula la dirección al salir, copia a `a[2]` y daría `10 12`; por eso se especifica cuándo se calcula.)

### Solución P3
- **Referencia:** `x` e `y` son la misma celda: `a = 1`, luego `a = 2` → imprime **2**.
- **Valor-resultado:** `x = 1`, `y = 1` en copias; al salir se copian ambas a `a` → imprime **1**.

### Solución P4
Por valor no funciona (intercambia copias). Por referencia sí.
```c
void swap(int *x, int *y) { int t = *x; *x = *y; *y = t; }
swap(&a, &b);   /* se pasan direcciones por valor */
```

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
