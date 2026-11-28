---
origen: ia
estado: pendiente_revision_humana
perfil: estudio
materia: estructura
tipo: apunte
ejecucion: 20261126T133728-eea4097d
fuentes: ["Humano/Materias/EstructuraYSemantica22025/cap2/Cap 2. Teoría de valores y tipos.md", "Humano/Materias/EstructuraYSemantica22025/cap2/cap2_Tipos.pdf", "Humano/Materias/EstructuraYSemantica22025/cap2/Cap2p1.excalidraw.md", "Humano/Materias/EstructuraYSemantica22025/cap2/TiposCompuestos.excalidraw.md", "Humano/Materias/EstructuraYSemantica22025/cap2/productoCartesiano.excalidraw.md", "Humano/Materias/EstructuraYSemantica22025/cap2/Union Disyunta.excalidraw.md", "Humano/Materias/EstructuraYSemantica22025/cap2/UnionDisyuntaRep.excalidraw.md", "Humano/Materias/EstructuraYSemantica22025/cap2/Mapeos.excalidraw.md", "Humano/Materias/EstructuraYSemantica22025/cap2/ConjuntoPotencia.excalidraw.md", "Humano/Materias/EstructuraYSemantica22025/cap2/Division de tipos.canvas", "Humano/Materias/EstructuraYSemantica22025/cap2/ResolPractica.excalidraw.md", "Humano/Materias/EstructuraYSemantica22025/Examenes pasados/Ejercicios_pp.pdf"]
tags: [dos-cerebros, ia, apunte, estructura]
---
# Estructura y Semántica 2/2025 · 02 Valores y tipos compuestos

> [!info] Apunte mejorado por IA
> Reescrito y ampliado a partir de tus apuntes originales (lista al final). Las secciones con ➕ añaden conocimiento que no estaba en clase. Pendiente de revisión humana.

[[Humano/Estudio/estructura/Estructura 2-2025 - Mapa de estudio|Mapa de estudio]] · [[Humano/Estudio/estructura/Observaciones/Estructura 2-2025 - 02 Valores y tipos compuestos - Observaciones|Observaciones]] · [[Humano/Estudio/estructura/Practicas/Estructura 2-2025 - 02 Valores y tipos compuestos - Práctica|Práctica]] · [[Humano/Estudio/estructura/Soluciones/Estructura 2-2025 - 02 Valores y tipos compuestos - Soluciones|Soluciones]]

## Valor y tipo
- **Valor:** entidad que existe durante el cómputo: se puede **evaluar**, **almacenar**, pasar como **parámetro**, devolver y ser **componente** de una estructura.
- **Tipo:** conjunto de valores **con operaciones** que se aplican uniformemente a ellos. Ejemplos: `Bool = {true, false}`; enteros pequeños `{−10, …, 10}`.
- `{true, 'a', 1, 2}` no es un tipo primitivo, pero puede verse como un valor de un tipo **compuesto** (por ejemplo, una unión).

**Cardinalidad** `#T`: cuántos valores tiene el tipo. Sirve para razonar sobre los tipos compuestos.

## Tipos primitivos
Sus valores **no se pueden descomponer**: enteros, reales, booleanos, caracteres, enumeraciones (`{lun, mar, …}`). En SNOBOL las cadenas son primitivas.

## Tipos compuestos
Se construyen a partir de otros con unos pocos constructores:

| Constructor | Notación | Cardinalidad | En los lenguajes |
|---|---|---|---|
| Producto cartesiano | `S × T` | `#S · #T` | registros, `struct`, tuplas |
| Unión disyunta | `S + T` | `#S + #T` | registros variantes (Ada), `union` etiquetada, `data` de Haskell/ML |
| Mapeo | `S → T` | `(#T)^(#S)` | arreglos, funciones |
| Conjunto potencia | `℘(S)` | `2^(#S)` | `set` de Pascal |
| Recursivo | `L = Unit + (T × L)` | infinita | listas, árboles (tema 03) |

### Producto cartesiano
```c
struct Empleado { int codigo; char* nombre; float salario; };
```
Formalmente `Entero × Cadena × Real`. Un valor: `(10102, "Juan Morales", 2300.5)`. **Tuplas homogéneas:** `Sⁿ`, con `#(Sⁿ) = (#S)ⁿ`. La tupla cero `S⁰ = Unit` tiene **un** único valor `()`.

### Unión disyunta (suma etiquetada)
Un valor es **o** de S **o** de T, y se sabe de cuál (lleva una etiqueta):
```haskell
data Numero = Ent Int | Real Float          -- Entero + Real
```
➕ La `union` de C **no** es disyunta: no guarda etiqueta y permite leer un campo con el tipo equivocado. Por eso Ada usa registros variantes con discriminante.

### Mapeo
Un arreglo `a : array [0..9] of Bool` es un mapeo `{0..9} → Bool`: hay `2¹⁰ = 1024` arreglos posibles. Una función `par : Entero → Bool` es otro mapeo.

### Conjunto potencia
`set of {rojo, verde, azul}` tiene `2³ = 8` valores (desde `{}` hasta `{rojo, verde, azul}`).

## Ejercicio tipo examen
```c
enum Tipo {EMAIL, TELEFONO};
struct Contacto { enum Tipo t; Tipo dato; union { char* cad; int num; } v; };
```
Representación formal: `{EMAIL, TELEFONO} × Tipo × (Cadena + Entero)` (opción d del examen): la `union` es una suma, el `struct` un producto.

## ➕ Cálculo de cardinalidades
`Bool = {V, F}`, `Dia = {lun, mar, mie}`:
- `#(Bool × Dia) = 6`, `#(Bool + Dia) = 5`, `#(Dia → Bool) = 2³ = 8`, `#(Bool → Dia) = 3² = 9`, `#℘(Dia) = 8`.

## ➕ Polimorfismo (politipos)
Una **familia de tipos** se escribe con variables de tipo (letras griegas): `id : α → α`, `length : [α] → Int`. Es **polimorfismo paramétrico**: la misma función sirve para todos los tipos, pero no puede hacer operaciones que dependan del tipo concreto (pregunta de examen). El **polimorfismo ad hoc** (sobrecarga) da comportamientos distintos según el tipo (`+` para enteros y reales).

## Fuentes originales

- [[Humano/Materias/EstructuraYSemantica22025/cap2/Cap 2. Teoría de valores y tipos]]
- [[Humano/Materias/EstructuraYSemantica22025/cap2/cap2_Tipos.pdf]]
- [[Humano/Materias/EstructuraYSemantica22025/cap2/Cap2p1.excalidraw]]
- [[Humano/Materias/EstructuraYSemantica22025/cap2/TiposCompuestos.excalidraw]]
- [[Humano/Materias/EstructuraYSemantica22025/cap2/productoCartesiano.excalidraw]]
- [[Humano/Materias/EstructuraYSemantica22025/cap2/Union Disyunta.excalidraw]]
- [[Humano/Materias/EstructuraYSemantica22025/cap2/UnionDisyuntaRep.excalidraw]]
- [[Humano/Materias/EstructuraYSemantica22025/cap2/Mapeos.excalidraw]]
- [[Humano/Materias/EstructuraYSemantica22025/cap2/ConjuntoPotencia.excalidraw]]
- [[Humano/Materias/EstructuraYSemantica22025/cap2/Division de tipos.canvas]]
- [[Humano/Materias/EstructuraYSemantica22025/cap2/ResolPractica.excalidraw]]
- [[Humano/Materias/EstructuraYSemantica22025/Examenes pasados/Ejercicios_pp.pdf]]

## Retroalimentación

Crea un comentario con `./estudiar.sh comentar`. Los comentarios se conservan fuera de esta nota para no perderlos al regenerar.
