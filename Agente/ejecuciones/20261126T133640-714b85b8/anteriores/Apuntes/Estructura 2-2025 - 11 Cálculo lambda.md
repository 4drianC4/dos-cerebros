---
origen: ia
estado: pendiente_revision_humana
perfil: estudio
materia: estructura
tipo: apunte
ejecucion: 20261126T094230-d6bec732
fuentes: ["Humano/Materias/EstructuraYSemantica22025/cap6/Cap6. Lenguajes de programación funcional.md", "Humano/Materias/EstructuraYSemantica22025/cap6/expresionesLambda.excalidraw.md", "Humano/Materias/EstructuraYSemantica22025/cap6/AplicacionDeFuncionesLambda.excalidraw.md", "Humano/Materias/EstructuraYSemantica22025/cap6/OcurrenciaDeUnTermino.excalidraw.md", "Humano/Materias/EstructuraYSemantica22025/cap6/ReduccionLambda.excalidraw.md", "Humano/Materias/EstructuraYSemantica22025/cap6/FormaNormal.excalidraw.md", "Humano/Materias/EstructuraYSemantica22025/cap6/Logica.excalidraw.md", "Humano/Materias/EstructuraYSemantica22025/cap6/LP_Funcional.pdf", "Humano/Materias/EstructuraYSemantica22025/Practica Segundo Parcial/spejemplo2.excalidraw.md", "Humano/Materias/EstructuraYSemantica22025/Practica Segundo Parcial/ejemplo_examen.pdf", "Humano/Materias/EstructuraYSemantica22025/Practica Segundo Parcial/ejerciciosSegundo.pdf", "Humano/Materias/EstructuraYSemantica22025/Practica Segundo Parcial/EX_SEG.pdf"]
tags: [dos-cerebros, ia, apunte, estructura]
---
# Estructura y Semántica 2/2025 · 11 Cálculo lambda

> [!info] Apunte mejorado por IA
> Reescrito y ampliado a partir de tus apuntes originales (lista al final). Las secciones con ➕ añaden conocimiento que no estaba en clase. Pendiente de revisión humana.

[[Humano/Estudio/estructura/Estructura 2-2025 - Mapa de estudio|Mapa de estudio]] · [[Humano/Estudio/estructura/Observaciones/Estructura 2-2025 - Observaciones|Observaciones]] · [[Humano/Estudio/estructura/Practicas/Estructura 2-2025 - Práctica|Práctica]] · [[Humano/Estudio/estructura/Simulacros/Estructura 2-2025 - Simulacro|Simulacro]] · [[Humano/Estudio/estructura/Soluciones/Estructura 2-2025 - Soluciones|Soluciones]]

## Qué es
Formalismo creado por **Alonzo Church** (años 30) para expresar el cómputo **solo con funciones**. Es **universal**: toda función computable se puede expresar en él (equivale a la máquina de Turing). Es la base teórica de los lenguajes funcionales: aporta una sintaxis mínima, una semántica de función como transformación de argumentos y una forma de definir primitivas.

## Sintaxis
Solo tres formas de **término**:
```
e ::= x            variable
    | λx. e        abstracción (función de parámetro x y cuerpo e)
    | e1 e2        aplicación
```
Convenciones: la aplicación asocia a la izquierda (`f a b = (f a) b`); el cuerpo de λ se extiende lo más posible; `λx y. e = λx. λy. e` (currificación).

## Variables libres y ligadas (ocurrencia de un término)
En `λx. x y`, x está **ligada** (por el λ) e y está **libre**. `FV(e)` es el conjunto de variables libres:
`FV(x) = {x}`, `FV(λx. e) = FV(e) − {x}`, `FV(e1 e2) = FV(e1) ∪ FV(e2)`.

## Operaciones
- **Renombre α:** cambiar el nombre de una variable ligada por otra que no aparezca libre: `λx. x ≡ λy. y`. Los términos son **α-equivalentes**.
- **Reducción β:** un **redex** es `(λv. e) e'`; se reduce sustituyendo las ocurrencias libres de v en e por e': `(λx. x + 1) 3 → 3 + 1`. Antes de sustituir, renombrar si hay captura de variables.
- ➕ **Reducción η:** `λx. f x → f` si x no es libre en f.

## Forma normal
Un término **sin redex**. Es **única** si existe (Church-Rosser), pero no todo término la tiene: `Ω = (λx. x x)(λx. x x)` se reduce a sí mismo para siempre.
- **Orden normal** (reducir el redex más externo y a la izquierda primero) **siempre** encuentra la forma normal si existe.
- **Orden aplicativo** (argumentos primero) puede no terminar: `(λx. y) Ω` en orden normal da `y`; en aplicativo se cuelga.

### Ejemplo de examen
`(λx. λy. (λz. + x z)) 3 4 → (λy. (λz. + 3 z)) 4 → λz. + 3 z`. Forma normal: **`λz. + 3 z`** (y no aparece en el cuerpo, así que se descarta; el resultado sigue siendo una función).

## Codificación de Church
**Booleanos:** `true = λx y. x`, `false = λx y. y`, `if = λb t e. b t e`, `and = λp q. p q p`, `not = λp. p false true`.

**Números:** `n = λf x. fⁿ x` → `0 = λf x. x`, `1 = λf x. f x`, `2 = λf x. f (f x)`.
- `succ = λn f x. f (n f x)`
- `suma = λm n f x. m f (n f x)`
- `mult = λm n f. m (n f)`
- `pred = λn f x. n (λg h. h (g f)) (λu. x) (λu. u)`
- `resta = λm n. n pred m`
- `esCero = λn. n (λx. false) true`

➕ Comprobación: `suma 1 2 = λf x. 1 f (2 f x) = λf x. f (f (f x)) = 3`.

## Recursión: el combinador Y
El cálculo λ no tiene nombres para llamarse a sí mismo; la recursión se logra con un **combinador de punto fijo**:
`Y = λf. (λx. f (x x)) (λx. f (x x))`, que cumple `Y g = g (Y g)`.

### Ejercicio de examen: multiplicación por sumas sucesivas
`mult = Y (λr m n. if (esCero n) 0 (suma m (r m (pred n))))`
Comprobar `3 × 2`:
```
mult 3 2 → suma 3 (mult 3 1)
         → suma 3 (suma 3 (mult 3 0))
         → suma 3 (suma 3 0) = suma 3 3 = 6
```
### Ejercicio de examen: mcd
`mcd = Y (λr x y. if (esCero y) x (r y (mod x y)))`. Con `mcd 2 3 → mcd 3 2 → mcd 2 1 → mcd 1 0 = 1`.

## Lógica y cálculo λ
El dibujo «Lógica» del capítulo relaciona los conectivos con sus codificaciones; con `true`, `false`, `and`, `or = λp q. p p q` y `not` se construyen las tablas de verdad por reducción.

## Fuentes originales

- [[Humano/Materias/EstructuraYSemantica22025/cap6/Cap6. Lenguajes de programación funcional]]
- [[Humano/Materias/EstructuraYSemantica22025/cap6/expresionesLambda.excalidraw]]
- [[Humano/Materias/EstructuraYSemantica22025/cap6/AplicacionDeFuncionesLambda.excalidraw]]
- [[Humano/Materias/EstructuraYSemantica22025/cap6/OcurrenciaDeUnTermino.excalidraw]]
- [[Humano/Materias/EstructuraYSemantica22025/cap6/ReduccionLambda.excalidraw]]
- [[Humano/Materias/EstructuraYSemantica22025/cap6/FormaNormal.excalidraw]]
- [[Humano/Materias/EstructuraYSemantica22025/cap6/Logica.excalidraw]]
- [[Humano/Materias/EstructuraYSemantica22025/cap6/LP_Funcional.pdf]]
- [[Humano/Materias/EstructuraYSemantica22025/Practica Segundo Parcial/spejemplo2.excalidraw]]
- [[Humano/Materias/EstructuraYSemantica22025/Practica Segundo Parcial/ejemplo_examen.pdf]]
- [[Humano/Materias/EstructuraYSemantica22025/Practica Segundo Parcial/ejerciciosSegundo.pdf]]
- [[Humano/Materias/EstructuraYSemantica22025/Practica Segundo Parcial/EX_SEG.pdf]]

## Retroalimentación

Crea un comentario con `./estudiar.sh comentar`. Los comentarios se conservan fuera de esta nota para no perderlos al regenerar.
