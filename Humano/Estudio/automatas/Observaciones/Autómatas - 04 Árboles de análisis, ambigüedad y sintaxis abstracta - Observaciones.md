---
origen: ia
estado: pendiente_revision_humana
perfil: estudio
materia: automatas
tipo: observaciones
ejecucion: 20261126T133727-5525ad41
fuentes: ["Humano/Materias/Automatas/Gramáticas libres de contexto.md", "Humano/Materias/Automatas/Notebook/SintaxisConcretayAbscracta.excalidraw.md", "Humano/Materias/Automatas/Notebook/dearbolacadconcreta.excalidraw.md", "Humano/Materias/Automatas/MAINt.pdf"]
tags: [dos-cerebros, ia, observaciones, automatas]
---
# Autómatas y Lenguajes Formales · 04 Árboles de análisis, ambigüedad y sintaxis abstracta · Observaciones

> [!warning] Propuesta de IA
> Pendiente de revisión humana. No sustituye las fuentes ni acredita dominio.

[[Humano/Estudio/automatas/Autómatas - Mapa de estudio|Mapa de estudio]] · [[Humano/Estudio/automatas/Apuntes/Autómatas - 04 Árboles de análisis, ambigüedad y sintaxis abstracta|Apunte]] · [[Humano/Estudio/automatas/Practicas/Autómatas - 04 Árboles de análisis, ambigüedad y sintaxis abstracta - Práctica|Práctica]] · [[Humano/Estudio/automatas/Soluciones/Autómatas - 04 Árboles de análisis, ambigüedad y sintaxis abstracta - Soluciones|Soluciones]]

## Ideas clave
- Un **árbol de análisis** muestra cómo se deriva una frase: la raíz es `S`, las hojas leídas de izquierda a derecha forman la frase.
- Una gramática es **ambigua** si alguna frase tiene **dos árboles** distintos (equivalentemente, dos derivaciones más a la izquierda).
- La ambigüedad se elimina con **niveles de prioridad** (un no terminal por nivel) y fijando la **asociatividad** (recursión a la izquierda o a la derecha).
- **Sintaxis concreta:** la cadena con todos sus símbolos. **Sintaxis abstracta (AST):** solo la estructura que importa; en Haskell, un `data`.

## Confusiones y errores frecuentes
- Dar dos derivaciones que solo cambian el **orden** de expansión: eso no prueba ambigüedad si el árbol es el mismo.
- Pensar que eliminar la ambigüedad siempre conserva el lenguaje: hay que comprobarlo (por ejemplo, `S → SS | s` frente a `S → sS | ε` difieren en `ε`).
- Creer que existe un algoritmo general para decidir si una GLC es ambigua (es indecidible).

## Lo que el original deja flojo
El manual tiene una discrepancia en la p. 32: compara dos gramáticas que no generan el mismo lenguaje. El apunte lo señala.

## Conexiones
- Tema 05: las transformaciones mantienen el lenguaje pero cambian los árboles.
- Tema 08: los niveles de prioridad se implementan con `chainl`.

## Autoevaluación rápida
1. ¿Qué prueba que una gramática es ambigua?
2. ¿Cómo se fija que `-` asocie a la izquierda?
3. ¿Para qué sirve un AST?

## Fuentes originales

- [[Humano/Materias/Automatas/Gramáticas libres de contexto]]
- [[Humano/Materias/Automatas/Notebook/SintaxisConcretayAbscracta.excalidraw]]
- [[Humano/Materias/Automatas/Notebook/dearbolacadconcreta.excalidraw]]
- [[Humano/Materias/Automatas/MAINt.pdf]]

## Retroalimentación

Crea un comentario con `./estudiar.sh comentar`. Los comentarios se conservan fuera de esta nota para no perderlos al regenerar.
