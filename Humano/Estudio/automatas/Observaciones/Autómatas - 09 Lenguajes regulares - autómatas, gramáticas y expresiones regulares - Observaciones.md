---
origen: ia
estado: pendiente_revision_humana
perfil: estudio
materia: automatas
tipo: observaciones
ejecucion: 20261126T133727-5525ad41
fuentes: ["Humano/Materias/Automatas/MAINt.pdf"]
tags: [dos-cerebros, ia, observaciones, automatas]
---
# Autómatas y Lenguajes Formales · 09 Lenguajes regulares - autómatas, gramáticas y expresiones regulares · Observaciones

> [!warning] Propuesta de IA
> Pendiente de revisión humana. No sustituye las fuentes ni acredita dominio.

[[Humano/Estudio/automatas/Autómatas - Mapa de estudio|Mapa de estudio]] · [[Humano/Estudio/automatas/Apuntes/Autómatas - 09 Lenguajes regulares - autómatas, gramáticas y expresiones regulares|Apunte]] · [[Humano/Estudio/automatas/Practicas/Autómatas - 09 Lenguajes regulares - autómatas, gramáticas y expresiones regulares - Práctica|Práctica]] · [[Humano/Estudio/automatas/Soluciones/Autómatas - 09 Lenguajes regulares - autómatas, gramáticas y expresiones regulares - Soluciones|Soluciones]]

## Ideas clave
- **AFD:** desde cada estado, una transición por símbolo. **AFN:** puede tener varias o ninguna; acepta si **alguna** rama termina en un estado final tras leer toda la palabra.
- **Construcción de subconjuntos:** cada estado del AFD es un **conjunto** de estados del AFN; `δ'(U, a) = ⋃_{q ∈ U} δ(q, a)`; finales = los que contienen algún final.
- **Gramática regular:** reglas `A → aB | a | ε`. Cada no terminal es un estado.
- **Expresión regular:** `ε`, símbolos, unión, concatenación y estrella. **Teorema de Kleene:** AFD, AFN, gramáticas regulares y ER describen la misma clase de lenguajes.
- Cerrados bajo unión, concatenación, estrella, intersección y complemento.

## Confusiones y errores frecuentes
- Exigir que **todas** las ramas de un AFN acepten.
- Olvidar el conjunto vacío como estado «trampa» del AFD de subconjuntos.
- Aceptar una palabra porque se pasó por un final **antes** de terminar de leerla.

## Lo que el original deja flojo
El manual explica la construcción de subconjuntos con un ejemplo; faltan ejercicios de diseño de autómatas desde una descripción en palabras.

## Conexiones
- Tema 06: el análisis léxico usa expresiones regulares.
- Tema 10: el lema de bombeo prueba que un lenguaje **no** es regular.
- Algoritmos, tema 11: el autómata de emparejamiento de cadenas.

## Autoevaluación rápida
1. ¿Cuántos estados puede tener, como máximo, el AFD de un AFN de `n` estados?
2. ¿Qué lenguaje describe `(a + b)* ab`?
3. ¿Qué dice el teorema de Kleene?

## Fuentes originales

- [[Humano/Materias/Automatas/MAINt.pdf]]

## Retroalimentación

Crea un comentario con `./estudiar.sh comentar`. Los comentarios se conservan fuera de esta nota para no perderlos al regenerar.
