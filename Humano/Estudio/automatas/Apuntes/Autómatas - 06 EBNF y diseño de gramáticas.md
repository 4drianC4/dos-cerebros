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
# Autómatas y Lenguajes Formales · 06 EBNF y diseño de gramáticas

> [!info] Apunte mejorado por IA
> Reescrito y ampliado a partir de tus apuntes originales (lista al final). Las secciones con ➕ añaden conocimiento que no estaba en clase. Pendiente de revisión humana.

[[Humano/Estudio/automatas/Autómatas - Mapa de estudio|Mapa de estudio]] · [[Humano/Estudio/automatas/Observaciones/Autómatas - 06 EBNF y diseño de gramáticas - Observaciones|Observaciones]] · [[Humano/Estudio/automatas/Practicas/Autómatas - 06 EBNF y diseño de gramáticas - Práctica|Práctica]] · [[Humano/Estudio/automatas/Soluciones/Autómatas - 06 EBNF y diseño de gramáticas - Soluciones|Soluciones]]

## EBNF: abreviaturas de gramática

| Notación | Significado | Equivale a |
|---|---|---|
| `P?` | opcional | `X → P | ε` |
| `P*` | cero o más | `X → P X | ε` |
| `P⁺` | uno o más | `X → P X | P` |
| `(P | Q)` | agrupación | no terminal auxiliar |

Ejemplo: lista de identificadores separados por comas: `L → id (, id)*`.

## Construcciones sobre gramáticas
El libro muestra que las operaciones de lenguajes tienen su construcción gramatical: si `G₁` genera L y `G₂` genera M,
- **unión:** `S → S₁ | S₂`; **concatenación:** `S → S₁ S₂`; **clausura:** `S → S₁ S | ε`.
Así las GLC son cerradas bajo unión, concatenación y estrella (➕ pero **no** bajo intersección ni complemento).

## Método para diseñar una gramática
1. Escribir ejemplos de frases del lenguaje (y de no frases).
2. Identificar la estructura recursiva (¿qué se anida?).
3. Escribir reglas y comprobar con derivaciones.
4. Revisar ambigüedad y propiedades para el analizador (tema 05).

➕ Ejemplos:
- Números enteros con signo opcional: `Int → ('-')? Dig⁺`.
- Bloques: `Bloque → '{' Sent* '}'`, `Sent → Decl | Uso | Bloque`.
- Listas de Haskell: `Lista → '[' (Elem (',' Elem)*)? ']'`.

## Análisis léxico y sintáctico
- **Léxico (scanner):** agrupa caracteres en **tokens** (números, identificadores, palabras clave) y descarta espacios y comentarios. Normalmente usa lenguajes **regulares** (tema 09).
- **Sintáctico (parser):** verifica que la secuencia de tokens pertenezca a la GLC y construye el árbol.
➕ Separarlos simplifica la gramática y hace el análisis más eficiente.

## Fuentes originales

- [[Humano/Materias/Automatas/MAINt.pdf]]

## Retroalimentación

Crea un comentario con `./estudiar.sh comentar`. Los comentarios se conservan fuera de esta nota para no perderlos al regenerar.
