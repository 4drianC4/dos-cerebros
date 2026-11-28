---
origen: ia
estado: pendiente_revision_humana
perfil: estudio
materia: estructura
tipo: practica
ejecucion: 20261126T094230-d6bec732
fuentes: ["Humano/Materias/EstructuraYSemantica22025/cap1/Cap1_Introduccion.pdf", "Humano/Materias/EstructuraYSemantica22025/cap1/Cap 1. Teoría de valores y tipos.md", "Humano/Materias/EstructuraYSemantica22025/cap2/TiposCompuestos.excalidraw.md", "Humano/Materias/EstructuraYSemantica22025/cap2/UnionDisyuntaRep.excalidraw.md", "Humano/Materias/EstructuraYSemantica22025/cap2/Mapeos.excalidraw.md", "Humano/Materias/EstructuraYSemantica22025/cap2/ConjuntoPotencia.excalidraw.md", "Humano/Materias/EstructuraYSemantica22025/cap2/cap2_Tipos.pdf", "Humano/Materias/EstructuraYSemantica22025/cap2/Ejemplo cadena.excalidraw.md", "Humano/Materias/EstructuraYSemantica22025/cap3/Cap3_Nombre_Enlaces.pdf", "Humano/Materias/EstructuraYSemantica22025/cap4/cap4_Expresiones_Asignaciones.pdf", "Humano/Materias/EstructuraYSemantica22025/cap5/Cap5_Subprogramas.pdf", "Humano/Materias/EstructuraYSemantica22025/cap5/efectoColateral.excalidraw.md", "Humano/Materias/EstructuraYSemantica22025/cap6/LP_Funcional.pdf", "Humano/Materias/EstructuraYSemantica22025/cap7/Prolog.pdf", "Humano/Materias/EstructuraYSemantica22025/Examenes pasados/Ejercicios_pp.pdf", "Humano/Materias/EstructuraYSemantica22025/Examenes pasados/EJERCICIOS_2025.pdf", "Humano/Materias/EstructuraYSemantica22025/Examenes pasados/ExamenPP1.excalidraw.md", "Humano/Materias/EstructuraYSemantica22025/Practica Segundo Parcial/ejemplo_examen.pdf", "Humano/Materias/EstructuraYSemantica22025/Practica Segundo Parcial/ejerciciosSegundo.pdf", "Humano/Materias/EstructuraYSemantica22025/Practica Segundo Parcial/EJERCICIOS_SEGUNDOP.pdf", "Humano/Materias/EstructuraYSemantica22025/Practica Segundo Parcial/spejemplo1.excalidraw.md", "Humano/Materias/EstructuraYSemantica22025/Practica Segundo Parcial/spejemplo2.excalidraw.md"]
tags: [dos-cerebros, ia, practica, estructura]
---
# Práctica de recuperación, explicación y aplicación

> [!warning] Propuesta de IA
> Pendiente de revisión humana. No sustituye las fuentes ni acredita dominio.

[[Humano/Estudio/estructura/Estructura 2-2025 - Mapa de estudio|Mapa de estudio]] · [[Humano/Estudio/estructura/Observaciones/Estructura 2-2025 - Observaciones|Observaciones]] · [[Humano/Estudio/estructura/Simulacros/Estructura 2-2025 - Simulacro|Simulacro]] · [[Humano/Estudio/estructura/Soluciones/Estructura 2-2025 - Soluciones|Soluciones]]

# Instrucciones
Actividad generada por el sistema. Primera pasada sin consultar; después anotar dudas y contrastar fuentes. Cada actividad vale 10 puntos: precisión 4, justificación o traza 4, límites/casos de prueba 2. Total: 120. No se incluyen respuestas. Las soluciones están en el producto «Soluciones explicadas de práctica y simulacro», sección correspondiente a cada identificador; el controlador debe resolver estos enlaces internos por título, pues no se suministraron rutas de publicación.

## P1. Conceptos y selección
Sin consultar, define lenguaje, sintaxis, semántica, fuente, objeto, ejecutable, compilador, intérprete y transpilador. Explica cuatro razones para estudiar conceptos y diferencia imperativo, OO, funcional y lógico con ejemplos del material. Identifica qué afirmaciones necesitan precisar implementación o versión. Después del intento: [[Humano/Estudio/estructura/Soluciones/Estructura 2-2025 - Soluciones#Solucion P1|solución P1]]. [[Humano/Materias/EstructuraYSemantica22025/cap1/Cap1_Introduccion.pdf]] [[Humano/Materias/EstructuraYSemantica22025/cap1/Cap 1. Teoría de valores y tipos#Preguntas de repaso]]

## P2. Tipos y cardinalidad
Sean S={a,b,c}, T={1,2}. Construye S×T, S+T y P(T); calcula sus cardinalidades y la de S→T, indicando hipótesis. Explica S+S frente a S∪S. Formaliza struct elemento del curso y propone ecuaciones paramétricas para listas y Tree, separando tu derivación del texto original. Después del intento: [[Humano/Estudio/estructura/Soluciones/Estructura 2-2025 - Soluciones#Solucion P2|solución P2]]. [[Humano/Materias/EstructuraYSemantica22025/cap2/TiposCompuestos.excalidraw]] [[Humano/Materias/EstructuraYSemantica22025/cap2/UnionDisyuntaRep.excalidraw]] [[Humano/Materias/EstructuraYSemantica22025/cap2/Mapeos.excalidraw]] [[Humano/Materias/EstructuraYSemantica22025/cap2/ConjuntoPotencia.excalidraw]] [[Humano/Materias/EstructuraYSemantica22025/cap2/cap2_Tipos.pdf]], páginas 20–21

## P3. Cadenas, tipado y expresiones
Explica por qué no basta saber String[10]/String[20] para resolver igualdad y concatenación. Enumera cuatro operaciones de cadenas. Distingue verificación estática/dinámica, casting y conversión automática según las fuentes, marcando formulaciones dudosas. Enumera las seis cuestiones de diseño aritmético y explica los resultados de las agrupaciones de a+b*c para a=3,b=4,c=5. Después del intento: [[Humano/Estudio/estructura/Soluciones/Estructura 2-2025 - Soluciones#Solucion P3|solución P3]]. [[Humano/Materias/EstructuraYSemantica22025/cap2/Ejemplo cadena.excalidraw]] [[Humano/Materias/EstructuraYSemantica22025/cap2/cap2_Tipos.pdf]] [[Humano/Materias/EstructuraYSemantica22025/cap4/cap4_Expresiones_Asignaciones.pdf]]

## P4. Ámbito y declaraciones
Reconstruye el programa de s=2, f(x)=s*x, p(y)=print(f(y)), q(z) con s local=3 y print(f(z)); main llama q(3),p(2). Traza ámbitos estático y dinámico. Explica enlace/ambiente, ocurrencia declarativa/aplicada, declaraciones colaterales/secuenciales/recursivas y bloque expresión/comando. Después del intento: [[Humano/Estudio/estructura/Soluciones/Estructura 2-2025 - Soluciones#Solucion P4|solución P4]]. [[Humano/Materias/EstructuraYSemantica22025/Examenes pasados/Ejercicios_pp.pdf]] [[Humano/Materias/EstructuraYSemantica22025/cap3/Cap3_Nombre_Enlaces.pdf]]

## P5. Almacenamiento y comandos
Distingue alcance y vida; celda libre/asignada y contenido indefinido; arreglos estáticos/dinámicos/flexibles; variable transitoria/persistente; referencia colgante. Para n inicial 0 y comandos colaterales n:=7,n:=n+1, compara ambas secuencias completas y un intercalado que lea n antes de escribir 7. Da otro caso con efecto neto predecible. Después del intento: [[Humano/Estudio/estructura/Soluciones/Estructura 2-2025 - Soluciones#Solucion P5|solución P5]]. [[Humano/Materias/EstructuraYSemantica22025/cap4/cap4_Expresiones_Asignaciones.pdf]]

## P6. Parámetros y vectores
Con b=2, una rutina multiplica su formal por 10 y luego suma 1. Traza valor, resultado, valor-resultado y referencia; declara cuándo existe un valor inicial utilizable. Resuelve también a,b,c en los tres puntos del pseudoprograma adicionar/normal del antecedente, distinguiendo formal sum y global c, y construye el ambiente visible dentro de normal. Después del intento: [[Humano/Estudio/estructura/Soluciones/Estructura 2-2025 - Soluciones#Solucion P6|solución P6]]. [[Humano/Materias/EstructuraYSemantica22025/cap5/Cap5_Subprogramas.pdf]] [[Humano/Materias/EstructuraYSemantica22025/Examenes pasados/EJERCICIOS_2025.pdf]]

## P7. Estrategias de evaluación
Compara normal, perezosa y voraz en f x y=x+4*x con argumentos inc 5 y 7/0. Indica qué puede concluirse sin fijar semántica de división Float. Explica estrictez por argumento con cand y second. Traza sqr(getInt(F)) con lecturas iniciales 3,0 y relaciona los efectos con las condiciones de Church–Rosser. Después del intento: [[Humano/Estudio/estructura/Soluciones/Estructura 2-2025 - Soluciones#Solucion P7|solución P7]]. [[Humano/Materias/EstructuraYSemantica22025/Examenes pasados/EJERCICIOS_2025.pdf]] [[Humano/Materias/EstructuraYSemantica22025/cap5/Cap5_Subprogramas.pdf]] [[Humano/Materias/EstructuraYSemantica22025/cap5/efectoColateral.excalidraw]]

## P8. Lambda
Reduce (λp.p 1 2)true; (λx.λy.λz.+ x z)3 4; Twice(λn.+ n 1)5. Demuestra suma Church 0 1=1. Explica alfa, beta, forma normal y el término (λx.x x)(λy.y y). Usa las convenciones de asociación del material y marca aritmética como operación primitiva. Después del intento: [[Humano/Estudio/estructura/Soluciones/Estructura 2-2025 - Soluciones#Solucion P8|solución P8]]. [[Humano/Materias/EstructuraYSemantica22025/cap6/LP_Funcional.pdf]] [[Humano/Materias/EstructuraYSemantica22025/Practica Segundo Parcial/ejemplo_examen.pdf]] [[Humano/Materias/EstructuraYSemantica22025/Practica Segundo Parcial/ejerciciosSegundo.pdf]]

## P9. Recursión y listas funcionales
Escribe suma de lista en Scheme o ML y justifica base/progreso. Explica countdown, append, primeros y get_nth de las fuentes, incluidos dominios. Formula S(n) con Y y traza S(2). Explica MCD lambda con las macros entregadas, indicando cuáles no están desarrolladas. Después del intento: [[Humano/Estudio/estructura/Soluciones/Estructura 2-2025 - Soluciones#Solucion P9|solución P9]]. [[Humano/Materias/EstructuraYSemantica22025/cap6/LP_Funcional.pdf]] [[Humano/Materias/EstructuraYSemantica22025/Practica Segundo Parcial/ejerciciosSegundo.pdf]] [[Humano/Materias/EstructuraYSemantica22025/Practica Segundo Parcial/spejemplo1.excalidraw]] [[Humano/Materias/EstructuraYSemantica22025/Practica Segundo Parcial/spejemplo2.excalidraw]]

## P10. Prolog y búsqueda
Explica hechos, reglas, consultas, unificación, is, _, fail y !. Escribe ultimo_elemento y longitud para listas finitas; traza member(X,[1,2,3]),write(X),fail. Distingue efectos de salida y éxito de la consulta. Explica la preparación de Juan y Susana mediante tutores, separando la variante examen_facil. Después del intento: [[Humano/Estudio/estructura/Soluciones/Estructura 2-2025 - Soluciones#Solucion P10|solución P10]]. [[Humano/Materias/EstructuraYSemantica22025/cap7/Prolog.pdf]] [[Humano/Materias/EstructuraYSemantica22025/Practica Segundo Parcial/ejemplo_examen.pdf]] [[Humano/Materias/EstructuraYSemantica22025/Practica Segundo Parcial/spejemplo1.excalidraw]]

## P11. Modelar conocimiento
Representa los hechos y reglas del ejercicio ficticio de enfermedades/fármacos y escribe sus siete consultas, sin convertir resultados lógicos en indicaciones médicas. Representa también divide(2,6),divide(2,12),divide(3,6),divide(3,12) y la regla de divisibilidad por 6; responde mediante consultas y distingue hechos de inferencias. Después del intento: [[Humano/Estudio/estructura/Soluciones/Estructura 2-2025 - Soluciones#Solucion P11|solución P11]]. [[Humano/Materias/EstructuraYSemantica22025/Practica Segundo Parcial/EJERCICIOS_SEGUNDOP.pdf]]

## P12. Aplicación multiparadigma y evidencia
Explica map/select/inject para [1,2,3,4], crapulo('847') y MCD en estilo imperativo/funcional. Define función de alto orden con un ejemplo. Compara code/low code/no code separando afirmaciones respaldadas y generalizaciones. Explica qué falta para responder la pregunta sobre Matz y por qué una clave sin enunciado no basta. Después del intento: [[Humano/Estudio/estructura/Soluciones/Estructura 2-2025 - Soluciones#Solucion P12|solución P12]]. [[Humano/Materias/EstructuraYSemantica22025/Practica Segundo Parcial/ejerciciosSegundo.pdf]] [[Humano/Materias/EstructuraYSemantica22025/Practica Segundo Parcial/spejemplo1.excalidraw]] [[Humano/Materias/EstructuraYSemantica22025/Examenes pasados/ExamenPP1.excalidraw]]

## Fuentes originales

- [[Humano/Materias/EstructuraYSemantica22025/cap1/Cap1_Introduccion.pdf]]
- [[Humano/Materias/EstructuraYSemantica22025/cap1/Cap 1. Teoría de valores y tipos]]
- [[Humano/Materias/EstructuraYSemantica22025/cap2/TiposCompuestos.excalidraw]]
- [[Humano/Materias/EstructuraYSemantica22025/cap2/UnionDisyuntaRep.excalidraw]]
- [[Humano/Materias/EstructuraYSemantica22025/cap2/Mapeos.excalidraw]]
- [[Humano/Materias/EstructuraYSemantica22025/cap2/ConjuntoPotencia.excalidraw]]
- [[Humano/Materias/EstructuraYSemantica22025/cap2/cap2_Tipos.pdf]]
- [[Humano/Materias/EstructuraYSemantica22025/cap2/Ejemplo cadena.excalidraw]]
- [[Humano/Materias/EstructuraYSemantica22025/cap3/Cap3_Nombre_Enlaces.pdf]]
- [[Humano/Materias/EstructuraYSemantica22025/cap4/cap4_Expresiones_Asignaciones.pdf]]
- [[Humano/Materias/EstructuraYSemantica22025/cap5/Cap5_Subprogramas.pdf]]
- [[Humano/Materias/EstructuraYSemantica22025/cap5/efectoColateral.excalidraw]]
- [[Humano/Materias/EstructuraYSemantica22025/cap6/LP_Funcional.pdf]]
- [[Humano/Materias/EstructuraYSemantica22025/cap7/Prolog.pdf]]
- [[Humano/Materias/EstructuraYSemantica22025/Examenes pasados/Ejercicios_pp.pdf]]
- [[Humano/Materias/EstructuraYSemantica22025/Examenes pasados/EJERCICIOS_2025.pdf]]
- [[Humano/Materias/EstructuraYSemantica22025/Examenes pasados/ExamenPP1.excalidraw]]
- [[Humano/Materias/EstructuraYSemantica22025/Practica Segundo Parcial/ejemplo_examen.pdf]]
- [[Humano/Materias/EstructuraYSemantica22025/Practica Segundo Parcial/ejerciciosSegundo.pdf]]
- [[Humano/Materias/EstructuraYSemantica22025/Practica Segundo Parcial/EJERCICIOS_SEGUNDOP.pdf]]
- [[Humano/Materias/EstructuraYSemantica22025/Practica Segundo Parcial/spejemplo1.excalidraw]]
- [[Humano/Materias/EstructuraYSemantica22025/Practica Segundo Parcial/spejemplo2.excalidraw]]

## Retroalimentación

Crea un comentario con `./estudiar.sh comentar`. Los comentarios se conservan fuera de esta nota para no perderlos al regenerar.
