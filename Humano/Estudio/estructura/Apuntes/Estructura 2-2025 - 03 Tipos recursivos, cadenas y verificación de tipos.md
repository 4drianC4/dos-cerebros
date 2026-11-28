---
origen: ia
estado: pendiente_revision_humana
perfil: estudio
materia: estructura
tipo: apunte
ejecucion: 20261126T133728-eea4097d
fuentes: ["Humano/Materias/EstructuraYSemantica22025/cap2/Cap 2. Teoría de valores y tipos.md", "Humano/Materias/EstructuraYSemantica22025/cap2/TiposRecursivos.excalidraw.md", "Humano/Materias/EstructuraYSemantica22025/cap2/Ejemplo cadena.excalidraw.md", "Humano/Materias/EstructuraYSemantica22025/cap2/VerificacionDeTipos.excalidraw.md", "Humano/Materias/EstructuraYSemantica22025/cap2/cap2_Tipos.pdf"]
tags: [dos-cerebros, ia, apunte, estructura]
---
# Estructura y Semántica 2/2025 · 03 Tipos recursivos, cadenas y verificación de tipos

> [!info] Apunte mejorado por IA
> Reescrito y ampliado a partir de tus apuntes originales (lista al final). Las secciones con ➕ añaden conocimiento que no estaba en clase. Pendiente de revisión humana.

[[Humano/Estudio/estructura/Estructura 2-2025 - Mapa de estudio|Mapa de estudio]] · [[Humano/Estudio/estructura/Observaciones/Estructura 2-2025 - 03 Tipos recursivos, cadenas y verificación de tipos - Observaciones|Observaciones]] · [[Humano/Estudio/estructura/Practicas/Estructura 2-2025 - 03 Tipos recursivos, cadenas y verificación de tipos - Práctica|Práctica]] · [[Humano/Estudio/estructura/Soluciones/Estructura 2-2025 - 03 Tipos recursivos, cadenas y verificación de tipos - Soluciones|Soluciones]]

## Tipos recursivos
Se definen en términos de sí mismos, como los fractales. Una **lista de enteros** es vacía o un entero seguido de una lista:
`ListaEnt = Unit + (Entero × ListaEnt)`
```haskell
data Lista a = Vacia | Cons a (Lista a)
data Arbol a = Hoja | Nodo (Arbol a) a (Arbol a)
```
Su cardinalidad es infinita (aunque cada valor es finito). En lenguajes imperativos se implementan con **punteros** (`struct Nodo { int v; struct Nodo* sig; }`).

## Cadenas
¿Primitivas o compuestas? Depende del lenguaje:

| Lenguaje | Cadena |
|---|---|
| SNOBOL, ML | primitiva |
| Ada, C | arreglo de caracteres (C: terminado en `'\0'`) |
| Prolog, Haskell | lista de caracteres |
| Java, C# | objeto de una clase (`String`, inmutable) |
| Python | secuencia inmutable |

Operaciones típicas: igualdad, concatenación, selección de caracteres o subcadenas, orden lexicográfico. ➕ Diseño: longitud fija (Pascal antiguo), limitada o dinámica.

## Arreglo frente a lista
- **Arreglo:** acceso por **índice** en O(1); tamaño normalmente fijo.
- **Lista:** se recorre desde el inicio (O(n) para llegar al elemento i); crece y se reduce fácilmente.

## Verificación de tipos
Comprobar que cada operación recibe operandos del tipo correcto.

| | Tipado estático | Tipado dinámico |
|---|---|---|
| Cuándo | en compilación | en ejecución |
| Ventaja | errores detectados antes, código más eficiente | flexibilidad y rapidez de desarrollo (respuesta del examen) |
| Ejemplos | Java, C, Haskell, Rust | Python, Ruby, JavaScript, Smalltalk |

- **Tipado fuerte:** no permite usar un valor como si fuera de otro tipo sin conversión explícita (Python, Haskell). **Débil:** conversiones implícitas permisivas (C, JavaScript: `"5" * 2 = 10`).
- ➕ **Inferencia de tipos:** el compilador deduce los tipos sin anotaciones (Haskell, ML, `var` en C#/Java).
- ➕ **Equivalencia de tipos:** **estructural** (mismo contenido) frente a **nominal** (mismo nombre declarado).

## ➕ Ejemplo de error de tipos
```python
"edad: " + 20        # Python: TypeError en ejecución (fuerte, dinámico)
```
```java
String s = "edad: " + 20;   // Java: válido, conversión explícita definida por el lenguaje
int x = "20";               // Java: error en compilación (estático)
```

## Fuentes originales

- [[Humano/Materias/EstructuraYSemantica22025/cap2/Cap 2. Teoría de valores y tipos]]
- [[Humano/Materias/EstructuraYSemantica22025/cap2/TiposRecursivos.excalidraw]]
- [[Humano/Materias/EstructuraYSemantica22025/cap2/Ejemplo cadena.excalidraw]]
- [[Humano/Materias/EstructuraYSemantica22025/cap2/VerificacionDeTipos.excalidraw]]
- [[Humano/Materias/EstructuraYSemantica22025/cap2/cap2_Tipos.pdf]]

## Retroalimentación

Crea un comentario con `./estudiar.sh comentar`. Los comentarios se conservan fuera de esta nota para no perderlos al regenerar.
