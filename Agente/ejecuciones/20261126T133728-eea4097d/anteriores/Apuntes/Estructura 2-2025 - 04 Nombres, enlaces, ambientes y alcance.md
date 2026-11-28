---
origen: ia
estado: pendiente_revision_humana
perfil: estudio
materia: estructura
tipo: apunte
ejecucion: 20261126T133640-714b85b8
fuentes: ["Humano/Materias/EstructuraYSemantica22025/cap3/Cap3. Nombres, enlaces y ambientes.md", "Humano/Materias/EstructuraYSemantica22025/cap3/Cap3_Nombre_Enlaces.pdf", "Humano/Materias/EstructuraYSemantica22025/cap3/Identificador.excalidraw.md", "Humano/Materias/EstructuraYSemantica22025/cap3/EnlacesYAmbientes.excalidraw.md", "Humano/Materias/EstructuraYSemantica22025/cap3/Alcance.excalidraw.md", "Humano/Materias/EstructuraYSemantica22025/cap3/ReglasdeAlcances.excalidraw.md"]
tags: [dos-cerebros, ia, apunte, estructura]
---
# Estructura y Semántica 2/2025 · 04 Nombres, enlaces, ambientes y alcance

> [!info] Apunte mejorado por IA
> Reescrito y ampliado a partir de tus apuntes originales (lista al final). Las secciones con ➕ añaden conocimiento que no estaba en clase. Pendiente de revisión humana.

[[Humano/Estudio/estructura/Estructura 2-2025 - Mapa de estudio|Mapa de estudio]] · [[Humano/Estudio/estructura/Observaciones/Estructura 2-2025 - 04 Nombres, enlaces, ambientes y alcance - Observaciones|Observaciones]] · [[Humano/Estudio/estructura/Practicas/Estructura 2-2025 - 04 Nombres, enlaces, ambientes y alcance - Práctica|Práctica]] · [[Humano/Estudio/estructura/Soluciones/Estructura 2-2025 - 04 Nombres, enlaces, ambientes y alcance - Soluciones|Soluciones]]

## Nombres (identificadores)
Cuestiones de diseño:
- ¿Distingue mayúsculas y minúsculas? (C y Java sí; Pascal y SQL no).
- ¿Palabras **reservadas** (no se pueden usar como nombre) o solo palabras **clave**?
- Longitud máxima, caracteres permitidos.
- Algunos lenguajes marcan el tipo en el nombre: Perl (`$escalar`, `@arreglo`, `%hash`), Ruby (`@atributo`, `$global`).

## Enlaces y ambientes
- **Enlace (binding):** asociación entre un **identificador** y una **entidad** (valor, variable, tipo, función).
- **Ambiente:** conjunto de enlaces vigentes en un punto del programa. Ejemplo: `{n → 3, pi → 3.1416, f → función}`.
- ➕ **Momento de enlace:** diseño del lenguaje (`+` es suma), compilación (tipo de una variable estática), carga, ejecución (valor de una variable).

## Ocurrencias de un identificador
- **De enlace (declaración):** donde se introduce: `int a;`.
- **Aplicada (uso):** donde se usa: `a + 1`, `cout << a`.

## Bloques y alcance
Un **bloque** es una construcción que delimita el alcance de sus declaraciones. El **alcance** de una declaración es la parte del programa donde su identificador es visible. Una declaración interna **oculta** a otra con el mismo nombre de un bloque externo.

## Alcance estático y dinámico
- **Estático (léxico):** el cuerpo de una función se evalúa en el **ambiente de su definición**. Se determina leyendo el texto. Casi todos los lenguajes (C, Java, Python, Haskell).
- **Dinámico:** el cuerpo se evalúa en el **ambiente de la llamada**. Depende de la secuencia de llamadas (Lisp antiguo, Bash, Emacs Lisp).

### Ejercicio de examen
```c
const int s = 2;
int f(int x)  { return s * x; }        // (1)
void p(int y) { print(f(y)); }         // (2)
void q(int z) { const int s = 3; print(f(z)); }   // (3)
int main()    { q(3); p(2); }
```
- **Estático:** `f` siempre ve la `s` global = 2. `q(3)` imprime `f(3) = 6`; `p(2)` imprime `4`.
- **Dinámico:** dentro de `q`, la `s` más reciente en la pila de llamadas es 3, así que `q(3)` imprime `9`; `p(2)` imprime `4` (solo ve la global).

## ➕ Tiempo de vida frente a alcance
El **alcance** es una propiedad del texto (dónde se ve el nombre); el **tiempo de vida** es una propiedad de la ejecución (cuándo existe la variable). Una variable `static` local en C tiene alcance local pero vive todo el programa.

## Fuentes originales

- [[Humano/Materias/EstructuraYSemantica22025/cap3/Cap3. Nombres, enlaces y ambientes]]
- [[Humano/Materias/EstructuraYSemantica22025/cap3/Cap3_Nombre_Enlaces.pdf]]
- [[Humano/Materias/EstructuraYSemantica22025/cap3/Identificador.excalidraw]]
- [[Humano/Materias/EstructuraYSemantica22025/cap3/EnlacesYAmbientes.excalidraw]]
- [[Humano/Materias/EstructuraYSemantica22025/cap3/Alcance.excalidraw]]
- [[Humano/Materias/EstructuraYSemantica22025/cap3/ReglasdeAlcances.excalidraw]]

## Retroalimentación

Crea un comentario con `./estudiar.sh comentar`. Los comentarios se conservan fuera de esta nota para no perderlos al regenerar.
