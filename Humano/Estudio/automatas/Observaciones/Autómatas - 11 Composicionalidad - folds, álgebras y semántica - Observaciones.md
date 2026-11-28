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
# Autómatas y Lenguajes Formales · 11 Composicionalidad - folds, álgebras y semántica · Observaciones

> [!warning] Propuesta de IA
> Pendiente de revisión humana. No sustituye las fuentes ni acredita dominio.

[[Humano/Estudio/automatas/Autómatas - Mapa de estudio|Mapa de estudio]] · [[Humano/Estudio/automatas/Apuntes/Autómatas - 11 Composicionalidad - folds, álgebras y semántica|Apunte]] · [[Humano/Estudio/automatas/Practicas/Autómatas - 11 Composicionalidad - folds, álgebras y semántica - Práctica|Práctica]] · [[Humano/Estudio/automatas/Soluciones/Autómatas - 11 Composicionalidad - folds, álgebras y semántica - Soluciones|Soluciones]]

## Ideas clave
- **Composicionalidad:** el significado de una estructura se calcula a partir del significado de sus partes.
- Un **fold** reemplaza cada constructor de un tipo por una función: `foldr` reemplaza `(:)` y `[]`.
- Un **álgebra** es la tupla de esas funciones (una por constructor). Cambiar de álgebra cambia la interpretación (evaluar, contar, imprimir) sin tocar el recorrido.
- La semántica puede integrarse directamente en el analizador: en vez de construir el AST, se calcula el valor (**deforestación**).

## Confusiones y errores frecuentes
- En el tipo de paréntesis `Match l r`, contar el interior `l` como parte del ancho exterior.
- Escribir el álgebra con los argumentos en distinto orden que los campos del constructor.
- Creer que una sola instancia de clase permite varias interpretaciones con el mismo tipo de resultado: hace falta pasar el álgebra explícita.

## Lo que el original deja flojo
El material introduce las álgebras con el ejemplo de los paréntesis, pero no relaciona con claridad AST + fold frente a semántica directa.

## Conexiones
- Tema 01: `foldr` y los tipos `data`.
- Tema 12: las gramáticas de atributos generalizan los folds con información que baja por el árbol.

## Autoevaluación rápida
1. ¿Qué es un álgebra para un tipo de datos?
2. ¿Qué hace la deforestación?
3. Da el álgebra que cuenta los nodos de un árbol binario.

## Fuentes originales

- [[Humano/Materias/Automatas/MAINt.pdf]]

## Retroalimentación

Crea un comentario con `./estudiar.sh comentar`. Los comentarios se conservan fuera de esta nota para no perderlos al regenerar.
