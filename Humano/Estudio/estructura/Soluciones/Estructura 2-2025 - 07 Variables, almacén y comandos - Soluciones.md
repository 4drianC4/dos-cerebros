---
origen: ia
estado: pendiente_revision_humana
perfil: estudio
materia: estructura
tipo: soluciones
ejecucion: 20261126T133728-eea4097d
fuentes: ["Humano/Materias/EstructuraYSemantica22025/cap4/cap4. Expresiones y sentencias de asignación - Expresiones y comandos.md", "Humano/Materias/EstructuraYSemantica22025/cap4/Arreglos.excalidraw.md", "Humano/Materias/EstructuraYSemantica22025/cap4/Comandos.excalidraw.md", "Humano/Materias/EstructuraYSemantica22025/cap4/referencias-colgantes.excalidraw.md", "Humano/Materias/EstructuraYSemantica22025/cap4/cap4_Expresiones_Asignaciones.pdf"]
tags: [dos-cerebros, ia, soluciones, estructura]
---
# Estructura y Semántica 2/2025 · 07 Variables, almacén y comandos · Soluciones

> [!warning] Propuesta de IA
> Pendiente de revisión humana. No sustituye las fuentes ni acredita dominio.

[[Humano/Estudio/estructura/Estructura 2-2025 - Mapa de estudio|Mapa de estudio]] · [[Humano/Estudio/estructura/Apuntes/Estructura 2-2025 - 07 Variables, almacén y comandos|Apunte]] · [[Humano/Estudio/estructura/Observaciones/Estructura 2-2025 - 07 Variables, almacén y comandos - Observaciones|Observaciones]] · [[Humano/Estudio/estructura/Practicas/Estructura 2-2025 - 07 Variables, almacén y comandos - Práctica|Práctica]]

### Solución P1
a) estática · b) estática (alcance local) · c) de pila · d) de montículo explícita (el puntero `p` es de pila) · e) de montículo implícita (la libera el recolector).

### Solución P2
`x` vive solo durante la activación de `g`; al volver, `p` apunta a una celda liberada: **referencia colgante** (comportamiento indefinido).
Con `free`: `int *q = malloc(4); free(q); *q = 3;`.

### Solución P3
l-valor: `a[i]` (la ubicación donde se guarda). r-valores: `a[i + 1]`, `x` y también `i` (se usa su contenido para calcular la ubicación).

### Solución P4
La primera celda queda **inaccesible**: es basura y produce una fuga de memoria en C. Con recolector, la celda se detecta como no alcanzable y se libera automáticamente.

## Fuentes originales

- [[Humano/Materias/EstructuraYSemantica22025/cap4/cap4. Expresiones y sentencias de asignación - Expresiones y comandos]]
- [[Humano/Materias/EstructuraYSemantica22025/cap4/Arreglos.excalidraw]]
- [[Humano/Materias/EstructuraYSemantica22025/cap4/Comandos.excalidraw]]
- [[Humano/Materias/EstructuraYSemantica22025/cap4/referencias-colgantes.excalidraw]]
- [[Humano/Materias/EstructuraYSemantica22025/cap4/cap4_Expresiones_Asignaciones.pdf]]

## Retroalimentación

Crea un comentario con `./estudiar.sh comentar`. Los comentarios se conservan fuera de esta nota para no perderlos al regenerar.
