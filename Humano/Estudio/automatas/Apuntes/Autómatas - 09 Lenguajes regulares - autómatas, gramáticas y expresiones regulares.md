---
origen: ia
estado: pendiente_revision_humana
perfil: estudio
materia: automatas
tipo: apunte
ejecucion: 20261126T133727-5525ad41
fuentes: ["Humano/Materias/Automatas/MAINt.pdf"]
tags: [dos-cerebros, ia, apunte, automatas]
---
# Autómatas y Lenguajes Formales · 09 Lenguajes regulares - autómatas, gramáticas y expresiones regulares

> [!info] Apunte mejorado por IA
> Reescrito y ampliado a partir de tus apuntes originales (lista al final). Las secciones con ➕ añaden conocimiento que no estaba en clase. Pendiente de revisión humana.

[[Humano/Estudio/automatas/Autómatas - Mapa de estudio|Mapa de estudio]] · [[Humano/Estudio/automatas/Observaciones/Autómatas - 09 Lenguajes regulares - autómatas, gramáticas y expresiones regulares - Observaciones|Observaciones]] · [[Humano/Estudio/automatas/Practicas/Autómatas - 09 Lenguajes regulares - autómatas, gramáticas y expresiones regulares - Práctica|Práctica]] · [[Humano/Estudio/automatas/Soluciones/Autómatas - 09 Lenguajes regulares - autómatas, gramáticas y expresiones regulares - Soluciones|Soluciones]]

## Autómata finito determinista (AFD)
Una 5-tupla **M = (X, Q, d, S, F)**: alfabeto X, estados Q (finito), función de transición `d : Q × X → Q`, estado inicial S y estados finales F ⊆ Q. Lee la entrada símbolo a símbolo; acepta si termina en un estado final.

➕ Ejemplo: cadenas binarias con número par de 1.
```
Estados: Par (inicial, final), Impar
d(Par,0)=Par   d(Par,1)=Impar
d(Impar,0)=Impar d(Impar,1)=Par
```
`1011` → Par →1 Impar →0 Impar →1 Par →1 Impar: rechaza (tres 1).

En Haskell, un AFD se ejecuta con un fold: `acepta m xs = foldl d s xs ∈ f`.

## Autómata finito no determinista (AFN)
La transición devuelve un **conjunto** de estados: `d : Q × X → P(Q)`, y puede haber transiciones ε. Acepta si **alguna** elección lleva a un estado final.
**Equivalencia:** todo AFN tiene un AFD que reconoce el mismo lenguaje, por la **construcción de subconjuntos** (los estados del AFD son conjuntos de estados del AFN; en el peor caso 2ⁿ).

## Gramáticas regulares
Producciones de la forma `A → xB`, `A → x` o `A → ε` (lineal derecha). Correspondencia directa con autómatas:
- cada no terminal es un estado; `A → xB` es una transición A →x B; `A → ε` marca A como final.

➕ Para «par de 1»: `P → 0P | 1I | ε`, `I → 0I | 1P`.

## Expresiones regulares
Se construyen con ∅, ε, un símbolo `a`, unión `r + s` (o `r | s`), concatenación `rs` y estrella `r*`.

➕ Ejemplos:

| Lenguaje | Expresión |
|---|---|
| Binarias que terminan en 01 | `(0 + 1)*01` |
| Al menos una a | `(a + b)* a (a + b)*` |
| Identificadores | `letra (letra + dígito)*` |
| Par de 1 | `0*(10*10*)*` |

## Teorema de Kleene
Son **equivalentes**: AFD, AFN, AFN con ε, gramáticas regulares y expresiones regulares. Todos describen los **lenguajes regulares**.
➕ Construcciones: expresión → AFN-ε (Thompson); AFN → AFD (subconjuntos); AFD → expresión (eliminación de estados); AFD → AFD mínimo (Hopcroft / particiones).

## ➕ Propiedades de cierre
Los regulares son cerrados bajo unión, concatenación, estrella, **intersección y complemento** (las GLC no lo son en los dos últimos).

## Uso práctico
El **análisis léxico** (tokens) se especifica con expresiones regulares y se implementa como AFD; la estructura anidada (paréntesis, bloques) necesita GLC.

## Fuentes originales

- [[Humano/Materias/Automatas/MAINt.pdf]]

## Retroalimentación

Crea un comentario con `./estudiar.sh comentar`. Los comentarios se conservan fuera de esta nota para no perderlos al regenerar.
