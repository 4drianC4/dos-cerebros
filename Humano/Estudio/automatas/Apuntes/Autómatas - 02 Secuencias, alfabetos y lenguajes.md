---
origen: ia
estado: pendiente_revision_humana
perfil: estudio
materia: automatas
tipo: apunte
ejecucion: 20261126T133727-5525ad41
fuentes: ["Humano/Materias/Automatas/Gramáticas libres de contexto.md", "Humano/Materias/Automatas/Notebook/AutomatasEjemplo1.excalidraw.md", "Humano/Materias/Automatas/Notebook/automatasPractica1.excalidraw.md", "Humano/Materias/Automatas/MAINt.pdf"]
tags: [dos-cerebros, ia, apunte, automatas]
---
# Autómatas y Lenguajes Formales · 02 Secuencias, alfabetos y lenguajes

> [!info] Apunte mejorado por IA
> Reescrito y ampliado a partir de tus apuntes originales (lista al final). Las secciones con ➕ añaden conocimiento que no estaba en clase. Pendiente de revisión humana.

[[Humano/Estudio/automatas/Autómatas - Mapa de estudio|Mapa de estudio]] · [[Humano/Estudio/automatas/Observaciones/Autómatas - 02 Secuencias, alfabetos y lenguajes - Observaciones|Observaciones]] · [[Humano/Estudio/automatas/Practicas/Autómatas - 02 Secuencias, alfabetos y lenguajes - Práctica|Práctica]] · [[Humano/Estudio/automatas/Soluciones/Autómatas - 02 Secuencias, alfabetos y lenguajes - Soluciones|Soluciones]]

## Secuencias (definición inductiva)
Sea X un conjunto. El conjunto de secuencias **X\*** se define:
1. **ε** (secuencia vacía) es una secuencia.
2. Si `xs` es secuencia y `x ∈ X`, entonces `x : xs` es secuencia.
3. Nada más es secuencia.

Es un patrón de **definición por inducción** y corresponde casi exactamente al tipo `[x]` de Haskell (la diferencia: Haskell admite listas infinitas; la cláusula 3 las excluye).

Ejemplo de clase: X = {#, \*, @} → X\* = {ε, #, \*, @, #\*, @\*, \*@, \*\*\*, …} (infinito, cada secuencia finita).

## Alfabeto, lenguaje y frase
- **Alfabeto T:** conjunto **finito** de símbolos: {a, …, z}, {0, 1}, o palabras reservadas {if, else, for, while, return}.
- **Lenguaje:** cualquier subconjunto de T\*. Casos extremos: ∅ (ninguna frase), {ε} (solo la vacía), T\* (todas).
- **Frase (o palabra):** elemento de un lenguaje.

> [!warning] Ojo
> ∅ ≠ {ε}: el primero no tiene frases; el segundo tiene una, la vacía.

## Operaciones sobre lenguajes
Sean L y M lenguajes sobre T:

| Operación | Definición | Ejemplo con L = {a, b}, M = {c} |
|---|---|---|
| Unión | `L ∪ M` | {a, b, c} |
| Concatenación | `LM = {xy : x ∈ L, y ∈ M}` | {ac, bc} |
| Potencia | `L⁰ = {ε}`, `Lⁿ⁺¹ = L Lⁿ` | L² = {aa, ab, ba, bb} |
| Clausura de Kleene (reflexiva y transitiva) | `L* = ∪_{n≥0} Lⁿ` | {ε, a, b, aa, ab, …} |
| Clausura positiva | `L⁺ = ∪_{n≥1} Lⁿ = L L*` | sin ε (salvo que ε ∈ L) |
| ➕ Complemento | `T* − L` | |
| ➕ Intersección | `L ∩ M` | |

➕ Propiedades útiles: `L{ε} = L`, `L∅ = ∅`, `(L*)* = L*`, en general `LM ≠ ML`.

## ➕ Por qué no basta con conjuntos
Describir y probar propiedades de conjuntos infinitos con notación de conjuntos es incómodo. Por eso se introducen **definiciones sintácticas**: las **gramáticas** (tema 03).

## Fuentes originales

- [[Humano/Materias/Automatas/Gramáticas libres de contexto]]
- [[Humano/Materias/Automatas/Notebook/AutomatasEjemplo1.excalidraw]]
- [[Humano/Materias/Automatas/Notebook/automatasPractica1.excalidraw]]
- [[Humano/Materias/Automatas/MAINt.pdf]]

## Retroalimentación

Crea un comentario con `./estudiar.sh comentar`. Los comentarios se conservan fuera de esta nota para no perderlos al regenerar.
