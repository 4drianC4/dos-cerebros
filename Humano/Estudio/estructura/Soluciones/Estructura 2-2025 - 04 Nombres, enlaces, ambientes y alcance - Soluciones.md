---
origen: ia
estado: pendiente_revision_humana
perfil: estudio
materia: estructura
tipo: soluciones
ejecucion: 20261126T133728-eea4097d
fuentes: ["Humano/Materias/EstructuraYSemantica22025/cap3/Cap3. Nombres, enlaces y ambientes.md", "Humano/Materias/EstructuraYSemantica22025/cap3/Cap3_Nombre_Enlaces.pdf", "Humano/Materias/EstructuraYSemantica22025/cap3/Identificador.excalidraw.md", "Humano/Materias/EstructuraYSemantica22025/cap3/EnlacesYAmbientes.excalidraw.md", "Humano/Materias/EstructuraYSemantica22025/cap3/Alcance.excalidraw.md", "Humano/Materias/EstructuraYSemantica22025/cap3/ReglasdeAlcances.excalidraw.md"]
tags: [dos-cerebros, ia, soluciones, estructura]
---
# Estructura y Semántica 2/2025 · 04 Nombres, enlaces, ambientes y alcance · Soluciones

> [!warning] Propuesta de IA
> Pendiente de revisión humana. No sustituye las fuentes ni acredita dominio.

[[Humano/Estudio/estructura/Estructura 2-2025 - Mapa de estudio|Mapa de estudio]] · [[Humano/Estudio/estructura/Apuntes/Estructura 2-2025 - 04 Nombres, enlaces, ambientes y alcance|Apunte]] · [[Humano/Estudio/estructura/Observaciones/Estructura 2-2025 - 04 Nombres, enlaces, ambientes y alcance - Observaciones|Observaciones]] · [[Humano/Estudio/estructura/Practicas/Estructura 2-2025 - 04 Nombres, enlaces, ambientes y alcance - Práctica|Práctica]]

### Solución P1
**Enlace:** asociación entre un identificador y una entidad. **Ambiente:** conjunto de enlaces vigentes en un punto. **Bloque:** construcción que agrupa declaraciones y delimita su visibilidad. **Alcance:** región del texto donde un enlace es visible.

### Solución P2
- **Estático:** `g` siempre ve la `x` global → imprime `1 1 1`.
- **Dinámico:** `g()` desde `main` → 1; `f()` → la `x` más reciente es la de `f` → 2; `h()` llama a `f`, que declara su propia `x = 2` → 2. Imprime `1 2 2`.

### Solución P3
Enlace: la `x` de `let x` y la `y` de `let y`. Aplicadas: la `x` en `x + 1`, y la `x` y la `y` en `x * y`. Valor: `y = 6`, `5 · 6 = 30`.

### Solución P4

| | Tiempo de vida | Alcance |
|---|---|---|
| a) local automática | la activación de la función | su bloque |
| b) `static` local | todo el programa | su función |
| c) global | todo el programa | todo el archivo o programa |
| d) `malloc` | desde `malloc` hasta `free` | no tiene nombre propio; se accede por punteros |

## Fuentes originales

- [[Humano/Materias/EstructuraYSemantica22025/cap3/Cap3. Nombres, enlaces y ambientes]]
- [[Humano/Materias/EstructuraYSemantica22025/cap3/Cap3_Nombre_Enlaces.pdf]]
- [[Humano/Materias/EstructuraYSemantica22025/cap3/Identificador.excalidraw]]
- [[Humano/Materias/EstructuraYSemantica22025/cap3/EnlacesYAmbientes.excalidraw]]
- [[Humano/Materias/EstructuraYSemantica22025/cap3/Alcance.excalidraw]]
- [[Humano/Materias/EstructuraYSemantica22025/cap3/ReglasdeAlcances.excalidraw]]

## Retroalimentación

Crea un comentario con `./estudiar.sh comentar`. Los comentarios se conservan fuera de esta nota para no perderlos al regenerar.
