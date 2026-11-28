---
origen: ia
estado: pendiente_revision_humana
perfil: estudio
materia: estructura
tipo: simulacro
ejecucion: 20261126T094230-d6bec732
fuentes: ["Humano/Materias/EstructuraYSemantica22025/cap1/Cap1_Introduccion.pdf", "Humano/Materias/EstructuraYSemantica22025/cap1/Cap 1. Teoría de valores y tipos.md", "Humano/Materias/EstructuraYSemantica22025/cap2/TiposCompuestos.excalidraw.md", "Humano/Materias/EstructuraYSemantica22025/cap2/UnionDisyuntaRep.excalidraw.md", "Humano/Materias/EstructuraYSemantica22025/cap2/Mapeos.excalidraw.md", "Humano/Materias/EstructuraYSemantica22025/cap2/ConjuntoPotencia.excalidraw.md", "Humano/Materias/EstructuraYSemantica22025/cap2/cap2_Tipos.pdf", "Humano/Materias/EstructuraYSemantica22025/cap3/Cap3_Nombre_Enlaces.pdf", "Humano/Materias/EstructuraYSemantica22025/cap4/cap4_Expresiones_Asignaciones.pdf", "Humano/Materias/EstructuraYSemantica22025/cap5/Cap5_Subprogramas.pdf", "Humano/Materias/EstructuraYSemantica22025/cap6/LP_Funcional.pdf", "Humano/Materias/EstructuraYSemantica22025/cap7/Prolog.pdf", "Humano/Materias/EstructuraYSemantica22025/Examenes pasados/Ejercicios_pp.pdf", "Humano/Materias/EstructuraYSemantica22025/Examenes pasados/ejemplo_examen1.pdf", "Humano/Materias/EstructuraYSemantica22025/Practica Segundo Parcial/EJERCICIOS_SEGUNDOP.pdf", "Humano/Materias/EstructuraYSemantica22025/Practica Segundo Parcial/ejemplo_examen.pdf", "Humano/Materias/EstructuraYSemantica22025/Practica Segundo Parcial/ejemplo_segundo.pdf", "Humano/Materias/EstructuraYSemantica22025/Practica Segundo Parcial/ejerciciosSegundo.pdf", "Humano/Materias/EstructuraYSemantica22025/Practica Segundo Parcial/spejemplo1.excalidraw.md", "Humano/Materias/EstructuraYSemantica22025/Practica Segundo Parcial/spejemplo2.excalidraw.md"]
tags: [dos-cerebros, ia, simulacro, estructura]
---
# Simulación del sistema: integración del curso

> [!warning] Propuesta de IA
> Pendiente de revisión humana. No sustituye las fuentes ni acredita dominio.

[[Humano/Estudio/estructura/Estructura 2-2025 - Mapa de estudio|Mapa de estudio]] · [[Humano/Estudio/estructura/Observaciones/Estructura 2-2025 - Observaciones|Observaciones]] · [[Humano/Estudio/estructura/Practicas/Estructura 2-2025 - Práctica|Práctica]] · [[Humano/Estudio/estructura/Soluciones/Estructura 2-2025 - Soluciones|Soluciones]]

# Condiciones
Simulación del sistema, sin intención de predecir el examen docente. Tiempo sugerido: 110 minutos; total: 100 puntos. Resolver sin consultar y mostrar razonamiento. No se incluyen respuestas. Los enlaces apuntan a secciones del producto «Soluciones explicadas de práctica y simulacro»; el controlador deberá vincularlos al publicar.

## S1. Fundamentos — 10 puntos, 10 minutos
Diferencia compilador, intérprete y transpilador; distingue sintaxis/semántica y explica dos criterios para elegir lenguaje. Relaciona imperativo, OO, funcional y lógico con la organización del cómputo. Criterio: distinciones 6, ejemplos/argumento 4. Después del intento: [[Humano/Estudio/estructura/Soluciones/Estructura 2-2025 - Soluciones#Solucion S1|solución S1]]. [[Humano/Materias/EstructuraYSemantica22025/cap1/Cap1_Introduccion.pdf]] [[Humano/Materias/EstructuraYSemantica22025/cap1/Cap 1. Teoría de valores y tipos#4. Concepto de transpilador, el caso de uso en Javascript]]

## S2. Tipos — 15 puntos, 15 minutos
Con #S=3 y #T=2, calcula #(S×T), #(S+T), #(S→T) y #P(S), indicando hipótesis. Formaliza Tree a de las diapositivas y explica por qué una variable de tipo no es una variable de almacén. Criterio: cardinalidades 8, Tree 4, distinción 3. Después del intento: [[Humano/Estudio/estructura/Soluciones/Estructura 2-2025 - Soluciones#Solucion S2|solución S2]]. [[Humano/Materias/EstructuraYSemantica22025/cap2/TiposCompuestos.excalidraw]] [[Humano/Materias/EstructuraYSemantica22025/cap2/UnionDisyuntaRep.excalidraw]] [[Humano/Materias/EstructuraYSemantica22025/cap2/Mapeos.excalidraw]] [[Humano/Materias/EstructuraYSemantica22025/cap2/ConjuntoPotencia.excalidraw]] [[Humano/Materias/EstructuraYSemantica22025/cap2/cap2_Tipos.pdf]], página 21

## S3. Enlaces y almacén — 15 puntos, 15 minutos
Para s global 2, f(x)=s*x y q(z) con s local 3 que llama f(z), determina q(3) bajo ámbito estático/dinámico y justifica el enlace seleccionado. Distingue alcance, vida, tipado y almacenamiento. Explica referencia colgante y arreglo flexible. Criterio: traza 6, distinciones 6, ejemplos 3. Después del intento: [[Humano/Estudio/estructura/Soluciones/Estructura 2-2025 - Soluciones#Solucion S3|solución S3]]. [[Humano/Materias/EstructuraYSemantica22025/Examenes pasados/Ejercicios_pp.pdf]] [[Humano/Materias/EstructuraYSemantica22025/cap3/Cap3_Nombre_Enlaces.pdf]] [[Humano/Materias/EstructuraYSemantica22025/cap4/cap4_Expresiones_Asignaciones.pdf]]

## S4. Parámetros y evaluación — 15 puntos, 15 minutos
Un intercambio recibe i=5,j=3. Compara resultado final por referencia y valor-resultado y explica cuándo se actualizan los actuales; no hay aliasing entre i y j. Después analiza cand(false,expresión_fallida) bajo evaluación voraz y normal, indicando estrictez por argumento y los límites de inferir Church–Rosser. Criterio: intercambio/mecanismos 7, evaluación 5, límites 3. Después del intento: [[Humano/Estudio/estructura/Soluciones/Estructura 2-2025 - Soluciones#Solucion S4|solución S4]]. [[Humano/Materias/EstructuraYSemantica22025/Examenes pasados/Ejercicios_pp.pdf]] [[Humano/Materias/EstructuraYSemantica22025/cap5/Cap5_Subprogramas.pdf]]

## S5. Lambda y recursión — 15 puntos, 20 minutos
Reduce `(λx.λy.+ x ((λx.- x 3)y))5 6`, marcando beta y operaciones aritméticas. Demuestra Suc 0=1. Con MCD=YF y F=λf.λx.λy.IF(ISZERO y)x(f y(MOD x y)), traza MCD 2 3 a nivel de macros y declara qué no has expandido. Criterio: reducción 5, sucesor 5, MCD y límites 5. Después del intento: [[Humano/Estudio/estructura/Soluciones/Estructura 2-2025 - Soluciones#Solucion S5|solución S5]]. [[Humano/Materias/EstructuraYSemantica22025/cap6/LP_Funcional.pdf]] [[Humano/Materias/EstructuraYSemantica22025/Practica Segundo Parcial/spejemplo1.excalidraw]]

## S6. Prolog — 20 puntos, 20 minutos
Escribe longitud y ultimo_elemento para listas finitas propias. Explica qué ocurre con member(X,[1,2,3]),write(X),fail y el papel de !. Con hechos divide(2,6),divide(2,12),divide(3,6),divide(3,12), añade una regla que permita inferir divisibilidad por 6 y escribe consultas para sus múltiplos conocidos y los divisores conocidos de 6. Criterio: listas 8, búsqueda/salida 6, conocimiento/consultas 6. Después del intento: [[Humano/Estudio/estructura/Soluciones/Estructura 2-2025 - Soluciones#Solucion S6|solución S6]]. [[Humano/Materias/EstructuraYSemantica22025/cap7/Prolog.pdf]] [[Humano/Materias/EstructuraYSemantica22025/Practica Segundo Parcial/spejemplo2.excalidraw]] [[Humano/Materias/EstructuraYSemantica22025/Practica Segundo Parcial/ejemplo_examen.pdf]] [[Humano/Materias/EstructuraYSemantica22025/Practica Segundo Parcial/EJERCICIOS_SEGUNDOP.pdf]]

## S7. Comparación y control de evidencia — 10 puntos, 15 minutos
Explica map/select/inject con [1,2,3,4] y relaciona map con funciones como datos. Compara code/low code/no code con dos ventajas y dos limitaciones relevantes, marcando las generalizaciones del material. Decide si el paquete permite confirmar qué dijo Matz en su exposición y responder una pregunta cuyo código está solo en una imagen ausente. Criterio: operaciones 4, comparación 4, control de evidencia 2. Después del intento: [[Humano/Estudio/estructura/Soluciones/Estructura 2-2025 - Soluciones#Solucion S7|solución S7]]. [[Humano/Materias/EstructuraYSemantica22025/Practica Segundo Parcial/ejerciciosSegundo.pdf]] [[Humano/Materias/EstructuraYSemantica22025/Practica Segundo Parcial/spejemplo1.excalidraw]] [[Humano/Materias/EstructuraYSemantica22025/Practica Segundo Parcial/ejemplo_segundo.pdf]] [[Humano/Materias/EstructuraYSemantica22025/Examenes pasados/ejemplo_examen1.pdf]]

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
