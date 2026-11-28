---
origen: ia
estado: pendiente_revision_humana
perfil: estudio
materia: estructura-1-2025
tipo: observaciones
ejecucion: 20261126T134048-0b37722f
fuentes: ["Humano/Materias/Estructura y Semantica/CAP1. Introducción.md", "Humano/Materias/Estructura y Semantica/Estructura y semantica 12025.md", "Humano/Materias/Estructura y Semantica/Presentación.md"]
tags: [dos-cerebros, ia, observaciones, estructura-1-2025]
---
# Estructura y Semántica 1/2025 · 01 Lenguajes, traductores y paradigmas · Observaciones

> [!warning] Propuesta de IA
> Pendiente de revisión humana. No sustituye las fuentes ni acredita dominio.

[[Humano/Estudio/estructura-1-2025/Estructura 1-2025 - Mapa de estudio|Mapa de estudio]] · [[Humano/Estudio/estructura-1-2025/Apuntes/Estructura 1-2025 - 01 Lenguajes, traductores y paradigmas|Apunte]] · [[Humano/Estudio/estructura-1-2025/Practicas/Estructura 1-2025 - 01 Lenguajes, traductores y paradigmas - Práctica|Práctica]] · [[Humano/Estudio/estructura-1-2025/Soluciones/Estructura 1-2025 - 01 Lenguajes, traductores y paradigmas - Soluciones|Soluciones]]

## Ideas clave
- Un lenguaje de programación es una notación para describir **computaciones** que entienden tanto las personas como las máquinas. Se estudia en dos ejes: **estructura (sintaxis)** y **semántica**.
- Fases de un compilador: análisis léxico → sintáctico → semántico → código intermedio → optimización → generación de código.
- **Compilador**, **intérprete** e **implementación híbrida** son formas de implementar un lenguaje, no propiedades del lenguaje.
- Paradigmas: imperativo, orientado a objetos, funcional, lógico. Estudiar conceptos ayuda a elegir lenguajes, aprender otros nuevos y usar mejor el propio.

## Confusiones y errores frecuentes
- Llamar «lenguaje compilado» a C como si no pudiera interpretarse.
- Confundir errores **léxicos** (símbolo inválido), **sintácticos** (estructura mal formada) y **semánticos** (tipos incompatibles, variable no declarada).
- Tomar la organización del curso (fechas, ponderaciones) como contenido: es histórica.

## Lo que el original deja flojo
La nota de clase introduce traductores y paradigmas sin las fases del compilador; la práctica las añade porque son la base del resto del curso.

## Conexiones
- Tema 02: los criterios de evaluación comparan lenguajes de distintos paradigmas.
- Estructura 2-2025, tema 01: la continuación de este tema.

## Autoevaluación rápida
1. ¿En qué fase se detecta `int x = "hola";`?
2. ¿Qué hace el analizador léxico?
3. ¿Qué paradigma usa hechos y reglas?

## Fuentes originales

- [[Humano/Materias/Estructura y Semantica/CAP1. Introducción]]
- [[Humano/Materias/Estructura y Semantica/Estructura y semantica 12025]]
- [[Humano/Materias/Estructura y Semantica/Presentación]]

## Retroalimentación

Crea un comentario con `./estudiar.sh comentar`. Los comentarios se conservan fuera de esta nota para no perderlos al regenerar.
