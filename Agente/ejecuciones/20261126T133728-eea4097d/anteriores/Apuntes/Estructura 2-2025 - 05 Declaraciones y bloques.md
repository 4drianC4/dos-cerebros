---
origen: ia
estado: pendiente_revision_humana
perfil: estudio
materia: estructura
tipo: apunte
ejecucion: 20261126T133640-714b85b8
fuentes: ["Humano/Materias/EstructuraYSemantica22025/cap3/Cap3. Nombres, enlaces y ambientes.md", "Humano/Materias/EstructuraYSemantica22025/cap3/declaracionColateral.excalidraw.md", "Humano/Materias/EstructuraYSemantica22025/cap3/DeclaracionSecuencial.excalidraw.md", "Humano/Materias/EstructuraYSemantica22025/cap3/DeclaracionesRecursivas.excalidraw.md", "Humano/Materias/EstructuraYSemantica22025/cap3/BloqueComando.excalidraw.md", "Humano/Materias/EstructuraYSemantica22025/cap3/bloqueExpresion.excalidraw.md"]
tags: [dos-cerebros, ia, apunte, estructura]
---
# Estructura y Semántica 2/2025 · 05 Declaraciones y bloques

> [!info] Apunte mejorado por IA
> Reescrito y ampliado a partir de tus apuntes originales (lista al final). Las secciones con ➕ añaden conocimiento que no estaba en clase. Pendiente de revisión humana.

[[Humano/Estudio/estructura/Estructura 2-2025 - Mapa de estudio|Mapa de estudio]] · [[Humano/Estudio/estructura/Observaciones/Estructura 2-2025 - 05 Declaraciones y bloques - Observaciones|Observaciones]] · [[Humano/Estudio/estructura/Practicas/Estructura 2-2025 - 05 Declaraciones y bloques - Práctica|Práctica]] · [[Humano/Estudio/estructura/Soluciones/Estructura 2-2025 - 05 Declaraciones y bloques - Soluciones|Soluciones]]

## Declaración
Frase del programa que se **elabora** para **producir enlaces** (a diferencia de una expresión, que se evalúa para dar un valor, o un comando, que se ejecuta para cambiar el almacén).

## Tipos de declaraciones simples
- **Definición:** solo enlaza un nombre a un valor existente: `public const int MESES = 12;` Se usa para constantes y nombres de funciones.
- **Declaración de tipo:** `type Vector = array[1..3] of Real;`
- **Declaración de variable:** crea una variable y la enlaza: `var n = 3;` (C# infiere `int`), `var dosPi = 2 * Math.PI;` (infiere `double`).

## Declaraciones compuestas
### Colateral: `D1 and D2`
Se elaboran **independientemente**: ninguna puede usar los enlaces de la otra. El ambiente resultante es la unión.
```ml
val a = 2 and b = 3        (* b no puede usar a *)
```
### Secuencial: `D1 ; D2`
Los enlaces producidos por D1 **sí** se pueden usar en D2.
```ml
val a = 2; val b = a + 1   (* b = 3 *)
```
### Recursiva
La declaración usa los **mismos enlaces que produce**: necesaria para funciones recursivas.
```ml
fun fact n = if n = 0 then 1 else n * fact (n - 1)
```
➕ En ML `let rec`/`fun`; en Haskell todas las declaraciones de un `let` son mutuamente recursivas.

> [!note] «Colateral» aparece en varios sentidos en el curso: declaración colateral (independiente), comando colateral (orden de ejecución no especificado), expresión colateral y efecto colateral (cambio de estado, tema 09). No confundirlos.

## Bloques según su contenido
- **Bloque comando** `let D in C`: contiene una declaración y un **comando**; su efecto es **modificar el almacén**.
```c
{ int a = 0; a++; }
```
- **Bloque expresión** `let D in E`: contiene una declaración y una **expresión**; produce un **valor**.
```haskell
let r = 10.8; pi = 3.1416 in pi * r * r
```
Las declaraciones de un bloque son **locales** a él; las del bloque exterior, **globales** respecto a él.

## ➕ Ejemplo de ambiente
```pascal
var x: integer;           { ambiente global: x, p }
procedure p;
  var y: integer;         { dentro de p: x (global), y (local), p }
begin ... end;
```

## Fuentes originales

- [[Humano/Materias/EstructuraYSemantica22025/cap3/Cap3. Nombres, enlaces y ambientes]]
- [[Humano/Materias/EstructuraYSemantica22025/cap3/declaracionColateral.excalidraw]]
- [[Humano/Materias/EstructuraYSemantica22025/cap3/DeclaracionSecuencial.excalidraw]]
- [[Humano/Materias/EstructuraYSemantica22025/cap3/DeclaracionesRecursivas.excalidraw]]
- [[Humano/Materias/EstructuraYSemantica22025/cap3/BloqueComando.excalidraw]]
- [[Humano/Materias/EstructuraYSemantica22025/cap3/bloqueExpresion.excalidraw]]

## Retroalimentación

Crea un comentario con `./estudiar.sh comentar`. Los comentarios se conservan fuera de esta nota para no perderlos al regenerar.
