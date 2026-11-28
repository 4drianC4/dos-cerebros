---
origen: ia
estado: pendiente_revision_humana
perfil: estudio
materia: automatas
tipo: soluciones
ejecucion: 20261126T133727-5525ad41
fuentes: ["Humano/Materias/Automatas/Gramáticas libres de contexto.md", "Humano/Materias/Automatas/Notebook/AutomatasEjemplo1.excalidraw.md", "Humano/Materias/Automatas/Notebook/automatasPractica1.excalidraw.md", "Humano/Materias/Automatas/MAINt.pdf"]
tags: [dos-cerebros, ia, soluciones, automatas]
---
# Autómatas y Lenguajes Formales · 02 Secuencias, alfabetos y lenguajes · Soluciones

> [!warning] Propuesta de IA
> Pendiente de revisión humana. No sustituye las fuentes ni acredita dominio.

[[Humano/Estudio/automatas/Autómatas - Mapa de estudio|Mapa de estudio]] · [[Humano/Estudio/automatas/Apuntes/Autómatas - 02 Secuencias, alfabetos y lenguajes|Apunte]] · [[Humano/Estudio/automatas/Observaciones/Autómatas - 02 Secuencias, alfabetos y lenguajes - Observaciones|Observaciones]] · [[Humano/Estudio/automatas/Practicas/Autómatas - 02 Secuencias, alfabetos y lenguajes - Práctica|Práctica]]

### Solución P1
Alfabeto: conjunto finito de símbolos. Lenguaje: subconjunto de `T*`. Frase: elemento de un lenguaje. `L* = ⋃_{n≥0} Lⁿ` (incluye `ε`); `L⁺ = ⋃_{n≥1} Lⁿ`. `∅` no tiene frases; `{ε}` tiene exactamente una, la vacía.

### Solución P2
a) `LM = {ab, a, abb}` (de `a·b, a·ε, ab·b, ab·ε` → `ab` se repite).
b) `ML = {ba, bab, a, ab}`.
c) `L² = {aa, aab, aba, abab}`.
d) `∅L = ∅`; `{ε}L = L = {a, ab}`.

### Solución P3
a) Sí: `ab | aa | baa | ab | aa`.
b) Sí: `aa | aa | baa | aa`.
c) No. La segmentación es forzada: solo `baa` empieza por `b`; luego solo cabe `aa`, después `ab`, `aa`, `aa`, y queda una `b` suelta que no es palabra de `L`. (El apéndice del libro da las mismas tres respuestas.)

### Solución P4
- `{ε}L = {εt | t ∈ L} = {t | t ∈ L} = L`, porque `ε` es el neutro de la concatenación.
- `L* ⊆ (L*)*` porque `X ⊆ X*`. Para la otra inclusión, una palabra de `(L*)*` es una concatenación de palabras de `L*`, cada una concatenación de palabras de `L`; por asociatividad, es una concatenación de palabras de `L`, luego está en `L*`.

## Fuentes originales

- [[Humano/Materias/Automatas/Gramáticas libres de contexto]]
- [[Humano/Materias/Automatas/Notebook/AutomatasEjemplo1.excalidraw]]
- [[Humano/Materias/Automatas/Notebook/automatasPractica1.excalidraw]]
- [[Humano/Materias/Automatas/MAINt.pdf]]

## Retroalimentación

Crea un comentario con `./estudiar.sh comentar`. Los comentarios se conservan fuera de esta nota para no perderlos al regenerar.
