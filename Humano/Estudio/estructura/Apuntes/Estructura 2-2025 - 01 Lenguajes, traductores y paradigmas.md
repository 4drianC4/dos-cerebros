---
origen: ia
estado: pendiente_revision_humana
perfil: estudio
materia: estructura
tipo: apunte
ejecucion: 20261126T133728-eea4097d
fuentes: ["Humano/Materias/EstructuraYSemantica22025/cap1/Cap 1. Teoría de valores y tipos.md", "Humano/Materias/EstructuraYSemantica22025/cap1/Cap1_Introduccion.pdf", "Humano/Materias/EstructuraYSemantica22025/cap1/TiposDeClasificacion.canvas", "Humano/Materias/EstructuraYSemantica22025/cap6/paradigmasLP.excalidraw.md", "Humano/Materias/EstructuraYSemantica22025/cap7/LenguajesDeProgramacion.excalidraw.md"]
tags: [dos-cerebros, ia, apunte, estructura]
---
# Estructura y Semántica 2/2025 · 01 Lenguajes, traductores y paradigmas

> [!info] Apunte mejorado por IA
> Reescrito y ampliado a partir de tus apuntes originales (lista al final). Las secciones con ➕ añaden conocimiento que no estaba en clase. Pendiente de revisión humana.

[[Humano/Estudio/estructura/Estructura 2-2025 - Mapa de estudio|Mapa de estudio]] · [[Humano/Estudio/estructura/Observaciones/Estructura 2-2025 - 01 Lenguajes, traductores y paradigmas - Observaciones|Observaciones]] · [[Humano/Estudio/estructura/Practicas/Estructura 2-2025 - 01 Lenguajes, traductores y paradigmas - Práctica|Práctica]] · [[Humano/Estudio/estructura/Soluciones/Estructura 2-2025 - 01 Lenguajes, traductores y paradigmas - Soluciones|Soluciones]]

## Estructura y semántica
- **Estructura (sintaxis):** la forma de los programas, qué frases son válidas.
- **Semántica:** el significado, cómo se comporta el programa al ejecutarse.

## Lenguaje de programación
Conjunto de notaciones para describir instrucciones de forma legible **para la computadora y para otras personas**.

## Traductores

| Concepto | Qué es |
|---|---|
| Código fuente | texto en lenguaje de alto nivel escrito por el programador |
| Código objeto | resultado binario o de máquina de traducir el fuente (aún sin enlazar) |
| Código ejecutable | código final, enlazado, que la máquina ejecuta |

- **Compilador:** traduce **todo** el programa antes de ejecutarlo; detecta muchos errores antes de correr y produce código rápido (C, Rust, Go).
- **Intérprete:** traduce y ejecuta **sentencia por sentencia** (Python, Ruby clásicos, Bash). Más flexible, generalmente más lento.
- **Transpilador:** traduce de un lenguaje de alto nivel a **otro de alto nivel** (TypeScript → JavaScript, Babel de JS moderno a JS antiguo).
- ➕ **Enfoques mixtos:** Java compila a *bytecode* que ejecuta la JVM con compilación JIT; C# usa .NET CLR.

**Entorno de programación:** editor, compilador, enlazador, depurador… (un IDE los integra).

## Por qué estudiar conceptos de lenguajes
1. Elegir el lenguaje adecuado para cada problema.
2. Aprender lenguajes nuevos más rápido (los conceptos se repiten).
3. Expresar mejor las ideas: el lenguaje que conocemos limita cómo pensamos las soluciones.
4. Comunicarse con precisión con otros profesionales.
5. Entender el diseño (sintaxis y semántica) y poder diseñar lenguajes.
6. Mantenerse actualizado: los conceptos sobreviven a las tecnologías.

## Paradigmas

| Paradigma | Idea | Conceptos | Lenguajes |
|---|---|---|---|
| Imperativo | secuencia de comandos que **cambian el estado** | variables, asignación, ciclos | C, Pascal |
| Orientado a objetos | objetos que encapsulan estado y operaciones y se comunican por **mensajes** | clases, herencia, polimorfismo, encapsulación | Java, C#, Smalltalk |
| Funcional | computar es **evaluar funciones** matemáticas, sin cambiar datos | funciones de primera clase, recursión, cálculo λ | Haskell, ML, Scheme |
| Lógico | describir **hechos y reglas**; un motor de inferencia responde consultas | cláusulas de Horn, unificación | Prolog, Datalog |
| Multiparadigma | combina varios | | Kotlin (POO + funcional), Python, Scala, Ruby |

➕ Los paradigmas imperativo y OO son **imperativos** (dicen *cómo*); funcional y lógico son **declarativos** (dicen *qué*).

## ➕ Otras formas de clasificar lenguajes
- Por nivel: bajo (ensamblador) / alto.
- Por generación: 1GL (máquina) … 4GL (SQL) … 5GL (lógicos).
- Por tipado: estático/dinámico; fuerte/débil.
- Por ejecución: compilados / interpretados / híbridos.
- Por propósito: general / dominio específico (SQL, HTML, LaTeX). También no-code, low-code y code (pregunta de examen): no-code y low-code aceleran el desarrollo para casos estándar pero limitan la personalización y generan dependencia de la plataforma.

## La crítica de Dijkstra (charla de clase)
Dijkstra criticó enseñar con lenguajes muy básicos (BASIC, con `GOTO`): crean hábitos que dificultan entender estructuras, reutilización y optimización. Defendió la **programación estructurada**.

## Fuentes originales

- [[Humano/Materias/EstructuraYSemantica22025/cap1/Cap 1. Teoría de valores y tipos]]
- [[Humano/Materias/EstructuraYSemantica22025/cap1/Cap1_Introduccion.pdf]]
- [[Humano/Materias/EstructuraYSemantica22025/cap1/TiposDeClasificacion.canvas]]
- [[Humano/Materias/EstructuraYSemantica22025/cap6/paradigmasLP.excalidraw]]
- [[Humano/Materias/EstructuraYSemantica22025/cap7/LenguajesDeProgramacion.excalidraw]]

## Retroalimentación

Crea un comentario con `./estudiar.sh comentar`. Los comentarios se conservan fuera de esta nota para no perderlos al regenerar.
