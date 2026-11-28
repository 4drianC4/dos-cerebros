---
origen: ia
estado: pendiente_revision_humana
perfil: estudio
materia: estructura
tipo: soluciones
ejecucion: 20261126T133640-714b85b8
fuentes: ["Humano/Materias/EstructuraYSemantica22025/cap1/Cap1_Introduccion.pdf", "Humano/Materias/EstructuraYSemantica22025/cap1/Cap 1. Teoría de valores y tipos.md", "Humano/Materias/EstructuraYSemantica22025/cap2/TiposCompuestos.excalidraw.md", "Humano/Materias/EstructuraYSemantica22025/cap2/UnionDisyuntaRep.excalidraw.md", "Humano/Materias/EstructuraYSemantica22025/cap2/Mapeos.excalidraw.md", "Humano/Materias/EstructuraYSemantica22025/cap2/ConjuntoPotencia.excalidraw.md", "Humano/Materias/EstructuraYSemantica22025/cap2/cap2_Tipos.pdf", "Humano/Materias/EstructuraYSemantica22025/cap3/Cap3_Nombre_Enlaces.pdf", "Humano/Materias/EstructuraYSemantica22025/cap4/cap4_Expresiones_Asignaciones.pdf", "Humano/Materias/EstructuraYSemantica22025/cap5/Cap5_Subprogramas.pdf", "Humano/Materias/EstructuraYSemantica22025/cap6/LP_Funcional.pdf", "Humano/Materias/EstructuraYSemantica22025/cap7/Prolog.pdf", "Humano/Materias/EstructuraYSemantica22025/Examenes pasados/Ejercicios_pp.pdf", "Humano/Materias/EstructuraYSemantica22025/Examenes pasados/ejemplo_examen1.pdf", "Humano/Materias/EstructuraYSemantica22025/Practica Segundo Parcial/EJERCICIOS_SEGUNDOP.pdf", "Humano/Materias/EstructuraYSemantica22025/Practica Segundo Parcial/ejemplo_examen.pdf", "Humano/Materias/EstructuraYSemantica22025/Practica Segundo Parcial/ejemplo_segundo.pdf", "Humano/Materias/EstructuraYSemantica22025/Practica Segundo Parcial/ejerciciosSegundo.pdf", "Humano/Materias/EstructuraYSemantica22025/Practica Segundo Parcial/spejemplo1.excalidraw.md", "Humano/Materias/EstructuraYSemantica22025/Practica Segundo Parcial/spejemplo2.excalidraw.md"]
tags: [dos-cerebros, ia, soluciones, estructura]
---
# Estructura y Semántica 2/2025 · Simulacro · Soluciones

> [!warning] Propuesta de IA
> Pendiente de revisión humana. No sustituye las fuentes ni acredita dominio.

[[Humano/Estudio/estructura/Estructura 2-2025 - Mapa de estudio|Mapa de estudio]] · [[Humano/Estudio/estructura/Simulacros/Estructura 2-2025 - Simulacro|Simulacro]]

# Solucion S1
Aplicar P1: traducción previa, ejecución paso a paso y fuente→fuente en el modelo introductorio; sintaxis es forma, semántica significado. Criterios respaldados: adecuación al problema y capacidad expresiva/aprendizaje. Paradigmas: comandos/estado, objetos/mensajes, funciones y reglas/inferencia. Rúbrica: 6 por distinciones sin confundir paradigma con ejecución; 4 por criterios y ejemplos explicados. [[Humano/Materias/EstructuraYSemantica22025/cap1/Cap1_Introduccion.pdf]] [[Humano/Materias/EstructuraYSemantica22025/cap1/Cap 1. Teoría de valores y tipos#4. Concepto de transpilador, el caso de uso en Javascript]]

# Solucion S2
Cardinalidades: 6,5,8,8, respectivamente, bajo finitud y mapeos totales. Tree(A)=A+Tree(A)×Tree(A), con constructores distintos. La variable A varía el tipo de elementos de una familia; una variable de almacén contiene un valor durante ejecución. Rúbrica: 2 por cada cardinalidad —8—; 4 por Tree con alternativas etiquetadas; 3 por distinguir parámetros de tipo y valores. [[Humano/Materias/EstructuraYSemantica22025/cap2/TiposCompuestos.excalidraw]] [[Humano/Materias/EstructuraYSemantica22025/cap2/UnionDisyuntaRep.excalidraw]] [[Humano/Materias/EstructuraYSemantica22025/cap2/Mapeos.excalidraw]] [[Humano/Materias/EstructuraYSemantica22025/cap2/ConjuntoPotencia.excalidraw]] [[Humano/Materias/EstructuraYSemantica22025/cap2/cap2_Tipos.pdf]], página 21

# Solucion S3
q(3) imprime 6 en estático y 9 en dinámico: se selecciona s de definición o de la cadena de llamada. Alcance es disponibilidad del enlace; vida es existencia del objeto; tipado regula tipos/operaciones; almacenamiento se refiere a localizaciones y contenido. Referencia colgante accede después del fin de vida; flexible cambia rango al añadir elementos. Rúbrica: 6 por traza y enlaces; 6 por cuatro distinciones coherentes; 3 por ejemplos válidos. [[Humano/Materias/EstructuraYSemantica22025/Examenes pasados/Ejercicios_pp.pdf]] [[Humano/Materias/EstructuraYSemantica22025/cap3/Cap3_Nombre_Enlaces.pdf]] [[Humano/Materias/EstructuraYSemantica22025/cap4/cap4_Expresiones_Asignaciones.pdf]]

# Solucion S4
En ambos mecanismos i termina 3 y j termina 5, porque no hay aliasing. Referencia actualiza los actuales durante las asignaciones; valor-resultado intercambia copias y las devuelve al salir. Igual resultado final no implica mismo mecanismo observable. cand(false,expresión_fallida) normal obtiene false sin exigir segundo argumento; voraz lo exige antes, con el fallo supuesto explícitamente en el enunciado. cand necesita el primero; el segundo solo en la rama verdadera. **Propuesta de IA pendiente de contrastar:** una estrategia que falla/no termina no refuta por sí sola confluencia del cálculo puro; original del curso expresa independencia de resultados con condiciones poco precisas. Rúbrica: 7 por intercambio/momentos, 5 por evaluación/estrictez y 3 por condiciones. [[Humano/Materias/EstructuraYSemantica22025/Examenes pasados/Ejercicios_pp.pdf]] [[Humano/Materias/EstructuraYSemantica22025/cap5/Cap5_Subprogramas.pdf]], páginas 22–24

# Solucion S5
`(λx.λy.+ x ((λx.- x 3)y))5 6 →β (λy.+5((λx.- x 3)y))6 →β +5((λx.- x 3)6) →β +5(-6 3) →δ +5 3 →δ 8`. El x interior tiene su propio enlace. Suc0→β λf.λx.f(0 f x)→β λf.λx.f x≡1. MCD2 3→MCD3 2→MCD2 1→MCD1 0→1; cada paso recursivo usa YF→F(YF) y calcula el resto correspondiente. IF, ISZERO, MOD y numerales se usan como macros; MOD no está desarrollado íntegramente en el paquete. Rúbrica: 5 por beta y ámbitos, 5 por sucesor, 5 por restos/base y límite de expansión. [[Humano/Materias/EstructuraYSemantica22025/cap6/LP_Funcional.pdf]] [[Humano/Materias/EstructuraYSemantica22025/Practica Segundo Parcial/spejemplo1.excalidraw]]

# Solucion S6
Código y condiciones de listas: los de P10. member/write/fail escribe cada solución y termina fallando; ! poda alternativas dentro de su contexto. Código y consultas de divisibilidad: los de P11; múltiplos conocidos de 6: 6,12; divisores conocidos de 6: 2,3,6. No añadir 1 sin una regla o hecho. Rúbrica: 8 por bases, recursión y listas vacías; 6 por separar impresión, soluciones y fallo final; 6 por regla, consultas y límite de conocimiento. [[Humano/Materias/EstructuraYSemantica22025/Practica Segundo Parcial/spejemplo2.excalidraw]] [[Humano/Materias/EstructuraYSemantica22025/cap7/Prolog.pdf]] [[Humano/Materias/EstructuraYSemantica22025/Practica Segundo Parcial/ejemplo_examen.pdf]] [[Humano/Materias/EstructuraYSemantica22025/Practica Segundo Parcial/EJERCICIOS_SEGUNDOP.pdf]]

# Solucion S7
Map de cuadrado: [1,4,9,16]; select par: [2,4]; inject suma: 10. Map recibe una transformación y reutiliza el recorrido. En la comparación pueden desarrollarse control/personalización frente a coste de programación, y rapidez visual frente a dependencia/limitaciones de plataforma, sin universalizar tiempos ni complejidad. La atribución a Matz queda pendiente porque falta su exposición; el código ausente también queda pendiente. Rúbrica: 4 por operaciones y alto orden, 4 por comparación contextualizada y 2 por no inventar evidencia. [[Humano/Materias/EstructuraYSemantica22025/Practica Segundo Parcial/ejerciciosSegundo.pdf]] [[Humano/Materias/EstructuraYSemantica22025/Practica Segundo Parcial/spejemplo1.excalidraw]] [[Humano/Materias/EstructuraYSemantica22025/Practica Segundo Parcial/ejemplo_segundo.pdf]] [[Humano/Materias/EstructuraYSemantica22025/Examenes pasados/ejemplo_examen1.pdf]]

## Fuentes originales

- [[Humano/Materias/EstructuraYSemantica22025/cap1/Cap1_Introduccion.pdf]]
- [[Humano/Materias/EstructuraYSemantica22025/cap1/Cap 1. Teoría de valores y tipos]]
- [[Humano/Materias/EstructuraYSemantica22025/cap2/TiposCompuestos.excalidraw]]
- [[Humano/Materias/EstructuraYSemantica22025/cap2/UnionDisyuntaRep.excalidraw]]
- [[Humano/Materias/EstructuraYSemantica22025/cap2/Mapeos.excalidraw]]
- [[Humano/Materias/EstructuraYSemantica22025/cap2/ConjuntoPotencia.excalidraw]]
- [[Humano/Materias/EstructuraYSemantica22025/cap2/cap2_Tipos.pdf]]
- [[Humano/Materias/EstructuraYSemantica22025/cap3/Cap3_Nombre_Enlaces.pdf]]
- [[Humano/Materias/EstructuraYSemantica22025/cap4/cap4_Expresiones_Asignaciones.pdf]]
- [[Humano/Materias/EstructuraYSemantica22025/cap5/Cap5_Subprogramas.pdf]]
- [[Humano/Materias/EstructuraYSemantica22025/cap6/LP_Funcional.pdf]]
- [[Humano/Materias/EstructuraYSemantica22025/cap7/Prolog.pdf]]
- [[Humano/Materias/EstructuraYSemantica22025/Examenes pasados/Ejercicios_pp.pdf]]
- [[Humano/Materias/EstructuraYSemantica22025/Examenes pasados/ejemplo_examen1.pdf]]
- [[Humano/Materias/EstructuraYSemantica22025/Practica Segundo Parcial/EJERCICIOS_SEGUNDOP.pdf]]
- [[Humano/Materias/EstructuraYSemantica22025/Practica Segundo Parcial/ejemplo_examen.pdf]]
- [[Humano/Materias/EstructuraYSemantica22025/Practica Segundo Parcial/ejemplo_segundo.pdf]]
- [[Humano/Materias/EstructuraYSemantica22025/Practica Segundo Parcial/ejerciciosSegundo.pdf]]
- [[Humano/Materias/EstructuraYSemantica22025/Practica Segundo Parcial/spejemplo1.excalidraw]]
- [[Humano/Materias/EstructuraYSemantica22025/Practica Segundo Parcial/spejemplo2.excalidraw]]

## Retroalimentación

Crea un comentario con `./estudiar.sh comentar`. Los comentarios se conservan fuera de esta nota para no perderlos al regenerar.
