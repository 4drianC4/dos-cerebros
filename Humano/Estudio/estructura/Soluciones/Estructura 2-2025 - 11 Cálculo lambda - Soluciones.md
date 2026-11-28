---
origen: ia
estado: pendiente_revision_humana
perfil: estudio
materia: estructura
tipo: soluciones
ejecucion: 20261126T133728-eea4097d
fuentes: ["Humano/Materias/EstructuraYSemantica22025/cap6/Cap6. Lenguajes de programación funcional.md", "Humano/Materias/EstructuraYSemantica22025/cap6/expresionesLambda.excalidraw.md", "Humano/Materias/EstructuraYSemantica22025/cap6/AplicacionDeFuncionesLambda.excalidraw.md", "Humano/Materias/EstructuraYSemantica22025/cap6/OcurrenciaDeUnTermino.excalidraw.md", "Humano/Materias/EstructuraYSemantica22025/cap6/ReduccionLambda.excalidraw.md", "Humano/Materias/EstructuraYSemantica22025/cap6/FormaNormal.excalidraw.md", "Humano/Materias/EstructuraYSemantica22025/cap6/Logica.excalidraw.md", "Humano/Materias/EstructuraYSemantica22025/cap6/LP_Funcional.pdf", "Humano/Materias/EstructuraYSemantica22025/Practica Segundo Parcial/spejemplo2.excalidraw.md", "Humano/Materias/EstructuraYSemantica22025/Practica Segundo Parcial/ejemplo_examen.pdf", "Humano/Materias/EstructuraYSemantica22025/Practica Segundo Parcial/ejerciciosSegundo.pdf", "Humano/Materias/EstructuraYSemantica22025/Practica Segundo Parcial/EX_SEG.pdf"]
tags: [dos-cerebros, ia, soluciones, estructura]
---
# Estructura y Semántica 2/2025 · 11 Cálculo lambda · Soluciones

> [!warning] Propuesta de IA
> Pendiente de revisión humana. No sustituye las fuentes ni acredita dominio.

[[Humano/Estudio/estructura/Estructura 2-2025 - Mapa de estudio|Mapa de estudio]] · [[Humano/Estudio/estructura/Apuntes/Estructura 2-2025 - 11 Cálculo lambda|Apunte]] · [[Humano/Estudio/estructura/Observaciones/Estructura 2-2025 - 11 Cálculo lambda - Observaciones|Observaciones]] · [[Humano/Estudio/estructura/Practicas/Estructura 2-2025 - 11 Cálculo lambda - Práctica|Práctica]]

### Solución P1
a) `y, z` · b) `x` (la del segundo término; la primera `x` está ligada) · c) `w` (`y` está ligada por `λy`).

### Solución P2
a) `(λy. a) b → a`.
b) `(λy. y)(λy. y) → λy. y`.
c) `(λx. (λz. z + 1) ((λz. z + 1) x)) 0 → (λz. z + 1) ((λz. z + 1) 0) → (λz. z + 1) 1 → 2`.

### Solución P3
La `y` libre del argumento quedaría capturada por `λy`. Se renombra primero: `(λx. λy'. x y') y → λy'. y y'`.
Sin renombrar se obtendría `λy. y y`, que tiene otro significado (la `y` libre pasó a estar ligada).

### Solución P4
- `AND TRUE FALSE → TRUE FALSE TRUE → (λa. λb. a) FALSE TRUE → FALSE`.
- `SUCC 1 → λf. λx. f (1 f x) → λf. λx. f ((λx. f x) x) → λf. λx. f (f x) = 2`.

### Solución P5
Normal: el redex externo se reduce primero → `y` (el argumento se descarta sin evaluarse). Aplicativo: intenta reducir `Ω`, que se reduce a sí mismo → **no termina**.

## Fuentes originales

- [[Humano/Materias/EstructuraYSemantica22025/cap6/Cap6. Lenguajes de programación funcional]]
- [[Humano/Materias/EstructuraYSemantica22025/cap6/expresionesLambda.excalidraw]]
- [[Humano/Materias/EstructuraYSemantica22025/cap6/AplicacionDeFuncionesLambda.excalidraw]]
- [[Humano/Materias/EstructuraYSemantica22025/cap6/OcurrenciaDeUnTermino.excalidraw]]
- [[Humano/Materias/EstructuraYSemantica22025/cap6/ReduccionLambda.excalidraw]]
- [[Humano/Materias/EstructuraYSemantica22025/cap6/FormaNormal.excalidraw]]
- [[Humano/Materias/EstructuraYSemantica22025/cap6/Logica.excalidraw]]
- [[Humano/Materias/EstructuraYSemantica22025/cap6/LP_Funcional.pdf]]
- [[Humano/Materias/EstructuraYSemantica22025/Practica Segundo Parcial/spejemplo2.excalidraw]]
- [[Humano/Materias/EstructuraYSemantica22025/Practica Segundo Parcial/ejemplo_examen.pdf]]
- [[Humano/Materias/EstructuraYSemantica22025/Practica Segundo Parcial/ejerciciosSegundo.pdf]]
- [[Humano/Materias/EstructuraYSemantica22025/Practica Segundo Parcial/EX_SEG.pdf]]

## Retroalimentación

Crea un comentario con `./estudiar.sh comentar`. Los comentarios se conservan fuera de esta nota para no perderlos al regenerar.
