---
origen: ia
estado: pendiente_revision_humana
perfil: estudio
materia: estructura-1-2025
tipo: apunte
ejecucion: 20261126T134048-0b37722f
fuentes: ["Humano/Materias/Estructura y Semantica/CAP1. Introducción.md", "Humano/Materias/Estructura y Semantica/Estructura y semantica 12025.md", "Humano/Materias/Estructura y Semantica/Presentación.md"]
tags: [dos-cerebros, ia, apunte, estructura-1-2025]
---
# Estructura y Semántica 1/2025 · 01 Lenguajes, traductores y paradigmas

> [!info] Apunte mejorado por IA
> Reescrito y ampliado a partir de tus apuntes originales (lista al final). Las secciones con ➕ añaden conocimiento que no estaba en clase. Pendiente de revisión humana.

[[Humano/Estudio/estructura-1-2025/Estructura 1-2025 - Mapa de estudio|Mapa de estudio]] · [[Humano/Estudio/estructura-1-2025/Observaciones/Estructura 1-2025 - 01 Lenguajes, traductores y paradigmas - Observaciones|Observaciones]] · [[Humano/Estudio/estructura-1-2025/Practicas/Estructura 1-2025 - 01 Lenguajes, traductores y paradigmas - Práctica|Práctica]] · [[Humano/Estudio/estructura-1-2025/Soluciones/Estructura 1-2025 - 01 Lenguajes, traductores y paradigmas - Soluciones|Soluciones]]

> [!tip] Esta gestión comparte temario con Estructura 2/2025. Para más profundidad: [[Humano/Estudio/estructura/Apuntes/Estructura 2-2025 - 01 Lenguajes, traductores y paradigmas|Estructura 2-2025 · 01]].

## Estructura y semántica
- **Estructura (sintaxis):** la forma, la «ortografía» del lenguaje: qué secuencias de símbolos son programas válidos.
- **Semántica:** el **significado**: cómo se comporta el programa al ejecutarse.
➕ Ejemplo: `x = x + 1` es sintácticamente válido en C y en Python; su semántica (incrementar x) coincide. `x =+ 1` también es válido en C, pero significa `x = (+1)`: misma forma parecida, otro significado.

## Lenguaje de programación
Notaciones para describir instrucciones **legibles para la computadora y para otros profesionales**.

## Código y traductores
- **Código fuente:** texto en alto nivel escrito por el programador.
- **Código objeto:** binario o código máquina obtenido al traducir el fuente.
- **Código ejecutable:** lo que la máquina ejecuta (tras enlazar).
- **Compilador:** traduce el programa **en bloque** a lenguaje máquina; queda listo para ejecutar.
- **Intérprete:** traduce y ejecuta **sentencia por sentencia**.
➕ **Ejemplos:** C y Rust (compilados), Python y Ruby (interpretados), Java y C# (compilan a bytecode que ejecuta una máquina virtual con JIT).

**Entorno de programación:** editor, enlazador, compilador, depurador (integrados en un IDE).

## Por qué estudiar conceptos de lenguajes
Elegir el lenguaje adecuado; aprender nuevos lenguajes más fácilmente; expresar mejor las ideas (el lenguaje condiciona cómo pensamos); diseñar lenguajes; entender los lenguajes del futuro; validar ideas nuevas que dan origen a lenguajes nuevos.

## Paradigmas

| Paradigma | Idea | Palabras clave |
|---|---|---|
| **Imperativo** | secuencia de comandos que cambian el estado | memoria, proceso secuencial |
| **Orientado a objetos** | objetos que encapsulan estado y operaciones y se envían mensajes | abstracción, encapsulación, polimorfismo, herencia, reutilización |
| **Funcional** | evaluar funciones matemáticas sin cambiar datos | cálculo lambda, recursividad, polimorfismo |
| **Lógico** | reglas lógicas y un motor de inferencia que responde consultas | aserciones, cláusulas de Horn, Prolog |
| **Multiparadigma** | combina varios | Python, Kotlin, Scala |

➕ El mismo problema en dos paradigmas, factorial:
```c
int fact(int n) { int r = 1; for (int i = 2; i <= n; i++) r *= i; return r; }   // imperativo
```
```haskell
fact 0 = 1
fact n = n * fact (n - 1)                                                       -- funcional
```

## Organización del curso (histórico)
Paradigmas: imperativo, POO, funcional y lógico. Primer parcial hasta el capítulo 5; segundo parcial hasta programación lógica.

## Fuentes originales

- [[Humano/Materias/Estructura y Semantica/CAP1. Introducción]]
- [[Humano/Materias/Estructura y Semantica/Estructura y semantica 12025]]
- [[Humano/Materias/Estructura y Semantica/Presentación]]

## Retroalimentación

Crea un comentario con `./estudiar.sh comentar`. Los comentarios se conservan fuera de esta nota para no perderlos al regenerar.
