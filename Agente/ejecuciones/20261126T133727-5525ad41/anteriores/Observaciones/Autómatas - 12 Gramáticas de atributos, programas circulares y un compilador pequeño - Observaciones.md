---
origen: ia
estado: pendiente_revision_humana
perfil: estudio
materia: automatas
tipo: observaciones
ejecucion: 20261126T133319-7c502b23
fuentes: ["Humano/Materias/Automatas/MAINt.pdf"]
tags: [dos-cerebros, ia, observaciones, automatas]
---
# Autómatas y Lenguajes Formales · 12 Gramáticas de atributos, programas circulares y un compilador pequeño · Observaciones

> [!warning] Propuesta de IA
> Pendiente de revisión humana. No sustituye las fuentes ni acredita dominio.

[[Humano/Estudio/automatas/Autómatas - Mapa de estudio|Mapa de estudio]] · [[Humano/Estudio/automatas/Apuntes/Autómatas - 12 Gramáticas de atributos, programas circulares y un compilador pequeño|Apunte]] · [[Humano/Estudio/automatas/Practicas/Autómatas - 12 Gramáticas de atributos, programas circulares y un compilador pequeño - Práctica|Práctica]] · [[Humano/Estudio/automatas/Soluciones/Autómatas - 12 Gramáticas de atributos, programas circulares y un compilador pequeño - Soluciones|Soluciones]]

## Ideas clave
- Una **gramática de atributos** asocia valores a los nodos del árbol: **sintetizados** (suben de los hijos al padre) y **heredados** (bajan del padre a los hijos).
- **rep-min:** reemplazar todas las hojas de un árbol por el mínimo, en **una sola pasada**. El mínimo se sintetiza mientras el árbol nuevo se construye con un valor heredado que todavía no se conoce; la evaluación perezosa lo hace posible.
- Un compilador pequeño encadena: análisis léxico → análisis sintáctico → AST → generación de código para una máquina de pila.
- Los siete pasos para diseñar un analizador: especificar, analizar la gramática, transformarla, elegir tipos, construir el analizador básico, insertar la semántica y comprobar.

## Confusiones y errores frecuentes
- Creer que cualquier definición circular termina: funciona porque el **mínimo** no depende del valor de reemplazo.
- En la máquina de pila, invertir los operandos de una operación no conmutativa. El listado del manual calcula `3 − 8` para `8 − 3` (ver la auditoría del simulacro).
- Confundir atributo heredado con parámetro global.

## Lo que el original deja flojo
El código del compilador del manual tiene el posible error de orden en `execute` señalado arriba; la corrección es una propuesta de IA pendiente de contrastar.

## Conexiones
- Tema 11: los folds son gramáticas de atributos solo con sintetizados.
- Tema 08: el analizador del compilador usa `chainl`.

## Autoevaluación rápida
1. ¿Qué diferencia hay entre un atributo sintetizado y uno heredado?
2. ¿Por qué rep-min no entra en un bucle infinito?
3. ¿Qué instrucciones genera `8 − 3` para una máquina de pila?

## Fuentes originales

- [[Humano/Materias/Automatas/MAINt.pdf]]

## Retroalimentación

Crea un comentario con `./estudiar.sh comentar`. Los comentarios se conservan fuera de esta nota para no perderlos al regenerar.
