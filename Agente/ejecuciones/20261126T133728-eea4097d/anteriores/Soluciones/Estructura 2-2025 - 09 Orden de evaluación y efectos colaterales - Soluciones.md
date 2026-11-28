---
origen: ia
estado: pendiente_revision_humana
perfil: estudio
materia: estructura
tipo: soluciones
ejecucion: 20261126T133640-714b85b8
fuentes: ["Humano/Materias/EstructuraYSemantica22025/cap5/Cap 5. Estructuras y semántica de lenguajes de programación.md", "Humano/Materias/EstructuraYSemantica22025/cap5/OrdenDeEvaluacion.excalidraw.md", "Humano/Materias/EstructuraYSemantica22025/cap5/efectoColateral.excalidraw.md", "Humano/Materias/EstructuraYSemantica22025/cap5/Preguntas.excalidraw.md", "Humano/Materias/EstructuraYSemantica22025/Examenes pasados/EJERCICIOS_2025.pdf", "Humano/Materias/EstructuraYSemantica22025/Examenes pasados/Ejercicios_pp.pdf"]
tags: [dos-cerebros, ia, soluciones, estructura]
---
# Estructura y Semántica 2/2025 · 09 Orden de evaluación y efectos colaterales · Soluciones

> [!warning] Propuesta de IA
> Pendiente de revisión humana. No sustituye las fuentes ni acredita dominio.

[[Humano/Estudio/estructura/Estructura 2-2025 - Mapa de estudio|Mapa de estudio]] · [[Humano/Estudio/estructura/Apuntes/Estructura 2-2025 - 09 Orden de evaluación y efectos colaterales|Apunte]] · [[Humano/Estudio/estructura/Observaciones/Estructura 2-2025 - 09 Orden de evaluación y efectos colaterales - Observaciones|Observaciones]] · [[Humano/Estudio/estructura/Practicas/Estructura 2-2025 - 09 Orden de evaluación y efectos colaterales - Práctica|Práctica]]

### Solución P1
- **Voraz:** `cuad 5` → `5 * 5` → 25. **1 suma.**
- **Normal:** `(2 + 3) * (2 + 3)` → `5 * 5` → 25. **2 sumas.**
- **Perezosa:** `(2 + 3)` se comparte; se calcula una vez → 25. **1 suma.**

### Solución P2
Voraz: evalúa `bucle` antes de entrar → **no termina**. Perezosa: `y` no se usa → devuelve **5**.

### Solución P3
a) Sí (siempre necesita `x`). b) No en `y`: si `x > 0`, `y` no se evalúa. c) No en `y`.

### Solución P4
Voraz: `inc()` una vez → `x = 1` → **2** (`c = 1`). Normal: cada uso reevalúa `inc()` → `1 + 2 = ` **3** (`c = 2`). Con efectos colaterales, el resultado depende del orden de evaluación: se pierde la **transparencia referencial** (y no aplica Church-Rosser).

## Fuentes originales

- [[Humano/Materias/EstructuraYSemantica22025/cap5/Cap 5. Estructuras y semántica de lenguajes de programación]]
- [[Humano/Materias/EstructuraYSemantica22025/cap5/OrdenDeEvaluacion.excalidraw]]
- [[Humano/Materias/EstructuraYSemantica22025/cap5/efectoColateral.excalidraw]]
- [[Humano/Materias/EstructuraYSemantica22025/cap5/Preguntas.excalidraw]]
- [[Humano/Materias/EstructuraYSemantica22025/Examenes pasados/EJERCICIOS_2025.pdf]]
- [[Humano/Materias/EstructuraYSemantica22025/Examenes pasados/Ejercicios_pp.pdf]]

## Retroalimentación

Crea un comentario con `./estudiar.sh comentar`. Los comentarios se conservan fuera de esta nota para no perderlos al regenerar.
