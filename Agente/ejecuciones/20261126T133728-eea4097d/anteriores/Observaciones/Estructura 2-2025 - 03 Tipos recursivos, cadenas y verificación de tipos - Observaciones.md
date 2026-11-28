---
origen: ia
estado: pendiente_revision_humana
perfil: estudio
materia: estructura
tipo: observaciones
ejecucion: 20261126T133640-714b85b8
fuentes: ["Humano/Materias/EstructuraYSemantica22025/cap2/Cap 2. Teoría de valores y tipos.md", "Humano/Materias/EstructuraYSemantica22025/cap2/TiposRecursivos.excalidraw.md", "Humano/Materias/EstructuraYSemantica22025/cap2/Ejemplo cadena.excalidraw.md", "Humano/Materias/EstructuraYSemantica22025/cap2/VerificacionDeTipos.excalidraw.md", "Humano/Materias/EstructuraYSemantica22025/cap2/cap2_Tipos.pdf"]
tags: [dos-cerebros, ia, observaciones, estructura]
---
# Estructura y Semántica 2/2025 · 03 Tipos recursivos, cadenas y verificación de tipos · Observaciones

> [!warning] Propuesta de IA
> Pendiente de revisión humana. No sustituye las fuentes ni acredita dominio.

[[Humano/Estudio/estructura/Estructura 2-2025 - Mapa de estudio|Mapa de estudio]] · [[Humano/Estudio/estructura/Apuntes/Estructura 2-2025 - 03 Tipos recursivos, cadenas y verificación de tipos|Apunte]] · [[Humano/Estudio/estructura/Practicas/Estructura 2-2025 - 03 Tipos recursivos, cadenas y verificación de tipos - Práctica|Práctica]] · [[Humano/Estudio/estructura/Soluciones/Estructura 2-2025 - 03 Tipos recursivos, cadenas y verificación de tipos - Soluciones|Soluciones]]

## Ideas clave
- Un **tipo recursivo** se define en términos de sí mismo: `Lista = Unit + (T × Lista)`. Su cardinalidad es infinita aunque `T` sea finito.
- Cadenas: pueden ser primitivas, arreglos de caracteres o listas; la decisión afecta a la longitud (fija o variable) y a las operaciones.
- **Arreglo:** acceso por índice en O(1), tamaño fijo. **Lista:** crecimiento dinámico, acceso secuencial.
- **Verificación de tipos estática** (antes de ejecutar) frente a **dinámica** (durante la ejecución). **Tipado fuerte:** no permite operaciones con tipos incompatibles sin conversión explícita.
- Equivalencia de tipos **estructural** (misma forma) frente a **nominal** (mismo nombre).

## Confusiones y errores frecuentes
- Confundir estático/dinámico (cuándo se verifica) con fuerte/débil (cuánto se permite mezclar).
- Pensar que tipado dinámico equivale a «sin tipos»: en Python los valores tienen tipo; las variables no.
- Creer que dos `struct` con los mismos campos son el mismo tipo en C (C usa equivalencia nominal para estructuras).

## Lo que el original deja flojo
El material menciona la verificación de tipos sin ejemplos de error; el apunte añadió uno. Faltan ejercicios de equivalencia estructural y nominal.

## Conexiones
- Tema 02: los recursivos se construyen con suma y producto.
- Tema 10: las listas son el tipo recursivo central de la programación funcional.

## Autoevaluación rápida
1. Escribe la ecuación del tipo «árbol binario de enteros».
2. ¿Python es estático o dinámico? ¿Fuerte o débil?
3. ¿Qué es la equivalencia nominal?

## Fuentes originales

- [[Humano/Materias/EstructuraYSemantica22025/cap2/Cap 2. Teoría de valores y tipos]]
- [[Humano/Materias/EstructuraYSemantica22025/cap2/TiposRecursivos.excalidraw]]
- [[Humano/Materias/EstructuraYSemantica22025/cap2/Ejemplo cadena.excalidraw]]
- [[Humano/Materias/EstructuraYSemantica22025/cap2/VerificacionDeTipos.excalidraw]]
- [[Humano/Materias/EstructuraYSemantica22025/cap2/cap2_Tipos.pdf]]

## Retroalimentación

Crea un comentario con `./estudiar.sh comentar`. Los comentarios se conservan fuera de esta nota para no perderlos al regenerar.
