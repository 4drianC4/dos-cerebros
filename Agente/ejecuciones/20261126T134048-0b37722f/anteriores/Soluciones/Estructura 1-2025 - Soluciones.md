---
origen: ia
estado: pendiente_revision_humana
perfil: estudio
materia: estructura-1-2025
tipo: soluciones
ejecucion: 20261126T095407-569e300c
fuentes: ["Humano/Materias/Estructura y Semantica/Apuntes de clases.md", "Humano/Materias/Estructura y Semantica/CAP1. Introducción.md", "Humano/Materias/Estructura y Semantica/CAP2. TEORÍA DE VALORES Y TIPOS.md", "Humano/Materias/Estructura y Semantica/CAP3..md", "Humano/Materias/Estructura y Semantica/Estructura y semantica 12025.md", "Humano/Materias/Estructura y Semantica/Presentación.md"]
tags: [dos-cerebros, ia, soluciones, estructura-1-2025]
---
# Estructura y Semántica 1/2025: soluciones

> [!warning] Propuesta de IA
> Pendiente de revisión humana. No sustituye las fuentes ni acredita dominio.

[[Humano/Estudio/estructura-1-2025/Estructura 1-2025 - Mapa de estudio|Mapa de estudio]] · [[Humano/Estudio/estructura-1-2025/Observaciones/Estructura 1-2025 - Observaciones|Observaciones]] · [[Humano/Estudio/estructura-1-2025/Practicas/Estructura 1-2025 - Práctica|Práctica]] · [[Humano/Estudio/estructura-1-2025/Simulacros/Estructura 1-2025 - Simulacro|Simulacro]]

### Solución P1
Estructura: sintaxis y forma. Semántica: significado y comportamiento al ejecutar.

### Solución P2
Compilador traduce todo en bloque y produce código ejecutable; intérprete traduce y ejecuta sentencia por sentencia.

### Solución P3
(a) lógico; (b) funcional; (c) imperativo; (d) orientado a objetos (multiparadigma en versiones modernas).

### Solución P4
Pocas primitivas combinables sin excepciones. En C, struct puede devolverse desde una función pero un arreglo no: excepción, falta de ortogonalidad.

### Solución P5
Dos nombres modifican la misma memoria; un cambio por un nombre sorprende al otro. Ej.: dos punteros a la misma variable en C.

### Solución P6
× = 2·3 = 6; + = 2+3 = 5; Dia → Bool = 2³ = 8.

### Solución P7
Cuando evaluar la expresión además modifica el estado (p. ej., `a++`).

### Solución P8
Estático: enlaces según el texto del programa, errores detectables en compilación. Dinámico: según la secuencia de llamadas en ejecución.

### Solución S1
Legibilidad: leer y entender; escribibilidad: crear programas; fiabilidad: cumplir especificación. Las dos primeras influyen en la tercera: lo fácil de escribir y leer tiende a ser correcto.

### Solución S2
Multiplicidad: `count++`, `++count`, `count += 1`, `count = count + 1`. Sobrecarga: `+` para sumar números y concatenar cadenas.

### Solución S3
(a) `Entero × Cadena × Real`; (b) `Entero + Real`; (c) `{0..9} → Bool`, cardinalidad 2¹⁰ = 1024.

### Solución S4
Valor que puede evaluarse, almacenarse, pasarse y devolverse (definición usual; contrastar con la nota de clase). Ej.: funciones en Haskell o JavaScript.

### Solución S5
Definiciones, de variables y tipos, colaterales, secuenciales, recursivas. Colateral: las declaraciones son independientes; secuencial: una puede usar los enlaces de la anterior.

**Rúbrica:** definición 40 %, ejemplo 40 %, precisión formal 20 %.

## Fuentes originales

- [[Humano/Materias/Estructura y Semantica/Apuntes de clases]]
- [[Humano/Materias/Estructura y Semantica/CAP1. Introducción]]
- [[Humano/Materias/Estructura y Semantica/CAP2. TEORÍA DE VALORES Y TIPOS]]
- [[Humano/Materias/Estructura y Semantica/CAP3.]]
- [[Humano/Materias/Estructura y Semantica/Estructura y semantica 12025]]
- [[Humano/Materias/Estructura y Semantica/Presentación]]

## Retroalimentación

Crea un comentario con `./estudiar.sh comentar`. Los comentarios se conservan fuera de esta nota para no perderlos al regenerar.
