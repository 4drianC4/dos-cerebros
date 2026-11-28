---
origen: ia
estado: pendiente_revision_humana
perfil: estudio
materia: estructura
tipo: practica
ejecucion: 20261126T133640-714b85b8
fuentes: ["Humano/Materias/EstructuraYSemantica22025/cap6/Cap6. Lenguajes de programación funcional.md", "Humano/Materias/EstructuraYSemantica22025/cap6/expresionesLambda.excalidraw.md", "Humano/Materias/EstructuraYSemantica22025/cap6/AplicacionDeFuncionesLambda.excalidraw.md", "Humano/Materias/EstructuraYSemantica22025/cap6/OcurrenciaDeUnTermino.excalidraw.md", "Humano/Materias/EstructuraYSemantica22025/cap6/ReduccionLambda.excalidraw.md", "Humano/Materias/EstructuraYSemantica22025/cap6/FormaNormal.excalidraw.md", "Humano/Materias/EstructuraYSemantica22025/cap6/Logica.excalidraw.md", "Humano/Materias/EstructuraYSemantica22025/cap6/LP_Funcional.pdf", "Humano/Materias/EstructuraYSemantica22025/Practica Segundo Parcial/spejemplo2.excalidraw.md", "Humano/Materias/EstructuraYSemantica22025/Practica Segundo Parcial/ejemplo_examen.pdf", "Humano/Materias/EstructuraYSemantica22025/Practica Segundo Parcial/ejerciciosSegundo.pdf", "Humano/Materias/EstructuraYSemantica22025/Practica Segundo Parcial/EX_SEG.pdf"]
tags: [dos-cerebros, ia, practica, estructura]
---
# Estructura y Semántica 2/2025 · 11 Cálculo lambda · Práctica

> [!warning] Propuesta de IA
> Pendiente de revisión humana. No sustituye las fuentes ni acredita dominio.

[[Humano/Estudio/estructura/Estructura 2-2025 - Mapa de estudio|Mapa de estudio]] · [[Humano/Estudio/estructura/Apuntes/Estructura 2-2025 - 11 Cálculo lambda|Apunte]] · [[Humano/Estudio/estructura/Observaciones/Estructura 2-2025 - 11 Cálculo lambda - Observaciones|Observaciones]] · [[Humano/Estudio/estructura/Soluciones/Estructura 2-2025 - 11 Cálculo lambda - Soluciones|Soluciones]]

Resuelve sin mirar el apunte. Niveles: ● recordar · ●● aplicar · ●●● analizar.

### P1 · ●● Libres y ligadas
Indica las variables libres de: (a) `λx. x y z`; (b) `(λx. x)(λy. y x)`; (c) `λx. λy. x (λz. z y w)`.
[[Humano/Estudio/estructura/Soluciones/Estructura 2-2025 - 11 Cálculo lambda - Soluciones#Solución P1|Ver solución]]

### P2 · ●● β-reducción
Reduce a forma normal: (a) `(λx. λy. x) a b`; (b) `(λx. x x)(λy. y)`; (c) `(λf. λx. f (f x)) (λz. z + 1) 0` (con `+` como primitiva).
[[Humano/Estudio/estructura/Soluciones/Estructura 2-2025 - 11 Cálculo lambda - Soluciones#Solución P2|Ver solución]]

### P3 · ●● Captura
Reduce `(λx. λy. x y) y` correctamente y explica qué error se comete si no se renombra.
[[Humano/Estudio/estructura/Soluciones/Estructura 2-2025 - 11 Cálculo lambda - Soluciones#Solución P3|Ver solución]]

### P4 · ●●● Church
Con `TRUE = λa. λb. a`, `FALSE = λa. λb. b`, `AND = λp. λq. p q p` y `SUCC = λn. λf. λx. f (n f x)`, reduce `AND TRUE FALSE` y `SUCC 1`, siendo `1 = λf. λx. f x`.
[[Humano/Estudio/estructura/Soluciones/Estructura 2-2025 - 11 Cálculo lambda - Soluciones#Solución P4|Ver solución]]

### P5 · ●● Orden de reducción
Reduce `(λx. y) Ω` en orden normal y en orden aplicativo, con `Ω = (λx. x x)(λx. x x)`.
[[Humano/Estudio/estructura/Soluciones/Estructura 2-2025 - 11 Cálculo lambda - Soluciones#Solución P5|Ver solución]]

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
