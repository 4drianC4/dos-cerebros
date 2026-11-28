---
origen: ia
estado: pendiente_revision_humana
perfil: estudio
materia: estructura-1-2025
tipo: apunte
ejecucion: 20261126T134048-0b37722f
fuentes: ["Humano/Materias/Estructura y Semantica/CAP1. Introducción.md"]
tags: [dos-cerebros, ia, apunte, estructura-1-2025]
---
# Estructura y Semántica 1/2025 · 02 Criterios de evaluación de lenguajes

> [!info] Apunte mejorado por IA
> Reescrito y ampliado a partir de tus apuntes originales (lista al final). Las secciones con ➕ añaden conocimiento que no estaba en clase. Pendiente de revisión humana.

[[Humano/Estudio/estructura-1-2025/Estructura 1-2025 - Mapa de estudio|Mapa de estudio]] · [[Humano/Estudio/estructura-1-2025/Observaciones/Estructura 1-2025 - 02 Criterios de evaluación de lenguajes - Observaciones|Observaciones]] · [[Humano/Estudio/estructura-1-2025/Practicas/Estructura 1-2025 - 02 Criterios de evaluación de lenguajes - Práctica|Práctica]] · [[Humano/Estudio/estructura-1-2025/Soluciones/Estructura 1-2025 - 02 Criterios de evaluación de lenguajes - Soluciones|Soluciones]]

¿Cómo elegir un lenguaje? Con criterios (Sebesta): **legibilidad**, **escribibilidad**, **fiabilidad** y ➕ **costo**.

## Legibilidad
Facilidad para **leer y entender** programas. Antes de los años 70 los lenguajes se diseñaban pensando en la máquina; con el concepto de **ciclo de vida del software** se vio que el **mantenimiento** depende sobre todo de la legibilidad, y se pasó a una orientación **hacia el ser humano**.

Factores:
- **Simplicidad:** pocas construcciones básicas se aprenden mejor. La complica la **multiplicidad** (varias formas de hacer lo mismo). En Java, incrementar un entero: `count = count + 1`, `count += 1`, `count++`, `++count`.
- **Sobrecarga de operadores:** un símbolo con varios significados (`+` para números, cadenas, arreglos). Útil, pero si el usuario define sobrecargas sin sentido, reduce la legibilidad.
- **Ortogonalidad:** un conjunto pequeño de primitivas que se combinan de pocas maneras para construir todas las estructuras, **sin excepciones**. Ejemplo de falta: en C los `struct` se pueden devolver desde funciones pero los arreglos no; si un lenguaje con punteros no permite apuntar a arreglos, faltan estructuras útiles. Más ortogonal = menos excepciones = más simple. (➕ Demasiada ortogonalidad, como en Algol 68, también complica.)
- **Tipos de datos adecuados:** `timeout = true` se entiende mejor que `timeout = 1` (C original no tenía booleanos).
- **Diseño sintáctico:** palabras clave claras (`end if` frente a `}`), que la forma sugiera el significado.

## Escribibilidad
Facilidad para **crear** programas en un dominio. Comparte factores con la legibilidad:
- **Simplicidad y ortogonalidad:** pocas primitivas y reglas consistentes; con un conjunto simple se resuelven problemas complejos.
- **Expresividad:** operadores potentes y formas convenientes de especificar cálculos: el `for` de Java escribe bucles de conteo más fácil que `while`; ➕ en Python, `sum(x*x for x in v)`.

## Fiabilidad
Un programa es **fiable** si funciona según su especificación **en todas las condiciones**. Factores:
- **Comprobación de tipos:** detectar errores de tipo, en compilación o ejecución. Java comprueba casi todo en compilación y elimina casi todos los errores de tipo en ejecución. Cuanto antes se detecta, más barato.
- **Manejo de excepciones:** interceptar errores en ejecución, corregir y continuar (Ada, C++, Java, C#).
- **Aliasing:** dos o más nombres para la misma celda de memoria; se considera **peligroso** (un cambio por un nombre sorprende al otro).
- **Legibilidad y escribibilidad:** lo fácil de escribir tiende a ser correcto; lo difícil de leer es difícil de modificar sin errores.

## ➕ Costo
Formación de programadores, escritura, compilación, ejecución, implementación (licencias), fiabilidad deficiente (costo de fallos) y **mantenimiento** (el mayor a largo plazo).

## ➕ Tabla resumen

| Característica | Legibilidad | Escribibilidad | Fiabilidad |
|---|:-:|:-:|:-:|
| Simplicidad | ✔ | ✔ | ✔ |
| Ortogonalidad | ✔ | ✔ | ✔ |
| Tipos de datos | ✔ | ✔ | ✔ |
| Diseño sintáctico | ✔ | ✔ | ✔ |
| Expresividad | | ✔ | ✔ |
| Comprobación de tipos | | | ✔ |
| Manejo de excepciones | | | ✔ |
| Aliasing restringido | | | ✔ |

> [!warning] Corrección
> El apunte escribe `Count + 1 = 1` entre las formas de incrementar; la forma correcta es `count += 1`.

## Fuentes originales

- [[Humano/Materias/Estructura y Semantica/CAP1. Introducción]]

## Retroalimentación

Crea un comentario con `./estudiar.sh comentar`. Los comentarios se conservan fuera de esta nota para no perderlos al regenerar.
