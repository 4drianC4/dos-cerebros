---
origen: ia
estado: pendiente_revision_humana
perfil: estudio
materia: estructura
tipo: apunte
ejecucion: 20261126T094230-d6bec732
fuentes: ["Humano/Materias/EstructuraYSemantica22025/cap4/cap4. Expresiones y sentencias de asignación - Expresiones y comandos.md", "Humano/Materias/EstructuraYSemantica22025/cap4/cap4_Expresiones_Asignaciones.pdf", "Humano/Materias/EstructuraYSemantica22025/cap4/expresiones.excalidraw.md", "Humano/Materias/EstructuraYSemantica22025/cap4/ExpresionComando.excalidraw.md"]
tags: [dos-cerebros, ia, apunte, estructura]
---
# Estructura y Semántica 2/2025 · 06 Expresiones

> [!info] Apunte mejorado por IA
> Reescrito y ampliado a partir de tus apuntes originales (lista al final). Las secciones con ➕ añaden conocimiento que no estaba en clase. Pendiente de revisión humana.

[[Humano/Estudio/estructura/Estructura 2-2025 - Mapa de estudio|Mapa de estudio]] · [[Humano/Estudio/estructura/Observaciones/Estructura 2-2025 - Observaciones|Observaciones]] · [[Humano/Estudio/estructura/Practicas/Estructura 2-2025 - Práctica|Práctica]] · [[Humano/Estudio/estructura/Simulacros/Estructura 2-2025 - Simulacro|Simulacro]] · [[Humano/Estudio/estructura/Soluciones/Estructura 2-2025 - Soluciones|Soluciones]]

## Qué es una expresión
Frase del programa que se **evalúa** para **producir un valor**. Su significado depende del **orden de evaluación** de operadores y operandos y de las reglas de **precedencia** y **asociatividad**.

Componentes de una expresión aritmética: operadores, operandos, paréntesis y llamadas a funciones. Operadores **unarios** (`-x`, `!b`), **binarios** (`a + b`) y **ternarios** (`c ? x : y`). Notación: **infija** (`a + b`), **prefija** (`(+ a b)` en Lisp/Scheme), **posfija** (`x++`). En C, `++` y `--` son prefijos o posfijos con distinto valor: `x++` devuelve el valor anterior, `++x` el nuevo.

## Cuestiones de diseño
1. Reglas de **precedencia**: ¿qué operador se aplica primero? `(pp + sp) / 2` necesita paréntesis.
2. Reglas de **asociatividad**: entre operadores de igual precedencia.
3. **Orden de evaluación de los operandos.**
4. ¿Se permiten **efectos secundarios** en operandos?
5. ¿Hay **sobrecarga** de operadores definida por el usuario?
6. ¿Qué **mezcla de tipos** se permite (conversiones implícitas)?

## Precedencia y asociatividad
Precedencia habitual (de mayor a menor): `**` > `*  /  %` > `+  −` > comparaciones > `not` > `and` > `or`.

- **Asociatividad izquierda:** `a − b + c − d = ((a − b) + c) − d`.
- **Asociatividad derecha:** potencia: `2 ** 3 ** 2 = 2 ** 9 = 512` (en Python y Ruby); asignación en C: `a = b = 0`.

➕ Ejemplo: `((e + 3) * a / b) / (b * 6)` con e = 1, a = 4, b = 2 → `(4 * 4 / 2) / 12 = 8 / 12 ≈ 0.667`.

## Tipos de expresiones
- **Literales** (`3`, `'a'`) y **accesos** a constantes y variables.
- **Construcciones** (de registros o listas): `(1, "a")`, `[1, 2]`.
- **Aplicaciones de función**: un operador es la denotación de una función: `a + b ≡ +(a, b)`.
- **Condicionales:** `if x > y then y else x` (expresión, produce valor); en C, `x > y ? y : x`.
- **Expresiones de bloque** (tema 05).

## Expresión comando
Una expresión que **además modifica el almacén** (tiene efecto colateral):
```c
a = pi * r * r     // en C la asignación es una expresión: devuelve el valor asignado
x++                // devuelve x y lo incrementa
```
Por eso en C se puede escribir `while ((c = getchar()) != EOF)`.

## ➕ Evaluación en cortocircuito
En `a && b`, si `a` es falso no se evalúa `b`. Permite `if (p != NULL && p->v > 0)` sin error. Pascal original evaluaba ambos operandos.

## Fuentes originales

- [[Humano/Materias/EstructuraYSemantica22025/cap4/cap4. Expresiones y sentencias de asignación - Expresiones y comandos]]
- [[Humano/Materias/EstructuraYSemantica22025/cap4/cap4_Expresiones_Asignaciones.pdf]]
- [[Humano/Materias/EstructuraYSemantica22025/cap4/expresiones.excalidraw]]
- [[Humano/Materias/EstructuraYSemantica22025/cap4/ExpresionComando.excalidraw]]

## Retroalimentación

Crea un comentario con `./estudiar.sh comentar`. Los comentarios se conservan fuera de esta nota para no perderlos al regenerar.
