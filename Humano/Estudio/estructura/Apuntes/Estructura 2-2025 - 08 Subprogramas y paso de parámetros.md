---
origen: ia
estado: pendiente_revision_humana
perfil: estudio
materia: estructura
tipo: apunte
ejecucion: 20261126T133728-eea4097d
fuentes: ["Humano/Materias/EstructuraYSemantica22025/cap5/Cap 5. Estructuras y semántica de lenguajes de programación.md", "Humano/Materias/EstructuraYSemantica22025/cap5/Cap5_Subprogramas.pdf", "Humano/Materias/EstructuraYSemantica22025/cap5/introduccion.excalidraw.md", "Humano/Materias/EstructuraYSemantica22025/cap5/funcion.excalidraw.md", "Humano/Materias/EstructuraYSemantica22025/cap5/ParametrosyArgumentos.excalidraw.md", "Humano/Materias/EstructuraYSemantica22025/cap5/Mecanismodepasodeparametros.excalidraw.md", "Humano/Materias/EstructuraYSemantica22025/cap5/PasoDeParametrosPorDefinicion.excalidraw.md", "Humano/Materias/EstructuraYSemantica22025/Examenes pasados/EJERCICIOS_2025.pdf", "Humano/Materias/EstructuraYSemantica22025/Examenes pasados/ejemplo_examen1.pdf", "Humano/Materias/EstructuraYSemantica22025/Examenes pasados/ExamenPP1.excalidraw.md", "Humano/Materias/EstructuraYSemantica22025/Examenes pasados/Drawing 2025-09-29 11.40.02.excalidraw.md"]
tags: [dos-cerebros, ia, apunte, estructura]
---
# Estructura y Semántica 2/2025 · 08 Subprogramas y paso de parámetros

> [!info] Apunte mejorado por IA
> Reescrito y ampliado a partir de tus apuntes originales (lista al final). Las secciones con ➕ añaden conocimiento que no estaba en clase. Pendiente de revisión humana.

[[Humano/Estudio/estructura/Estructura 2-2025 - Mapa de estudio|Mapa de estudio]] · [[Humano/Estudio/estructura/Observaciones/Estructura 2-2025 - 08 Subprogramas y paso de parámetros - Observaciones|Observaciones]] · [[Humano/Estudio/estructura/Practicas/Estructura 2-2025 - 08 Subprogramas y paso de parámetros - Práctica|Práctica]] · [[Humano/Estudio/estructura/Soluciones/Estructura 2-2025 - 08 Subprogramas y paso de parámetros - Soluciones|Soluciones]]

## Abstracción y subprogramas
*Divide et impera*. Un **subprograma** encapsula un algoritmo: su **definición** describe la interfaz (nombre, parámetros) y las acciones; una **llamada** pide ejecutarlo. Abstraer es quedarse con la información relevante.

Características:
1. Un **único punto de entrada**.
2. Quien llama se **suspende** mientras el subprograma se ejecuta (un solo subprograma activo a la vez).
3. Al terminar, el control **vuelve** al punto de la llamada.

## Función y procedimiento
- **Función (abstracción de expresión):** su cuerpo es una expresión; se llama para obtener un **valor** (que puede ser otra función).
- **Procedimiento (abstracción de comando):** su cuerpo es un comando; se llama para **actualizar el almacén**.
➕ Otras abstracciones (Watt): de **selector** (devuelve una variable para acceder a un componente, como el índice de un arreglo o `operator[]` en C++), de **tipo** y **genéricas**.

## Parámetros formales y actuales
- **Formales:** los declarados en la cabecera (`x` en `f(int x)`); son marcadores de posición.
- **Actuales (argumentos):** los valores o expresiones de la llamada (`f(3 + 1)`).

## Mecanismos de paso de parámetros

### Por copia

| Mecanismo | Entrada | Salida | Lenguaje |
|---|---|---|---|
| **Valor** (`in`) | copia el valor del actual al formal | — | C, Java (primitivos), Ada `in` |
| **Resultado** (`out`) | — | al terminar copia el formal al actual | Ada `out` |
| **Valor-resultado** (`in out`) | copia al entrar | copia al salir | Ada `in out`, Fortran |

### Por definición (por enlace)
El formal se **enlaza** directamente a la entidad del actual (no se copia):
- **Constante:** enlazado al valor (como valor, pero sin poder modificarlo).
- **Variable / referencia:** enlazado a la **misma variable**: los cambios se ven fuera de inmediato (`&` en C++, `var` en Pascal, `ref` en C#).
- **Procedimental / funcional:** se pasa un subprograma como argumento.

➕ **Por nombre** (Algol 60): el argumento se re-evalúa cada vez que se usa (relacionado con el orden normal, tema 09).

### Diferencia entre valor-resultado y referencia
Solo se nota con **alias**: si el mismo actual se pasa dos veces, o el subprograma accede a la variable global que se pasó.
```
procedure p(x, y)  { x := x + 1; y := y + 1 }
a := 0; p(a, a)
-- referencia: a = 2   (ambos formales son la misma variable)
-- valor-resultado: a = 1   (cada formal copia 0, suma 1, y se copia 1 de vuelta)
```

## Ejercicio de examen (pseudo-Pascal)
```
adicionar(valor v, w: Vector; resultado sum: Vector)   -- sum[i] := v[i] + w[i]
normal(valor_resultado u: Vector)                      -- divide cada u[i] entre la suma
principal: a[i] := i; b[i] := i + 1; c[i] := 0  (i = 1..3)
           adicionar(a, b, c); normal(c)
```
- Antes: `a = [1, 2, 3]`, `b = [2, 3, 4]`, `c = [0, 0, 0]`.
- Tras `adicionar`: `sum` es de resultado, se copia a c al terminar: `c = [3, 5, 7]`; a y b no cambian (valor).
- Tras `normal(c)`: s = 15; `u = [0.2, 0.333…, 0.467]` y se copia a c al salir: `c = [0.2, 0.333, 0.467]`.
- **Ambiente** dentro de `normal`: `{u → copia local de c, i, s}` más los enlaces globales visibles (`Vector`, `a`, `b`, `c`, `adicionar`, `normal`).

## Parámetros con valores predeterminados
`def saludar(nombre, saludo="Hola")` (Python, C++, Kotlin): si se omite el argumento, se usa el valor por defecto. ➕ Parámetros con nombre: `saludar(saludo="Buenas", nombre="Ana")`.

## Fuentes originales

- [[Humano/Materias/EstructuraYSemantica22025/cap5/Cap 5. Estructuras y semántica de lenguajes de programación]]
- [[Humano/Materias/EstructuraYSemantica22025/cap5/Cap5_Subprogramas.pdf]]
- [[Humano/Materias/EstructuraYSemantica22025/cap5/introduccion.excalidraw]]
- [[Humano/Materias/EstructuraYSemantica22025/cap5/funcion.excalidraw]]
- [[Humano/Materias/EstructuraYSemantica22025/cap5/ParametrosyArgumentos.excalidraw]]
- [[Humano/Materias/EstructuraYSemantica22025/cap5/Mecanismodepasodeparametros.excalidraw]]
- [[Humano/Materias/EstructuraYSemantica22025/cap5/PasoDeParametrosPorDefinicion.excalidraw]]
- [[Humano/Materias/EstructuraYSemantica22025/Examenes pasados/EJERCICIOS_2025.pdf]]
- [[Humano/Materias/EstructuraYSemantica22025/Examenes pasados/ejemplo_examen1.pdf]]
- [[Humano/Materias/EstructuraYSemantica22025/Examenes pasados/ExamenPP1.excalidraw]]
- [[Humano/Materias/EstructuraYSemantica22025/Examenes pasados/Drawing 2025-09-29 11.40.02.excalidraw]]

## Retroalimentación

Crea un comentario con `./estudiar.sh comentar`. Los comentarios se conservan fuera de esta nota para no perderlos al regenerar.
