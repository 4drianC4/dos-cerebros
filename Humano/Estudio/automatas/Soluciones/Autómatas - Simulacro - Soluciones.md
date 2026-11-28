---
origen: ia
estado: pendiente_revision_humana
perfil: estudio
materia: automatas
tipo: soluciones
ejecucion: 20261126T133727-5525ad41
fuentes: ["Humano/Materias/Automatas/3..md", "Humano/Materias/Automatas/MAINt.pdf"]
tags: [dos-cerebros, ia, soluciones, automatas]
---
# Autómatas y Lenguajes Formales · Simulacro · Soluciones

> [!warning] Propuesta de IA
> Pendiente de revisión humana. No sustituye las fuentes ni acredita dominio.

[[Humano/Estudio/automatas/Autómatas - Mapa de estudio|Mapa de estudio]] · [[Humano/Estudio/automatas/Simulacros/Autómatas - Simulacro|Simulacro]]

Abrir después del intento. Resoluciones propuestas por IA; los programas no se ejecutaron. Cada pregunta indica su criterio de corrección.

### Solución M1
`data TS1 = Single1 Station | Cons1 Station Time Time TS1` introduce alternativas y constructores nuevos; `type TS2 = ([(Station, Time, Time)], Station)` solo da un nombre a una composición existente. `Parser s a = [s] → [(a, [s])]`: recibe símbolos `s` y produce cero o más pares (resultado `a`, resto). La lista vacía es fracaso; el resto permite encadenar analizadores.
**Criterio:** alias frente a constructores (3); entrada y resultado (3); fracaso y resto (2). No llamar a `[]` «éxito vacío».

### Solución M2
`L⁰ = {ε}`; `L* = ⋃_{n≥0} Lⁿ`; `L⁺ = ⋃_{n≥1} Lⁿ`. `{ε}L = {εt | t ∈ L} = {t | t ∈ L} = L`. La estrella sobre el conjunto de palabras puede dar una **lista** como `[ab, aa]`; la estrella del lenguaje **concatena** y da la palabra `abaa`.
**Criterio:** definiciones (4); demostración (2); distinción (2).

### Solución M3
`P → ε | a | b | aPa | bPb`. `P ⇒ bPb ⇒ baPab ⇒ baab`.
Consistencia: los casos base son palíndromos y envolver con dos símbolos iguales conserva la propiedad. Completitud: por inducción en la longitud, un palíndromo de longitud ≥ 2 tiene extremos iguales y un centro más corto que también es palíndromo; se aplica la regla correspondiente.
**Criterio:** reglas (4); derivación (3); ambas direcciones (5).

### Solución M4
- `(ss)s`: `S ⇒ SS ⇒ SSS ⇒ sSS ⇒ ssS ⇒ sss`; `s(ss)`: `S ⇒ SS ⇒ sS ⇒ sSS ⇒ ssS ⇒ sss`.
- `A → aZ | d`, `Z → b | c`.
- `B → aR`, `R → bR | ε`.
**Criterio:** ambigüedad (4); factorización (3); eliminación con el caso de cero repeticiones (3).

### Solución M5
`<*>` aplica las funciones que produce el primer analizador a los valores del segundo, usando el resto intermedio; `<$>` transforma solo el resultado.
`many (symbol 'a') "ab" = [("a", "b"), ("", "ab")]`, primero la repetición más larga.
Ningún par tiene resto vacío, así que `ab` no pertenece a `a*`. Verificación: `test p s = any (null . snd) (p s)`.
**Criterio:** composición (4); resultados y orden (4); consumo completo (4).

### Solución M6
Profundidad `(\l r -> max (1 + l) r, 0)`; ancho exterior `(\_ r -> 1 + r, 0)`; concreción `(\l r -> "(" ++ l ++ ")" ++ r, "")`.
Deforestación: calcular la semántica directamente en el analizador, sin el árbol intermedio. Una única instancia `Parens Int` fija una sola interpretación; para profundidad y ancho (ambos `Int`) hay que pasar el álgebra explícita.
**Criterio:** álgebras (6); deforestación (2); instancia (2).

### Solución M7
`δ'(U, a) = ⋃_{q ∈ U} δ(q, a)`; estado inicial `{q₀}`; finales, los conjuntos que contienen un final. Se acepta si, tras leer **toda** la palabra, el conjunto contiene algún final.
En M1: tras `b`, `{A}`; tras `ba`, `{S, B}`; tras `bac`, `δ(S, c) ∪ δ(B, c) = {S, C}`. Contiene `C`, así que `bac` se acepta.
**Criterio:** aceptación (3); construcción (4); cálculos (3).

### Solución M8
`L((ε + bc)d) = {d, bcd}`. Gramática: `S → d | bA`, `A → cB`, `B → d`.
En la ER, `+` es **unión**; en EBNF, el superíndice `⁺` es **una o más repeticiones**.
**Criterio:** lenguaje (2); gramática que genera exactamente las dos palabras (4); notación (2).

### Solución M9
Supongamos `L` regular y sea `n` su constante (la elige el adversario). Tomo `x = ε`, `y = aⁿ`, `z = bⁿ`. **Para toda** partición `y = uvw` con `|v| > 0` (la elige el adversario) hay `p, q, r` con `u = aᵖ`, `v = a^q`, `w = aʳ`, `p + q + r = n`, `q > 0`. Con `i = 2` se obtiene `a^{n+q} bⁿ ∉ L`. Contradicción para cualquier partición.
**Criterio:** cuantificadores en orden (4); testigo y partición arbitraria (3); contradicción (3).

### Solución M10
`aux :: Tree → Int → (Int, Tree)` recibe el valor que se colocará en las hojas (heredado) y devuelve el mínimo del árbol original (sintetizado) junto con el árbol reconstruido. El mínimo global se pasa como argumento a la misma llamada que lo calcula; termina porque el mínimo no depende del valor de reemplazo (evaluación perezosa).
Listado para `8 − 3`: se emite `Push 8, Push 3, Apply (−)`; `execute` aplica `op a b` con `a` = tope (3) y `b` = 8, y calcula `3 − 8`. **Propuesta de IA pendiente de contrastar:** usar `op b a` manteniendo el orden de emisión.
**Criterio:** atributos y dependencias (6); seguimiento de la pila (4); rotular la corrección como propuesta (2).

## Fuentes originales

- [[Humano/Materias/Automatas/3.]]
- [[Humano/Materias/Automatas/MAINt.pdf]]

## Retroalimentación

Crea un comentario con `./estudiar.sh comentar`. Los comentarios se conservan fuera de esta nota para no perderlos al regenerar.
