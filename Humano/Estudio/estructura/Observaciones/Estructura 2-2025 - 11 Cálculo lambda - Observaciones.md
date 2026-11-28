---
origen: ia
estado: pendiente_revision_humana
perfil: estudio
materia: estructura
tipo: observaciones
ejecucion: 20261126T133728-eea4097d
fuentes: ["Humano/Materias/EstructuraYSemantica22025/cap6/Cap6. Lenguajes de programación funcional.md", "Humano/Materias/EstructuraYSemantica22025/cap6/expresionesLambda.excalidraw.md", "Humano/Materias/EstructuraYSemantica22025/cap6/AplicacionDeFuncionesLambda.excalidraw.md", "Humano/Materias/EstructuraYSemantica22025/cap6/OcurrenciaDeUnTermino.excalidraw.md", "Humano/Materias/EstructuraYSemantica22025/cap6/ReduccionLambda.excalidraw.md", "Humano/Materias/EstructuraYSemantica22025/cap6/FormaNormal.excalidraw.md", "Humano/Materias/EstructuraYSemantica22025/cap6/Logica.excalidraw.md", "Humano/Materias/EstructuraYSemantica22025/cap6/LP_Funcional.pdf", "Humano/Materias/EstructuraYSemantica22025/Practica Segundo Parcial/spejemplo2.excalidraw.md", "Humano/Materias/EstructuraYSemantica22025/Practica Segundo Parcial/ejemplo_examen.pdf", "Humano/Materias/EstructuraYSemantica22025/Practica Segundo Parcial/ejerciciosSegundo.pdf", "Humano/Materias/EstructuraYSemantica22025/Practica Segundo Parcial/EX_SEG.pdf"]
tags: [dos-cerebros, ia, observaciones, estructura]
---
# Estructura y Semántica 2/2025 · 11 Cálculo lambda · Observaciones

> [!warning] Propuesta de IA
> Pendiente de revisión humana. No sustituye las fuentes ni acredita dominio.

[[Humano/Estudio/estructura/Estructura 2-2025 - Mapa de estudio|Mapa de estudio]] · [[Humano/Estudio/estructura/Apuntes/Estructura 2-2025 - 11 Cálculo lambda|Apunte]] · [[Humano/Estudio/estructura/Practicas/Estructura 2-2025 - 11 Cálculo lambda - Práctica|Práctica]] · [[Humano/Estudio/estructura/Soluciones/Estructura 2-2025 - 11 Cálculo lambda - Soluciones|Soluciones]]

## Ideas clave
- Términos: variables `x`, abstracciones `λx. M` y aplicaciones `M N`. La aplicación asocia a la izquierda; el cuerpo de `λ` llega lo más a la derecha posible.
- **Variable ligada:** está dentro del alcance de un `λ` con su nombre. **Libre:** no lo está.
- **α-conversión:** renombrar variables ligadas. **β-reducción:** `(λx. M) N → M[x := N]`, evitando capturar variables libres de `N`.
- **Forma normal:** no tiene más β-redexes. El **orden normal** (redex más externo a la izquierda) la encuentra si existe.
- **Codificación de Church:** booleanos, numerales y operaciones como funciones. El **combinador Y** permite la recursión: `Y F = F (Y F)`.

## Confusiones y errores frecuentes
- Sustituir sin renombrar y **capturar** una variable libre.
- Reducir dentro de un `λ` antes de aplicar en un orden que el ejercicio no pide.
- Pensar que todo término tiene forma normal: `Ω = (λx. x x)(λx. x x)` no la tiene.

## Lo que el original deja flojo
Los ejercicios de examen con Y (multiplicación, mcd) se plantean, pero las reducciones largas se resumen. Practica reducciones completas cortas.

## Conexiones
- Tema 09: orden normal = evaluación normal; orden aplicativo = voraz.
- Tema 10: el cálculo λ es el núcleo de los lenguajes funcionales.

## Autoevaluación rápida
1. ¿Qué variables son libres en `λx. x y`?
2. Reduce `(λx. λy. x) a b`.
3. ¿Para qué sirve el combinador Y?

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
