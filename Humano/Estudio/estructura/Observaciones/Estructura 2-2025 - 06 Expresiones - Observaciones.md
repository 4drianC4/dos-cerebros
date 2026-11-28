---
origen: ia
estado: pendiente_revision_humana
perfil: estudio
materia: estructura
tipo: observaciones
ejecucion: 20261126T133728-eea4097d
fuentes: ["Humano/Materias/EstructuraYSemantica22025/cap4/cap4. Expresiones y sentencias de asignación - Expresiones y comandos.md", "Humano/Materias/EstructuraYSemantica22025/cap4/cap4_Expresiones_Asignaciones.pdf", "Humano/Materias/EstructuraYSemantica22025/cap4/expresiones.excalidraw.md", "Humano/Materias/EstructuraYSemantica22025/cap4/ExpresionComando.excalidraw.md"]
tags: [dos-cerebros, ia, observaciones, estructura]
---
# Estructura y Semántica 2/2025 · 06 Expresiones · Observaciones

> [!warning] Propuesta de IA
> Pendiente de revisión humana. No sustituye las fuentes ni acredita dominio.

[[Humano/Estudio/estructura/Estructura 2-2025 - Mapa de estudio|Mapa de estudio]] · [[Humano/Estudio/estructura/Apuntes/Estructura 2-2025 - 06 Expresiones|Apunte]] · [[Humano/Estudio/estructura/Practicas/Estructura 2-2025 - 06 Expresiones - Práctica|Práctica]] · [[Humano/Estudio/estructura/Soluciones/Estructura 2-2025 - 06 Expresiones - Soluciones|Soluciones]]

## Ideas clave
- Una **expresión** se evalúa para producir un valor. Tipos: literales, agregados (construcción de registros o arreglos), llamadas a funciones, condicionales e iterativas, accesos a constantes y variables.
- Cuestiones de diseño: **precedencia**, **asociatividad**, **orden de evaluación de los operandos**, sobrecarga y conversiones.
- **Cortocircuito:** `&&` y `||` no evalúan el segundo operando si el primero decide el resultado.
- Una **expresión comando** (`x++`, `a = b`) produce un valor y además cambia el estado.

## Confusiones y errores frecuentes
- Suponer un orden de evaluación de los operandos cuando el lenguaje no lo especifica (en C, `f() + g()` no tiene orden garantizado).
- Olvidar el cortocircuito y escribir `p != NULL & p->x > 0` con `&` (evalúa ambos).
- Confundir la asociatividad de `-` (izquierda) con la de `^` o `=` (derecha en muchos lenguajes).

## Lo que el original deja flojo
El material enumera los tipos de expresión; faltan ejercicios de evaluación con efectos colaterales y cortocircuito.

## Conexiones
- Tema 07: las expresiones comando mezclan valor y efecto.
- Tema 09: orden de evaluación y efectos colaterales en llamadas.
- Autómatas, temas 04 y 08: precedencia en la gramática y en el analizador.

## Autoevaluación rápida
1. ¿Qué es el cortocircuito?
2. ¿Cómo asocia `a - b - c`?
3. ¿Por qué `x = x++ + 1` es problemático en C?

## Fuentes originales

- [[Humano/Materias/EstructuraYSemantica22025/cap4/cap4. Expresiones y sentencias de asignación - Expresiones y comandos]]
- [[Humano/Materias/EstructuraYSemantica22025/cap4/cap4_Expresiones_Asignaciones.pdf]]
- [[Humano/Materias/EstructuraYSemantica22025/cap4/expresiones.excalidraw]]
- [[Humano/Materias/EstructuraYSemantica22025/cap4/ExpresionComando.excalidraw]]

## Retroalimentación

Crea un comentario con `./estudiar.sh comentar`. Los comentarios se conservan fuera de esta nota para no perderlos al regenerar.
