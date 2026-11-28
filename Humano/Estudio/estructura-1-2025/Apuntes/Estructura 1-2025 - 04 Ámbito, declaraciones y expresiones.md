---
origen: ia
estado: pendiente_revision_humana
perfil: estudio
materia: estructura-1-2025
tipo: apunte
ejecucion: 20261126T134048-0b37722f
fuentes: ["Humano/Materias/Estructura y Semantica/Apuntes de clases.md", "Humano/Materias/Estructura y Semantica/CAP3..md"]
tags: [dos-cerebros, ia, apunte, estructura-1-2025]
---
# Estructura y Semántica 1/2025 · 04 Ámbito, declaraciones y expresiones

> [!info] Apunte mejorado por IA
> Reescrito y ampliado a partir de tus apuntes originales (lista al final). Las secciones con ➕ añaden conocimiento que no estaba en clase. Pendiente de revisión humana.

[[Humano/Estudio/estructura-1-2025/Estructura 1-2025 - Mapa de estudio|Mapa de estudio]] · [[Humano/Estudio/estructura-1-2025/Observaciones/Estructura 1-2025 - 04 Ámbito, declaraciones y expresiones - Observaciones|Observaciones]] · [[Humano/Estudio/estructura-1-2025/Practicas/Estructura 1-2025 - 04 Ámbito, declaraciones y expresiones - Práctica|Práctica]] · [[Humano/Estudio/estructura-1-2025/Soluciones/Estructura 1-2025 - 04 Ámbito, declaraciones y expresiones - Soluciones|Soluciones]]

> [!tip] Ampliación: [[Humano/Estudio/estructura/Apuntes/Estructura 2-2025 - 04 Nombres, enlaces, ambientes y alcance|alcance]], [[Humano/Estudio/estructura/Apuntes/Estructura 2-2025 - 05 Declaraciones y bloques|declaraciones]], [[Humano/Estudio/estructura/Apuntes/Estructura 2-2025 - 06 Expresiones|expresiones]] y [[Humano/Estudio/estructura/Apuntes/Estructura 2-2025 - 09 Orden de evaluación y efectos colaterales|efectos colaterales]] en Estructura 2-2025.

## Ámbito estático y dinámico
- **Estático (léxico):** el significado de un nombre depende del **texto** del programa; los errores (variable no declarada) se detectan **en compilación**.
- **Dinámico:** depende de la **secuencia de llamadas** en ejecución; no se sabe en compilación qué declaración afectará al uso.
La nota asocia Smalltalk con tipado y ámbito dinámicos. ➕ Precisión: Smalltalk tiene **tipado dinámico** pero **alcance léxico** para sus variables; el alcance dinámico clásico aparece en Lisp antiguo, Bash o Emacs Lisp. Tipado y alcance son propiedades distintas.

➕ Ejemplo:
```
x = 1
f() { print(x) }
g() { x = 2 local; f() }
g()     -- estático imprime 1; dinámico imprime 2
```

## Declaraciones
Frases del programa que **producen enlaces** (nombre → entidad). Tipos:
- **Definición:** enlaza un nombre a un valor (constantes, funciones).
- **De variables y tipos.**
- **Colateral** (`D1 and D2`): independientes; ninguna usa enlaces de la otra. «Colateral» tiene varios significados en el curso.
- **Secuencial** (`D1; D2`): lo enlazado en D1 se puede usar en D2.
- **Recursiva:** usa los mismos enlaces que produce (funciones recursivas).
Notación: **D** = declaración, **C** = comando, **E** = expresión.

## Bloques
- **Bloque comando** (`let D in C`): contiene declaración y comando; modifica el almacén. Ejemplo `{ int a; a++; }`.
- **Bloque expresión** (`let D in E`): contiene declaración y expresión; produce un valor.

## Expresiones
**Frase de programa que se evalúa para producir un valor.** Importan el **orden de evaluación** y las reglas de **asociatividad y precedencia** (la nota escribe «presidencia», errata).
➕ Ejemplos:
- Precedencia: `2 + 3 * 4 = 14` (no 20).
- Asociatividad izquierda: `10 − 4 − 3 = 3`; derecha: `2 ^ 3 ^ 2 = 2 ^ 9 = 512`.
- Evaluación de derecha a izquierda (tema de las fotos de clase): en `f(a(), b())`, algunos compiladores de C evalúan `b()` antes que `a()`; el orden de los argumentos no está especificado en C.

## Efectos colaterales y no determinismo
- **Expresión comando (colateral):** además de producir un valor, **modifica** el almacén (`a++`, `x = y = 0`).
- **Comando colateral:** comandos cuyo orden de ejecución no está fijado; con variables compartidas el resultado es **no determinista** («computación efectivamente no determinística»).
- Con **efectos colaterales** «no sabemos qué puede pasar»: el resultado depende del orden.
➕ Ejemplo: con `int i = 1; int v = i++ + i++;` el resultado en C es **comportamiento indefinido**.

## Parámetros
El esquema de clase «parámetros de entrada → ¿cómo? → salida» introduce los **subprogramas** (ver [[Humano/Estudio/estructura/Apuntes/Estructura 2-2025 - 08 Subprogramas y paso de parámetros|paso de parámetros]]).

## Fuentes originales

- [[Humano/Materias/Estructura y Semantica/Apuntes de clases]]
- [[Humano/Materias/Estructura y Semantica/CAP3.]]

## Retroalimentación

Crea un comentario con `./estudiar.sh comentar`. Los comentarios se conservan fuera de esta nota para no perderlos al regenerar.
