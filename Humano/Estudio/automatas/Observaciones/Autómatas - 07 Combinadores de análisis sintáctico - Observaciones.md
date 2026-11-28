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
# Autómatas y Lenguajes Formales · 07 Combinadores de análisis sintáctico · Observaciones

> [!warning] Propuesta de IA
> Pendiente de revisión humana. No sustituye las fuentes ni acredita dominio.

[[Humano/Estudio/automatas/Autómatas - Mapa de estudio|Mapa de estudio]] · [[Humano/Estudio/automatas/Apuntes/Autómatas - 07 Combinadores de análisis sintáctico|Apunte]] · [[Humano/Estudio/automatas/Practicas/Autómatas - 07 Combinadores de análisis sintáctico - Práctica|Práctica]] · [[Humano/Estudio/automatas/Soluciones/Autómatas - 07 Combinadores de análisis sintáctico - Soluciones|Soluciones]]

## Ideas clave
- `type Parser s a = [s] -> [(a, [s])]`: recibe la entrada y devuelve **una lista de éxitos**, cada uno con el resultado y el **resto** sin consumir. La lista vacía es fracaso.
- Elementales: `symbol` (reconoce un símbolo), `satisfy` (uno que cumple un predicado), `succeed` (éxito sin consumir), `failp` (sin éxitos).
- Combinadores: `<|>` (alternativa: une las listas), `<*>` (secuencia: aplica la función del primero al resultado del segundo, usando el resto intermedio), `<$>` (transforma solo el resultado).
- Traducción directa: cada regla de la gramática se convierte en un analizador; cada alternativa, en `<|>`; cada secuencia, en `<*>`.

## Confusiones y errores frecuentes
- Creer que un éxito significa que **toda** la entrada pertenece al lenguaje: hay que exigir resto vacío.
- Escribir una gramática con recursión a la izquierda: el analizador entra en un bucle infinito.
- Confundir el orden de los resultados: `<|>` conserva primero los éxitos de la izquierda.

## Lo que el original deja flojo
Los ejemplos de clase muestran los tipos, pero pocos cálculos completos de la lista de resultados. Practica con entradas cortas.

## Conexiones
- Tema 05: la gramática debe estar factorizada y sin recursión izquierda.
- Tema 01: `<$>` y `<*>` son las operaciones de Functor y Applicative.

## Autoevaluación rápida
1. ¿Qué significa la lista vacía como resultado?
2. ¿Qué devuelve `succeed 5 "abc"`?
3. ¿Cómo se comprueba que se consumió toda la entrada?

## Fuentes originales

- [[Humano/Materias/Automatas/MAINt.pdf]]

## Retroalimentación

Crea un comentario con `./estudiar.sh comentar`. Los comentarios se conservan fuera de esta nota para no perderlos al regenerar.
