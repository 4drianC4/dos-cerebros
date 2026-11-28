---
origen: ia
estado: pendiente_revision_humana
perfil: estudio
materia: automatas
tipo: apunte
ejecucion: 20261126T133727-5525ad41
fuentes: ["Humano/Materias/Automatas/Gramáticas libres de contexto.md", "Humano/Materias/Automatas/Notebook/AutomatasPractica2.excalidraw.md", "Humano/Materias/Automatas/MAINt.pdf"]
tags: [dos-cerebros, ia, apunte, automatas]
---
# Autómatas y Lenguajes Formales · 03 Gramáticas libres de contexto y derivaciones

> [!info] Apunte mejorado por IA
> Reescrito y ampliado a partir de tus apuntes originales (lista al final). Las secciones con ➕ añaden conocimiento que no estaba en clase. Pendiente de revisión humana.

[[Humano/Estudio/automatas/Autómatas - Mapa de estudio|Mapa de estudio]] · [[Humano/Estudio/automatas/Observaciones/Autómatas - 03 Gramáticas libres de contexto y derivaciones - Observaciones|Observaciones]] · [[Humano/Estudio/automatas/Practicas/Autómatas - 03 Gramáticas libres de contexto y derivaciones - Práctica|Práctica]] · [[Humano/Estudio/automatas/Soluciones/Autómatas - 03 Gramáticas libres de contexto y derivaciones - Soluciones|Soluciones]]

## De la definición inductiva a la gramática
**Palíndromos sobre {a, b, c}** (definición de clase):
- ε es palíndromo; `a`, `b`, `c` son palíndromos;
- si P es palíndromo, también `aPa`, `bPb`, `cPc`.

Como reglas de producción:
```
P → ε | a | b | c | aPa | bPb | cPc
```
Una **gramática es un conjunto de reglas**. Los **terminales** son los símbolos del alfabeto (minúsculas: a, b, c); los **no terminales** son variables que representan sublenguajes (mayúsculas: P, S, A).

## Definición formal
Una gramática libre de contexto (GLC) es una tupla **G = (T, N, R, S)**:
- **T:** terminales (finito). **N:** no terminales (finito), disjunto de T.
- **R:** producciones de la forma `A → α`, con A ∈ N y α ∈ (T ∪ N)\*.
- **S ∈ N:** símbolo inicial.

«Libre de contexto» porque el lado izquierdo es **un solo no terminal**: A se reescribe igual sin importar lo que lo rodea.

## Derivaciones
`βAγ ⇒ βαγ` si `A → α`. `⇒*` es cero o más pasos. El **lenguaje** de G es `L(G) = {w ∈ T* : S ⇒* w}`.

Ejemplo: `P ⇒ aPa ⇒ abPba ⇒ abcba`.

- **Derivación más a la izquierda:** siempre se reescribe el no terminal de más a la izquierda (análogamente, más a la derecha).
- De la práctica: una cadena terminal se deriva en **uno o más** pasos, porque desde S hay que aplicar al menos una regla.

## ➕ Ejemplos de gramáticas que hay que saber escribir

| Lenguaje | Gramática |
|---|---|
| `aⁿbⁿ`, n ≥ 0 | `S → aSb | ε` |
| Paréntesis balanceados | `S → (S)S | ε` |
| Cadenas de longitud par sobre {a,b} | `S → aaS | abS | baS | bbS | ε` (o `S → XXS | ε`, `X → a | b`) |
| Igual número de a y b | `S → aSbS | bSaS | ε` |
| Expresiones | `E → E + T | T`, `T → T * F | F`, `F → (E) | n` |

## ➕ Jerarquía de Chomsky

| Tipo | Reglas | Reconocedor |
|---|---|---|
| 3 regulares | `A → aB | a | ε` | autómata finito |
| 2 libres de contexto | `A → α` | autómata de pila |
| 1 sensibles al contexto | `αAβ → αγβ` | autómata linealmente acotado |
| 0 sin restricciones | cualquier | máquina de Turing |

`aⁿbⁿ` es libre de contexto pero no regular; `aⁿbⁿcⁿ` no es libre de contexto (tema 10).

## Fuentes originales

- [[Humano/Materias/Automatas/Gramáticas libres de contexto]]
- [[Humano/Materias/Automatas/Notebook/AutomatasPractica2.excalidraw]]
- [[Humano/Materias/Automatas/MAINt.pdf]]

## Retroalimentación

Crea un comentario con `./estudiar.sh comentar`. Los comentarios se conservan fuera de esta nota para no perderlos al regenerar.
