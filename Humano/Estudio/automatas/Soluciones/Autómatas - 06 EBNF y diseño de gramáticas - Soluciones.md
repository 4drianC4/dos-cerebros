---
origen: ia
estado: pendiente_revision_humana
perfil: estudio
materia: automatas
tipo: soluciones
ejecucion: 20261126T133727-5525ad41
fuentes: ["Humano/Materias/Automatas/MAINt.pdf"]
tags: [dos-cerebros, ia, soluciones, automatas]
---
# Autómatas y Lenguajes Formales · 06 EBNF y diseño de gramáticas · Soluciones

> [!warning] Propuesta de IA
> Pendiente de revisión humana. No sustituye las fuentes ni acredita dominio.

[[Humano/Estudio/automatas/Autómatas - Mapa de estudio|Mapa de estudio]] · [[Humano/Estudio/automatas/Apuntes/Autómatas - 06 EBNF y diseño de gramáticas|Apunte]] · [[Humano/Estudio/automatas/Observaciones/Autómatas - 06 EBNF y diseño de gramáticas - Observaciones|Observaciones]] · [[Humano/Estudio/automatas/Practicas/Autómatas - 06 EBNF y diseño de gramáticas - Práctica|Práctica]]

### Solución P1
a) `S → a B`, `B → b B | ε`
b) `L → x R`, `R → , x R | ε`
c) `N → d N | d`
d) `D → tipo id O`, `O → = expr | ε`

### Solución P2
`id → letra (letra | dígito | _)*`

### Solución P3
```
Prog   → Asig*
Asig   → id = Expr ;
Expr   → Term (+ Term)*
Term   → Factor (* Factor)*
Factor → num | id | ( Expr )
```
Léxico: `id`, `num`, los símbolos `= ; + * ( )` y los espacios (que se descartan). El resto es sintáctico.

### Solución P4
En la ER, `a + b` es **unión**: `{a, b}`. En EBNF, `a⁺` es **una o más** repeticiones: `{a, aa, aaa, …}`.

## Fuentes originales

- [[Humano/Materias/Automatas/MAINt.pdf]]

## Retroalimentación

Crea un comentario con `./estudiar.sh comentar`. Los comentarios se conservan fuera de esta nota para no perderlos al regenerar.
