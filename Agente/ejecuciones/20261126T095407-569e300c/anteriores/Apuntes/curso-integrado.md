---
origen: ia
estado: pendiente_revision_humana
perfil: estudio
materia: estructura-1-2025
tipo: apunte
ejecucion: 20261120T181713-477f1676
fuentes: ["Humano/Materias/Estructura y Semantica/Apuntes de clases.md", "Humano/Materias/Estructura y Semantica/CAP1. Introducción.md", "Humano/Materias/Estructura y Semantica/CAP2. TEORÍA DE VALORES Y TIPOS.md", "Humano/Materias/Estructura y Semantica/CAP3..md", "Humano/Materias/Estructura y Semantica/Estructura y semantica 12025.md", "Humano/Materias/Estructura y Semantica/Presentación.md"]
tags: [dos-cerebros, ia, apunte]
---
# Estructura y Semántica 1/2025: apunte integrado

> [!warning] Propuesta de IA
> Pendiente de revisión humana. No sustituye las fuentes ni acredita dominio.

[[Humano/Estudio/estructura-1-2025/00 - Mapa de estudio|Mapa de estudio]]

[[Humano/Estudio/estructura-1-2025/Observaciones/curso-integrado|Observaciones]] · [[Humano/Estudio/estructura-1-2025/Practicas/curso-integrado|Practicas]] · [[Humano/Estudio/estructura-1-2025/Simulacros/curso-integrado|Simulacros]] · [[Humano/Estudio/estructura-1-2025/Soluciones/curso-integrado|Soluciones]]

## Alcance y procedencia
Seis notas: [[Humano/Materias/Estructura y Semantica/Presentación]], [[Humano/Materias/Estructura y Semantica/Estructura y semantica 12025]], [[Humano/Materias/Estructura y Semantica/CAP1. Introducción]], [[Humano/Materias/Estructura y Semantica/CAP2. TEORÍA DE VALORES Y TIPOS]], [[Humano/Materias/Estructura y Semantica/CAP3.]] y [[Humano/Materias/Estructura y Semantica/Apuntes de clases]]. Ocho capturas y fotografías sin transcribir (criterios de evaluación, tuplas, mapeos, precedencia aritmética). Se omiten correo y código de aula. Esta gestión complementa [[Humano/Estudio/estructura/00 - Mapa de estudio|Estructura y Semántica 2/2025]], que tiene material más completo.

## 1. Estructura y semántica
**Estructura:** sintaxis, ortografía del lenguaje. **Semántica:** significado; cómo se comporta el programa al ejecutarse. [[Humano/Materias/Estructura y Semantica/Estructura y semantica 12025#Palabras clave]]

## 2. Lenguajes, traductores y entornos
- **Lenguaje de programación:** notaciones para describir instrucciones legibles para la computadora y para otros profesionales.
- **Código fuente** (texto en alto nivel), **código objeto** (binario/máquina obtenido al traducir), **código ejecutable** (lo que la máquina ejecuta).
- **Compilador:** traduce el programa completo (en bloque) a lenguaje máquina; queda listo para ejecutar. **Intérprete:** traduce y ejecuta sentencia por sentencia.
- **Entorno de programación:** colección de herramientas (editor, enlazador, compilador…).
- **Por qué estudiar conceptos de lenguajes:** elegir el lenguaje adecuado, aprender nuevos lenguajes, ampliar la capacidad de expresar ideas, diseñar lenguajes, comprender lenguajes futuros, resolver problemas específicos. [[Humano/Materias/Estructura y Semantica/CAP1. Introducción]]

## 3. Paradigmas
| Paradigma | Idea (fuente) | Conceptos clave |
|---|---|---|
| Imperativo | Secuencia de comandos que cambian el estado | Memoria, proceso secuencial |
| Orientado a objetos | Estado y operaciones encapsulados en objetos que se comunican por mensajes; reutilización | Abstracción, encapsulación, polimorfismo, herencia |
| Funcional | Evaluar funciones matemáticas; evita declarar y cambiar datos | Cálculo lambda, recursividad, polimorfismo |
| Lógico | Reglas lógicas para responder consultas | Aserciones, cláusulas de Horn, Prolog, motor de inferencia |
| Multiparadigma | Combina varios | — |

[[Humano/Materias/Estructura y Semantica/CAP1. Introducción#Paradigmas de lenguajes de programación]] [[Humano/Materias/Estructura y Semantica/Estructura y semantica 12025#Paradigmas de programación]]

## 4. Criterios de evaluación de lenguajes
**Legibilidad:** facilidad para leer y entender; desde los 70, con el ciclo de vida del software, se pasó de orientación a la máquina a orientación al ser humano, porque el mantenimiento depende de la legibilidad.
- **Simplicidad:** muchas construcciones dificultan el aprendizaje; la **multiplicidad** de formas para una operación complica (en Java: `count = count + 1`, `count += 1`, `count++`, `++count`; la fuente escribe «Count + 1 = 1», errata). **Sobrecarga de operadores** (`+` para números y otros tipos) puede reducir legibilidad.
- **Ortogonalidad:** pocas primitivas combinables de pocas maneras para construir estructuras de control y datos; su falta produce excepciones. Ejemplo C: los registros (struct) pueden devolverse desde funciones pero las matrices no.
- **Tipos de datos:** `timeout = true` es más legible que `timeout = 1`.
- **Diseño sintáctico:** forma y significado de los elementos.

**Escribibilidad:** facilidad para crear programas en un dominio; simplicidad y ortogonalidad; **expresividad** (p. ej., `for` en Java frente a `while`).

**Fiabilidad:** funcionar según especificación en todas las condiciones. Factores: **comprobación de tipos** (Java comprueba casi todo en compilación), **manejo de excepciones** (Ada, C++, Java, C#), **aliasing** (dos nombres para la misma celda; peligroso), legibilidad y escribibilidad. [[Humano/Materias/Estructura y Semantica/CAP1. Introducción#Criterios de evaluación de un lenguaje]]

**Propuesta de IA pendiente de contrastar:** el cuarto criterio clásico (Sebesta) es el **costo** (formación, escritura, compilación, ejecución, mantenimiento); probablemente aparece en la captura no transcrita.

## 5. Valores y tipos
- **Tipo:** conjunto de valores, p. ej. `{true, false}`, `{0,1,2,3,4}`, `{'a','b','c'}`.
- **Valor:** cantidad que puede evaluarse, almacenarse, formar parte de una estructura o pasarse como parámetro.
- **Primitivos:** no compuestos ni derivables (int/bool/char en Java y C#; Integer/Boolean/Character en Ada; en SNOBOL las cadenas son primitivas).
- **Compuestos — producto cartesiano (×):** registros/estructuras. `empleado = Entero × Cadena × Real`. **Tuplas homogéneas:** `Sⁿ = S × … × S` con cardinalidad `#(Sⁿ) = (#S)ⁿ`. Tupla cero: `S⁰` con un único valor (propuesta de IA: `()`/unit). [[Humano/Materias/Estructura y Semantica/CAP2. TEORÍA DE VALORES Y TIPOS]]
- **Unión disyunta (+):** uniones de C++, registros variantes de Ada, constructores en ML; `EntOReal = Entero + Real`; cardinalidad `#(S+T) = #S + #T` (propuesta de IA).
- **Mapeo (→):** funciones o arreglos; transforma valores de un tipo en otro. Ej.: `par: Entero → ValorVerdad`. Cardinalidad `#(S→T) = (#T)^(#S)`. [[Humano/Materias/Estructura y Semantica/CAP3.]]
- **Politipo:** familia de tipos representada con letras griegas (polimorfismo).

**Observación sobre «valores de primera clase»:** la fuente dice que «no pueden ser salida». **Propuesta de IA pendiente de contrastar:** un valor de primera clase puede evaluarse, almacenarse, pasarse como argumento **y devolverse como resultado**; la afirmación de la nota parece invertida.

## 6. Ámbito, declaraciones y expresiones
- **Ámbito estático:** errores detectables en compilación. **Dinámico:** no se sabe qué método afecta; Smalltalk asocia tipado dinámico con ámbito dinámico (afirmación de la fuente). [[Humano/Materias/Estructura y Semantica/Apuntes de clases#28/08]]
- **Declaraciones** producen enlaces: definiciones (constantes, funciones), de variables y tipos, **colaterales**, **secuenciales** (una usa enlaces de la anterior) y **recursivas**. D = declaración, C = comando.
- **Expresión:** frase evaluada para producir un valor; importan orden de evaluación, asociatividad y precedencia (la fuente dice «presidencia», errata). Las fotos de operaciones aritméticas y evaluación de derecha a izquierda no están transcritas. [[Humano/Materias/Estructura y Semantica/Apuntes de clases#Expresiones]]
- **Efectos colaterales:** una expresión que además de producir un valor modifica el estado (ej. `{int a; a++}`); **computación efectivamente no determinística** cuando el orden de evaluación de componentes colaterales no está fijado. [[Humano/Materias/Estructura y Semantica/CAP3.]]

## 7. Organización (histórico)
Paradigmas del curso: imperativo, POO, funcional y lógico. Primer parcial hasta el capítulo 5; segundo parcial hasta programación lógica. [[Humano/Materias/Estructura y Semantica/Presentación]]

## Información que falta
Capturas de criterios, tuplas cero, mapeos y precedencia; las respuestas de la «Tarea» del CAP3 (claves 1a–4) carecen de enunciados.

## Fuentes registradas

- [[Humano/Materias/Estructura y Semantica/Apuntes de clases]]
- [[Humano/Materias/Estructura y Semantica/CAP1. Introducción]]
- [[Humano/Materias/Estructura y Semantica/CAP2. TEORÍA DE VALORES Y TIPOS]]
- [[Humano/Materias/Estructura y Semantica/CAP3.]]
- [[Humano/Materias/Estructura y Semantica/Estructura y semantica 12025]]
- [[Humano/Materias/Estructura y Semantica/Presentación]]

## Retroalimentación

Crea un comentario con el script `comentar`. Los comentarios se conservan fuera de esta nota para no perderlos al regenerar.
