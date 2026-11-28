---
origen: ia
estado: pendiente_revision_humana
perfil: estudio
materia: estructura-1-2025
tipo: apunte
ejecucion: 20261126T095407-569e300c
fuentes: ["Humano/Materias/Estructura y Semantica/CAP2. TEORÍA DE VALORES Y TIPOS.md", "Humano/Materias/Estructura y Semantica/CAP3..md"]
tags: [dos-cerebros, ia, apunte, estructura-1-2025]
---
# Estructura y Semántica 1/2025 · 03 Valores y tipos

> [!info] Apunte mejorado por IA
> Reescrito y ampliado a partir de tus apuntes originales (lista al final). Las secciones con ➕ añaden conocimiento que no estaba en clase. Pendiente de revisión humana.

[[Humano/Estudio/estructura-1-2025/Estructura 1-2025 - Mapa de estudio|Mapa de estudio]] · [[Humano/Estudio/estructura-1-2025/Observaciones/Estructura 1-2025 - Observaciones|Observaciones]] · [[Humano/Estudio/estructura-1-2025/Practicas/Estructura 1-2025 - Práctica|Práctica]] · [[Humano/Estudio/estructura-1-2025/Simulacros/Estructura 1-2025 - Simulacro|Simulacro]] · [[Humano/Estudio/estructura-1-2025/Soluciones/Estructura 1-2025 - Soluciones|Soluciones]]

> [!tip] Ampliación con más ejemplos: [[Humano/Estudio/estructura/Apuntes/Estructura 2-2025 - 02 Valores y tipos compuestos|Estructura 2-2025 · 02]].

## Tipo y valor
- **Tipo:** conjunto de valores (con operaciones): `{true, false}`, `{0, 1, 2, 3, 4}`, `{'a', 'b', 'c'}`.
- **Valor:** cantidad que puede **evaluarse**, **almacenarse**, formar parte de una **estructura** y pasarse como **parámetro** de entrada o salida.

## Valores de primera clase
> [!warning] Corrección
> El apunte dice que los valores de primera clase «no pueden ser salida». Es al revés: un valor de **primera clase** puede usarse **sin restricciones**: evaluarse, almacenarse, pasarse como argumento **y devolverse como resultado**. En C las funciones no son de primera clase (solo punteros a función); en Haskell, JavaScript o Python sí.

## Tipos primitivos
No están compuestos de otros tipos.
| | Java | C# | Ada |
|---|---|---|---|
| Entero | `int` | `int` | `Integer` |
| Booleano | `boolean` | `bool` | `Boolean` |
| Carácter | `char` | `char` | `Character` |
En SNOBOL (orientado al manejo de cadenas) las cadenas son primitivas.

## Tipos compuestos
### Producto cartesiano (×)
Estructuras y registros:
```c
struct empleado { int codigo; char* nombre; float salario; };
```
Formalmente `Entero × Cadena × Real`; en extenso: `{…, (10102, "Juan Morales", 2300.5), (20210, "Silvia Anaya", 10000), …}`.
**Tuplas homogéneas:** `Sⁿ = S × … × S` con cardinalidad `#(Sⁿ) = (#S)ⁿ`. **Tupla cero:** `S⁰` tiene un único valor (➕ el tipo `Unit`, `()`).

### Unión disyunta (+)
Un valor de uno de varios tipos, con etiqueta: uniones de C++, **registros variantes** de Ada, **constructores** en ML (`datatype num = Ent of int | Real of real`). `EntOReal = Entero + Real`; cardinalidad `#(S + T) = #S + #T`.
➕ Respuesta a la tarea «diferencia entre registros y uniones»: un **registro** (producto) contiene **todos** sus campos a la vez; una **unión** contiene **uno** de ellos a la vez (y en la unión disyunta se sabe cuál).

### Mapeo (→)
Funciones o arreglos: transforman valores de un tipo en otro. `par : Entero → Bool`.
Cardinalidad: `#(S → T) = (#T)^(#S)`.

> [!warning] Corrección
> El apunte concluye `#(par) = 2`. Con dominio `{−3, …, 3}` (7 enteros) y codominio Bool (2 valores), hay `2⁷ = 128` funciones posibles de ese tipo; el 2 es la cardinalidad de **Bool**, no la del mapeo.

### Politipo
Familia de tipos representada con **letras griegas**: `length : [α] → Int` (polimorfismo paramétrico).

## ➕ Ejercicio
`Color = {rojo, verde, azul}`, `Bool = {V, F}`: `#(Color × Bool) = 6`, `#(Color + Bool) = 5`, `#(Bool → Color) = 3² = 9`, `#(Color → Bool) = 2³ = 8`.

## Fuentes originales

- [[Humano/Materias/Estructura y Semantica/CAP2. TEORÍA DE VALORES Y TIPOS]]
- [[Humano/Materias/Estructura y Semantica/CAP3.]]

## Retroalimentación

Crea un comentario con `./estudiar.sh comentar`. Los comentarios se conservan fuera de esta nota para no perderlos al regenerar.
