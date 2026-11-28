---
origen: ia
estado: pendiente_revision_humana
perfil: estudio
materia: automatas
tipo: simulacro
ejecucion: 20261109T023633-adcdcd53
fuentes: ["Humano/Materias/Automatas/3..md", "Humano/Materias/Automatas/MAINt.pdf"]
tags: [dos-cerebros, ia, simulacro]
---
# Simulación del sistema: integración de gramáticas, parsers y autómatas

> [!warning] Propuesta de IA
> Pendiente de revisión humana. No sustituye las fuentes ni acredita dominio.

[[Humano/Estudio/automatas/00 - Mapa de estudio|Mapa de estudio]]

[[Humano/Estudio/automatas/Apuntes/curso-integrado|Apuntes]] · [[Humano/Estudio/automatas/Observaciones/curso-integrado|Observaciones]] · [[Humano/Estudio/automatas/Practicas/curso-integrado|Practicas]] · [[Humano/Estudio/automatas/Soluciones/curso-integrado|Soluciones]]

Simulación generada por el sistema; no predice el examen docente. Tiempo sugerido: 120 minutos. Puntaje total: 100. Resolver sin consultar el apunte ni Soluciones. Las respuestas se abren después del intento en el producto Soluciones de esta entrega, identificadas M1–M10; no se asigna una ruta de publicación inexistente.

M1 — 8 puntos, 8 minutos. Explicar la diferencia entre data y type usando TS1 y TS2; interpretar el tipo Parser s a y justificar cada componente. Evaluación: diferencia de construcción/alias 3; entrada y resultado 3; fracaso y resto 2. [[Humano/Materias/Automatas/3.]]; [[Humano/Materias/Automatas/MAINt.pdf]] (pp.45–47,71–72).

M2 — 8 puntos, 8 minutos. Definir L⁰,L*,L+ y demostrar {ε}L=L. Explicar la diferencia entre lista de palabras y concatenación de palabras. Evaluación: definiciones 4; demostración 2; distinción 2. [[Humano/Materias/Automatas/MAINt.pdf]] (pp.12–15,163).

M3 — 12 puntos, 15 minutos. Dar una GLC para palíndromos sobre {a,b}, derivar baab y justificar consistencia y completitud mediante un esquema inductivo. Evaluación: reglas 4; derivación 3; ambas direcciones 5. [[Humano/Materias/Automatas/MAINt.pdf]] (pp.15–21,164).

M4 — 10 puntos, 12 minutos. Dar dos derivaciones más a la izquierda de sss con S→SS|s. Factorizar A→ab|ac|d y eliminar recursión directa de B→Bb|a. Evaluación: ambigüedad 4; factorización 3; eliminación 3. [[Humano/Materias/Automatas/MAINt.pdf]] (pp.23–28).

M5 — 12 puntos, 15 minutos. Definir conceptualmente <*> y <$> y calcular todos los resultados, en orden, de many(symbol 'a') sobre ab. Explicar por qué un éxito con resto no prueba pertenencia de toda la entrada y cómo se verifica esta. Evaluación: composición 4; resultados 4; consumo completo 4. [[Humano/Materias/Automatas/MAINt.pdf]] (pp.51–58,171–173).

M6 — 10 puntos, 12 minutos. Para Parentheses, dar álgebras de profundidad, ancho y concreción. Explicar deforestación y la limitación de usar una sola instancia Parens Int para varias interpretaciones. Evaluación: álgebras 6; deforestación 2; instancia 2. [[Humano/Materias/Automatas/MAINt.pdf]] (pp.113–115,133–136).

M7 — 10 puntos, 12 minutos. Definir formalmente aceptación de AFN y construcción de subconjuntos. En M1 del material, calcular el conjunto tras ba y tras bac. Evaluación: aceptación 3; construcción 4; cálculos 3. [[Humano/Materias/Automatas/MAINt.pdf]] (pp.82–89).

M8 — 8 puntos, 10 minutos. Describir el lenguaje de la ER (ε+bc)d y construir una gramática regular para él. Explicar la diferencia entre + de ER y superíndice + de EBNF. Evaluación: lenguaje 2; gramática 4; notación 2. [[Humano/Materias/Automatas/MAINt.pdf]] (pp.34–35,96–98).

M9 — 10 puntos, 13 minutos. Esquematizar la prueba de que {aⁿbⁿ|n≥0} no es regular usando exactamente la versión de bombeo del manual. Declarar el orden de elecciones y justificar que la partición es arbitraria. Evaluación: cuantificadores 4; testigo y partición 3; contradicción 3. [[Humano/Materias/Automatas/MAINt.pdf]] (pp.149–151).

M10 — 12 puntos, 15 minutos. Explicar el soporte Int→(Int,Tree) de rep_min y por qué se realimenta el mínimo. Después auditar execute/compileExpr para una resta de 8 y3: separar comportamiento del listado y corrección propuesta. Evaluación: atributos y dependencias 6; seguimiento de pila 4; rotulación de propuesta 2. [[Humano/Materias/Automatas/MAINt.pdf]] (pp.124–125,138–142).

Criterio global: no atribuir revisión visual al texto extraído; no usar un enunciado deteriorado como premisa segura; distinguir solución propia de clave preexistente. La puntuación describe esta simulación del sistema y no una escala docente.

## Fuentes registradas

- [[Humano/Materias/Automatas/3.]]
- [[Humano/Materias/Automatas/MAINt.pdf]]

## Retroalimentación

Crea un comentario con el script `comentar`. Los comentarios se conservan fuera de esta nota para no perderlos al regenerar.
