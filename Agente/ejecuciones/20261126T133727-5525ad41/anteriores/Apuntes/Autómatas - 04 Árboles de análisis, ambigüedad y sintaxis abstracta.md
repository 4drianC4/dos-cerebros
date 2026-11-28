---
origen: ia
estado: pendiente_revision_humana
perfil: estudio
materia: automatas
tipo: apunte
ejecucion: 20261126T133319-7c502b23
fuentes: ["Humano/Materias/Automatas/Gramáticas libres de contexto.md", "Humano/Materias/Automatas/Notebook/SintaxisConcretayAbscracta.excalidraw.md", "Humano/Materias/Automatas/Notebook/dearbolacadconcreta.excalidraw.md", "Humano/Materias/Automatas/MAINt.pdf"]
tags: [dos-cerebros, ia, apunte, automatas]
---
# Autómatas y Lenguajes Formales · 04 Árboles de análisis, ambigüedad y sintaxis abstracta

> [!info] Apunte mejorado por IA
> Reescrito y ampliado a partir de tus apuntes originales (lista al final). Las secciones con ➕ añaden conocimiento que no estaba en clase. Pendiente de revisión humana.

[[Humano/Estudio/automatas/Autómatas - Mapa de estudio|Mapa de estudio]] · [[Humano/Estudio/automatas/Observaciones/Autómatas - 04 Árboles de análisis, ambigüedad y sintaxis abstracta - Observaciones|Observaciones]] · [[Humano/Estudio/automatas/Practicas/Autómatas - 04 Árboles de análisis, ambigüedad y sintaxis abstracta - Práctica|Práctica]] · [[Humano/Estudio/automatas/Soluciones/Autómatas - 04 Árboles de análisis, ambigüedad y sintaxis abstracta - Soluciones|Soluciones]]

## Árbol de análisis (parse tree)
Representación **gráfica de una derivación**: la raíz es S, cada nodo interno es un no terminal y sus hijos son el lado derecho de la regla aplicada; las hojas, leídas de izquierda a derecha, forman la frase. Distintas derivaciones con las mismas reglas (izquierda o derecha) dan el **mismo árbol**.

## Ambigüedad
Una gramática es **ambigua** si alguna frase tiene **dos o más árboles** distintos (equivalentemente, dos derivaciones más a la izquierda distintas).

➕ Ejemplo clásico:
```
E → E + E | E * E | n
```
`2 + 3 * 4` tiene dos árboles: `(2 + 3) * 4 = 20` y `2 + (3 * 4) = 14`. La ambigüedad es grave porque el **significado** depende del árbol.

➕ Solución: estratificar por **prioridad** y fijar **asociatividad**:
```
E → E + T | T        -- + menor prioridad, asociativo a la izquierda
T → T * F | F
F → (E) | n
```
➕ Otro caso famoso: el `else` colgante (`if c then if d then s else t`).

➕ Detectar si una GLC es ambigua es **indecidible** en general; existen lenguajes **inherentemente ambiguos** (toda gramática que los genera es ambigua).

## Sintaxis concreta y abstracta
- **Sintaxis concreta:** la gramática completa, con paréntesis, separadores y palabras clave; describe cómo se **escribe** el programa.
- **Sintaxis abstracta:** solo la estructura esencial; en Haskell es un `data`. El analizador convierte la cadena (concreta) en un **árbol de sintaxis abstracta** (AST).
```haskell
data Expr = Num Int | Suma Expr Expr | Mul Expr Expr
-- "(2 + 3) * 4"  ==>  Mul (Suma (Num 2) (Num 3)) (Num 4)
```
Los paréntesis desaparecen del AST: ya están representados por la forma del árbol.

> [!note] Las notas «Sintaxis concreta y abstracta» y «de árbol a cadena concreta» del cuaderno son dibujos sin texto recuperable; este apunte reconstruye el tema con el libro.

## ➕ De árbol a cadena (pretty printing)
La operación inversa: recorrer el AST y producir texto, insertando paréntesis solo donde la prioridad lo exige.

## Fuentes originales

- [[Humano/Materias/Automatas/Gramáticas libres de contexto]]
- [[Humano/Materias/Automatas/Notebook/SintaxisConcretayAbscracta.excalidraw]]
- [[Humano/Materias/Automatas/Notebook/dearbolacadconcreta.excalidraw]]
- [[Humano/Materias/Automatas/MAINt.pdf]]

## Retroalimentación

Crea un comentario con `./estudiar.sh comentar`. Los comentarios se conservan fuera de esta nota para no perderlos al regenerar.
