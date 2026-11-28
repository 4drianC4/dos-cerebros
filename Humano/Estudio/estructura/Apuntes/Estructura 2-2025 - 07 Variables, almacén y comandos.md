---
origen: ia
estado: pendiente_revision_humana
perfil: estudio
materia: estructura
tipo: apunte
ejecucion: 20261126T133728-eea4097d
fuentes: ["Humano/Materias/EstructuraYSemantica22025/cap4/cap4. Expresiones y sentencias de asignación - Expresiones y comandos.md", "Humano/Materias/EstructuraYSemantica22025/cap4/Arreglos.excalidraw.md", "Humano/Materias/EstructuraYSemantica22025/cap4/Comandos.excalidraw.md", "Humano/Materias/EstructuraYSemantica22025/cap4/referencias-colgantes.excalidraw.md", "Humano/Materias/EstructuraYSemantica22025/cap4/cap4_Expresiones_Asignaciones.pdf"]
tags: [dos-cerebros, ia, apunte, estructura]
---
# Estructura y Semántica 2/2025 · 07 Variables, almacén y comandos

> [!info] Apunte mejorado por IA
> Reescrito y ampliado a partir de tus apuntes originales (lista al final). Las secciones con ➕ añaden conocimiento que no estaba en clase. Pendiente de revisión humana.

[[Humano/Estudio/estructura/Estructura 2-2025 - Mapa de estudio|Mapa de estudio]] · [[Humano/Estudio/estructura/Observaciones/Estructura 2-2025 - 07 Variables, almacén y comandos - Observaciones|Observaciones]] · [[Humano/Estudio/estructura/Practicas/Estructura 2-2025 - 07 Variables, almacén y comandos - Práctica|Práctica]] · [[Humano/Estudio/estructura/Soluciones/Estructura 2-2025 - 07 Variables, almacén y comandos - Soluciones|Soluciones]]

## Variable
Objeto que **contiene un valor** que puede **inspeccionarse y modificarse**. Modela un estado del mundo real que cambia: la población actual de Cochabamba, el estado civil de María, el salario del portero. Es característica de los lenguajes **imperativos** (en los funcionales puros no existe).

## Modelo abstracto de almacenamiento
- Un **almacén** es una colección de **celdas**.
- Cada celda está **libre** o **asignada**.
- Una celda asignada tiene un **contenido**: un valor almacenable o *indefinido*.
- **Tiempo de vida:** una variable local está viva mientras su bloque está activo; al salir, su celda se libera.

## Tipos de variables según su tiempo de vida

| Tipo | Se crea | Se destruye | Ejemplo |
|---|---|---|---|
| Global | al iniciar el programa | al terminar | variable de módulo |
| Local (de pila) | al entrar al bloque | al salir | variable de función |
| De montículo (heap) | explícitamente (`new`, `malloc`) | explícitamente (`delete`, `free`) o por recolector de basura | nodos de lista |
| ➕ Persistente | sobrevive al programa | — | archivos, bases de datos |

> [!warning] Corrección
> El apunte original llama a las de montículo «variables pila o variables de montón». Son cosas distintas: las **de pila** (stack) son las locales automáticas; las **de montón** (heap) se crean y eliminan en cualquier momento y se acceden **por punteros**.

## Variables compuestas y arreglos
Una variable compuesta tiene componentes que se actualizan por separado (`v[2] := 5`). ➕ Arreglos **estáticos** (tamaño fijo en compilación), **dinámicos** (tamaño fijado al crearse) y **flexibles** (cambian de tamaño, como `ArrayList` o listas de Python).

## Referencias colgantes
Un puntero que apunta a una celda **ya liberada**. Usarla es un error grave: resultado indefinido o caída del programa (pregunta de examen).
```c
int* p() { int x = 10; return &x; }   // x muere al salir: puntero colgante
int* q = malloc(sizeof(int)); free(q); *q = 5;   // uso después de liberar
```
➕ Lo contrario es la **fuga de memoria**: memoria asignada que ya nadie puede alcanzar y nunca se libera. Soluciones: recolector de basura (Java, Python), propiedad y préstamos (Rust), punteros inteligentes (C++).

## Comandos
Frase que se **ejecuta** para **actualizar variables** (el almacén):
- **Salto** (`skip`), **asignación** (`x := e`; múltiple `a, b := b, a`), **llamada a procedimiento**.
- **Secuencial** `C1; C2`; **colateral** `C1, C2` (orden no especificado; si comparten variables el resultado es no determinista); **condicional** (`if`, `case`); **iterativo** (`while`, `for`, `repeat`).

➕ **Comando colateral y no determinismo:** `x := 1, x := 2` puede dejar x en 1 o 2: es «computación efectivamente no determinística».

## Expresión comando
Una expresión con efecto colateral (tema 06): `a = pi * r * r` en C es a la vez expresión (vale el área) y comando (modifica a).

## Fuentes originales

- [[Humano/Materias/EstructuraYSemantica22025/cap4/cap4. Expresiones y sentencias de asignación - Expresiones y comandos]]
- [[Humano/Materias/EstructuraYSemantica22025/cap4/Arreglos.excalidraw]]
- [[Humano/Materias/EstructuraYSemantica22025/cap4/Comandos.excalidraw]]
- [[Humano/Materias/EstructuraYSemantica22025/cap4/referencias-colgantes.excalidraw]]
- [[Humano/Materias/EstructuraYSemantica22025/cap4/cap4_Expresiones_Asignaciones.pdf]]

## Retroalimentación

Crea un comentario con `./estudiar.sh comentar`. Los comentarios se conservan fuera de esta nota para no perderlos al regenerar.
