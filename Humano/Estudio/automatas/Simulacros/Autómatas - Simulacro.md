---
origen: ia
estado: pendiente_revision_humana
perfil: estudio
materia: automatas
tipo: simulacro
ejecucion: 20261126T133727-5525ad41
fuentes: ["Humano/Materias/Automatas/3..md", "Humano/Materias/Automatas/MAINt.pdf"]
tags: [dos-cerebros, ia, simulacro, automatas]
---
# Autómatas y Lenguajes Formales · Simulacro

> [!warning] Propuesta de IA
> Pendiente de revisión humana. No sustituye las fuentes ni acredita dominio.

[[Humano/Estudio/automatas/Autómatas - Mapa de estudio|Mapa de estudio]] · [[Humano/Estudio/automatas/Soluciones/Autómatas - Simulacro - Soluciones|Soluciones]]

Simulación generada por el sistema; no predice el examen docente. **Tiempo:** 120 minutos. **Puntaje:** 100. Resuelve sin apuntes y abre las soluciones después del intento. Las páginas citadas son del manual `MAINt.pdf`.

### M1 · 8 puntos · 8 min · Tipos y Parser
Explica la diferencia entre `data` y `type` con los tipos de horario `TS1` y `TS2` del manual. Interpreta el tipo `Parser s a` y justifica cada componente. (pp. 45–47, 71–72)
[[Humano/Estudio/automatas/Soluciones/Autómatas - Simulacro - Soluciones#Solución M1|Ver solución]]

### M2 · 8 puntos · 8 min · Lenguajes
Define `L⁰`, `L*` y `L⁺` y demuestra `{ε}L = L`. Explica la diferencia entre una lista de palabras y la concatenación de palabras. (pp. 12–15)
[[Humano/Estudio/automatas/Soluciones/Autómatas - Simulacro - Soluciones#Solución M2|Ver solución]]

### M3 · 12 puntos · 15 min · Gramáticas
Da una GLC para palíndromos sobre `{a, b}`, deriva `baab` y justifica consistencia y completitud por inducción. (pp. 15–21)
[[Humano/Estudio/automatas/Soluciones/Autómatas - Simulacro - Soluciones#Solución M3|Ver solución]]

### M4 · 10 puntos · 12 min · Ambigüedad y transformaciones
Da dos derivaciones más a la izquierda de `sss` con `S → SS | s`. Factoriza `A → ab | ac | d` y elimina la recursión directa de `B → Bb | a`. (pp. 23–28)
[[Humano/Estudio/automatas/Soluciones/Autómatas - Simulacro - Soluciones#Solución M4|Ver solución]]

### M5 · 12 puntos · 15 min · Combinadores
Define `<*>` y `<$>` y calcula todos los resultados, en orden, de `many (symbol 'a')` sobre `ab`. Explica por qué un éxito con resto no prueba que toda la entrada pertenezca al lenguaje y cómo se verifica. (pp. 51–58)
[[Humano/Estudio/automatas/Soluciones/Autómatas - Simulacro - Soluciones#Solución M5|Ver solución]]

### M6 · 10 puntos · 12 min · Álgebras
Para `Parens`, da las álgebras de profundidad, ancho y concreción. Explica la deforestación y la limitación de usar una sola instancia `Parens Int` para varias interpretaciones. (pp. 113–115, 133–136)
[[Humano/Estudio/automatas/Soluciones/Autómatas - Simulacro - Soluciones#Solución M6|Ver solución]]

### M7 · 10 puntos · 12 min · Autómatas
Define la aceptación de un AFN y la construcción de subconjuntos. En el autómata M1 del manual, calcula el conjunto de estados tras `ba` y tras `bac`. (pp. 82–89)
[[Humano/Estudio/automatas/Soluciones/Autómatas - Simulacro - Soluciones#Solución M7|Ver solución]]

### M8 · 8 puntos · 10 min · Expresiones regulares
Describe el lenguaje de `(ε + bc)d` y construye una gramática regular para él. Explica la diferencia entre el `+` de las ER y el superíndice `⁺` de EBNF. (pp. 34–35, 96–98)
[[Humano/Estudio/automatas/Soluciones/Autómatas - Simulacro - Soluciones#Solución M8|Ver solución]]

### M9 · 10 puntos · 13 min · Bombeo
Demuestra que `{aⁿbⁿ | n ≥ 0}` no es regular con la versión del lema del manual. Declara el orden de las elecciones y justifica que la partición es arbitraria. (pp. 149–151)
[[Humano/Estudio/automatas/Soluciones/Autómatas - Simulacro - Soluciones#Solución M9|Ver solución]]

### M10 · 12 puntos · 15 min · Atributos y compilador
Explica el tipo auxiliar `Int → (Int, Tree)` de rep-min y por qué se realimenta el mínimo. Después sigue `execute`/`compileExpr` para la resta `8 − 3`: separa lo que hace el listado de la corrección propuesta. (pp. 124–125, 138–142)
[[Humano/Estudio/automatas/Soluciones/Autómatas - Simulacro - Soluciones#Solución M10|Ver solución]]

## Fuentes originales

- [[Humano/Materias/Automatas/3.]]
- [[Humano/Materias/Automatas/MAINt.pdf]]

## Retroalimentación

Crea un comentario con `./estudiar.sh comentar`. Los comentarios se conservan fuera de esta nota para no perderlos al regenerar.
