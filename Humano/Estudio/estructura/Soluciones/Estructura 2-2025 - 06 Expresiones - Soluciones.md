---
origen: ia
estado: pendiente_revision_humana
perfil: estudio
materia: estructura
tipo: soluciones
ejecucion: 20261126T133728-eea4097d
fuentes: ["Humano/Materias/EstructuraYSemantica22025/cap4/cap4. Expresiones y sentencias de asignación - Expresiones y comandos.md", "Humano/Materias/EstructuraYSemantica22025/cap4/cap4_Expresiones_Asignaciones.pdf", "Humano/Materias/EstructuraYSemantica22025/cap4/expresiones.excalidraw.md", "Humano/Materias/EstructuraYSemantica22025/cap4/ExpresionComando.excalidraw.md"]
tags: [dos-cerebros, ia, soluciones, estructura]
---
# Estructura y Semántica 2/2025 · 06 Expresiones · Soluciones

> [!warning] Propuesta de IA
> Pendiente de revisión humana. No sustituye las fuentes ni acredita dominio.

[[Humano/Estudio/estructura/Estructura 2-2025 - Mapa de estudio|Mapa de estudio]] · [[Humano/Estudio/estructura/Apuntes/Estructura 2-2025 - 06 Expresiones|Apunte]] · [[Humano/Estudio/estructura/Observaciones/Estructura 2-2025 - 06 Expresiones - Observaciones|Observaciones]] · [[Humano/Estudio/estructura/Practicas/Estructura 2-2025 - 06 Expresiones - Práctica|Práctica]]

### Solución P1
a) `2 + 12 − 1 = 13` · b) `(20 / 4) / 5 = 1` (asociatividad izquierda) · c) `(1 < 2) == 1` → `1 == 1` → `1` · d) `2 ** (3 ** 2) = 2⁹ = 512` (asociatividad derecha).

### Solución P2
Primer `if`: `i != 0` es falso → no evalúa `10 / i` (evita dividir por cero) → no imprime. Segundo: `i == 0` es verdadero → no llama a `f` → imprime `B`.
Con `&` se evaluaría `10 / i`: **división por cero**.

### Solución P3
Si se evalúa primero `a`: `1 + 3 = 4`. Si primero `f()`: `a` pasa a 11 → `11 + 3 = 14`. C no especifica el orden, así que ambos resultados son posibles: el efecto colateral de `f` hace que el programa dependa del compilador.

### Solución P4
Literal `42`; agregado `{1, 2, 3}` o `(3, "a")`; condicional `x > 0 ? x : -x` o `if x > 0 then x else -x`; llamada `max(a, b)`.

## Fuentes originales

- [[Humano/Materias/EstructuraYSemantica22025/cap4/cap4. Expresiones y sentencias de asignación - Expresiones y comandos]]
- [[Humano/Materias/EstructuraYSemantica22025/cap4/cap4_Expresiones_Asignaciones.pdf]]
- [[Humano/Materias/EstructuraYSemantica22025/cap4/expresiones.excalidraw]]
- [[Humano/Materias/EstructuraYSemantica22025/cap4/ExpresionComando.excalidraw]]

## Retroalimentación

Crea un comentario con `./estudiar.sh comentar`. Los comentarios se conservan fuera de esta nota para no perderlos al regenerar.
