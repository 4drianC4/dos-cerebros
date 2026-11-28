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
# Autómatas y Lenguajes Formales · 06 EBNF y diseño de gramáticas · Observaciones

> [!warning] Propuesta de IA
> Pendiente de revisión humana. No sustituye las fuentes ni acredita dominio.

[[Humano/Estudio/automatas/Autómatas - Mapa de estudio|Mapa de estudio]] · [[Humano/Estudio/automatas/Apuntes/Autómatas - 06 EBNF y diseño de gramáticas|Apunte]] · [[Humano/Estudio/automatas/Practicas/Autómatas - 06 EBNF y diseño de gramáticas - Práctica|Práctica]] · [[Humano/Estudio/automatas/Soluciones/Autómatas - 06 EBNF y diseño de gramáticas - Soluciones|Soluciones]]

## Ideas clave
- EBNF abrevia patrones comunes: `P*` (cero o más), `P⁺` (una o más), `P?` (opcional), agrupación con paréntesis. Toda EBNF se traduce a BNF con no terminales auxiliares.
- **Método de diseño:** (1) escribir ejemplos de frases; (2) identificar las partes; (3) escribir reglas de lo general a lo particular; (4) comprobar con derivaciones; (5) transformar si hace falta (prioridades, recursión).
- **Análisis léxico** (tokens: identificadores, números, palabras clave; lenguaje regular) frente a **análisis sintáctico** (estructura; lenguaje libre de contexto).

## Confusiones y errores frecuentes
- Confundir el `+` de EBNF (una o más repeticiones) con el `+` de las expresiones regulares (unión, en la notación del manual).
- Meter en la gramática sintáctica detalles léxicos (espacios, dígitos sueltos) que conviene dejar al analizador léxico.
- Traducir `P*` a BNF olvidando el caso vacío.

## Lo que el original deja flojo
El manual describe el método en pasos, pero los ejemplos de clase no lo aplican de punta a punta; la práctica pide hacerlo.

## Conexiones
- Tema 07–08: cada construcción EBNF tiene su combinador (`many`, `many1`, `option`).
- Tema 09: el léxico se describe con expresiones regulares.

## Autoevaluación rápida
1. Traduce `A → a b*` a BNF.
2. ¿Qué separa el análisis léxico del sintáctico?
3. ¿Qué significa `P?`?

## Fuentes originales

- [[Humano/Materias/Automatas/MAINt.pdf]]

## Retroalimentación

Crea un comentario con `./estudiar.sh comentar`. Los comentarios se conservan fuera de esta nota para no perderlos al regenerar.
