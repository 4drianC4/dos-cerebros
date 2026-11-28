---
origen: ia
estado: pendiente_revision_humana
perfil: estudio
materia: estructura-1-2025
tipo: soluciones
ejecucion: 20261126T134048-0b37722f
fuentes: ["Humano/Materias/Estructura y Semantica/CAP1. Introducción.md"]
tags: [dos-cerebros, ia, soluciones, estructura-1-2025]
---
# Estructura y Semántica 1/2025 · 02 Criterios de evaluación de lenguajes · Soluciones

> [!warning] Propuesta de IA
> Pendiente de revisión humana. No sustituye las fuentes ni acredita dominio.

[[Humano/Estudio/estructura-1-2025/Estructura 1-2025 - Mapa de estudio|Mapa de estudio]] · [[Humano/Estudio/estructura-1-2025/Apuntes/Estructura 1-2025 - 02 Criterios de evaluación de lenguajes|Apunte]] · [[Humano/Estudio/estructura-1-2025/Observaciones/Estructura 1-2025 - 02 Criterios de evaluación de lenguajes - Observaciones|Observaciones]] · [[Humano/Estudio/estructura-1-2025/Practicas/Estructura 1-2025 - 02 Criterios de evaluación de lenguajes - Práctica|Práctica]]

### Solución P1

| Característica | Legibilidad | Escribibilidad | Fiabilidad |
|---|---|---|---|
| Simplicidad | ✔ | ✔ | ✔ |
| Ortogonalidad | ✔ | ✔ | ✔ |
| Tipos de datos | ✔ | ✔ | ✔ |
| Diseño de sintaxis | ✔ | ✔ | ✔ |
| Abstracción | | ✔ | ✔ |
| Expresividad | | ✔ | ✔ |
| Verificación de tipos | | | ✔ |
| Excepciones | | | ✔ |
| Aliasing | | | ✔ |

### Solución P2
a) Fiabilidad (y legibilidad): una asignación en lugar de una comparación pasa desapercibida.
b) Fiabilidad: se evitan accesos inválidos a memoria; a cambio se pierde algo de expresividad.
c) Legibilidad (simplicidad): `x++`, `++x`, `x += 1`, `x = x + 1` obligan a conocer todas.
d) Legibilidad: la estructura visible coincide con la estructura real del programa.

### Solución P3
Un arreglo no puede devolverse desde una función, pero un `struct` que contiene un arreglo sí. La regla «las funciones devuelven valores» no se aplica igual a todos los tipos.

### Solución P4
Python: más legible y escribible (bibliotecas como pandas), fiable en tipos en tiempo de ejecución, bajo costo de formación y escritura; más lento al ejecutar. C: más rápido, pero menos escribible y con riesgos de memoria. Para un semestre de análisis de datos se recomienda **Python**: el costo dominante es el tiempo de desarrollo, no el de ejecución.

## Fuentes originales

- [[Humano/Materias/Estructura y Semantica/CAP1. Introducción]]

## Retroalimentación

Crea un comentario con `./estudiar.sh comentar`. Los comentarios se conservan fuera de esta nota para no perderlos al regenerar.
