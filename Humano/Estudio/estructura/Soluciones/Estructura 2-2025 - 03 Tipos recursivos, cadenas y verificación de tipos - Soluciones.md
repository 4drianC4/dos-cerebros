---
origen: ia
estado: pendiente_revision_humana
perfil: estudio
materia: estructura
tipo: soluciones
ejecucion: 20261126T133728-eea4097d
fuentes: ["Humano/Materias/EstructuraYSemantica22025/cap2/Cap 2. Teoría de valores y tipos.md", "Humano/Materias/EstructuraYSemantica22025/cap2/TiposRecursivos.excalidraw.md", "Humano/Materias/EstructuraYSemantica22025/cap2/Ejemplo cadena.excalidraw.md", "Humano/Materias/EstructuraYSemantica22025/cap2/VerificacionDeTipos.excalidraw.md", "Humano/Materias/EstructuraYSemantica22025/cap2/cap2_Tipos.pdf"]
tags: [dos-cerebros, ia, soluciones, estructura]
---
# Estructura y Semántica 2/2025 · 03 Tipos recursivos, cadenas y verificación de tipos · Soluciones

> [!warning] Propuesta de IA
> Pendiente de revisión humana. No sustituye las fuentes ni acredita dominio.

[[Humano/Estudio/estructura/Estructura 2-2025 - Mapa de estudio|Mapa de estudio]] · [[Humano/Estudio/estructura/Apuntes/Estructura 2-2025 - 03 Tipos recursivos, cadenas y verificación de tipos|Apunte]] · [[Humano/Estudio/estructura/Observaciones/Estructura 2-2025 - 03 Tipos recursivos, cadenas y verificación de tipos - Observaciones|Observaciones]] · [[Humano/Estudio/estructura/Practicas/Estructura 2-2025 - 03 Tipos recursivos, cadenas y verificación de tipos - Práctica|Práctica]]

### Solución P1
a) `ListaInt = Unit + (Int × ListaInt)`
b) `Arbol = Unit + (Arbol × Int × Arbol)`
c) `Nat = Unit + Nat` (cero, o sucesor de un natural)

### Solución P2

| Lenguaje | Verificación | Fuerza |
|---|---|---|
| C | estática | débil (conversiones implícitas, punteros) |
| Java | estática | fuerte |
| Python | dinámica | fuerte |
| JavaScript | dinámica | débil |
| Haskell | estática (con inferencia) | fuerte |

### Solución P3
a) `TypeError` en tiempo de ejecución (fuerte y dinámico).
b) `"34"`: convierte 4 a cadena (débil).
c) Compila con una conversión implícita: `x = 3` (pierde decimales).
d) Error de tipos al compilar: `Bool` no es instancia de `Num`.

### Solución P4
Estructural: `A`, `B` y `C` son equivalentes (misma forma). Nominal: `A` y `C` son el mismo tipo (`C` es un alias de `A`), `B` es distinto. C usa equivalencia **nominal** para `struct`; `typedef` solo crea un alias.

## Fuentes originales

- [[Humano/Materias/EstructuraYSemantica22025/cap2/Cap 2. Teoría de valores y tipos]]
- [[Humano/Materias/EstructuraYSemantica22025/cap2/TiposRecursivos.excalidraw]]
- [[Humano/Materias/EstructuraYSemantica22025/cap2/Ejemplo cadena.excalidraw]]
- [[Humano/Materias/EstructuraYSemantica22025/cap2/VerificacionDeTipos.excalidraw]]
- [[Humano/Materias/EstructuraYSemantica22025/cap2/cap2_Tipos.pdf]]

## Retroalimentación

Crea un comentario con `./estudiar.sh comentar`. Los comentarios se conservan fuera de esta nota para no perderlos al regenerar.
