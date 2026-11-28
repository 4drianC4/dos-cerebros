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
# Autómatas y Lenguajes Formales · 08 Repetición, separadores y expresiones con prioridades · Observaciones

> [!warning] Propuesta de IA
> Pendiente de revisión humana. No sustituye las fuentes ni acredita dominio.

[[Humano/Estudio/automatas/Autómatas - Mapa de estudio|Mapa de estudio]] · [[Humano/Estudio/automatas/Apuntes/Autómatas - 08 Repetición, separadores y expresiones con prioridades|Apunte]] · [[Humano/Estudio/automatas/Practicas/Autómatas - 08 Repetición, separadores y expresiones con prioridades - Práctica|Práctica]] · [[Humano/Estudio/automatas/Soluciones/Autómatas - 08 Repetición, separadores y expresiones con prioridades - Soluciones|Soluciones]]

## Ideas clave
- `many p` (cero o más), `many1 p` (una o más) y `option p d` (opcional con valor por defecto) son los combinadores de EBNF.
- `listOf p sep` reconoce elementos separados (`1,2,3`); `pack abre p cierra` reconoce delimitadores.
- `chainl p op` y `chainr p op` reconocen cadenas de operandos y operadores y **construyen** el resultado con asociatividad izquierda o derecha.
- Las expresiones con prioridades se escriben con un nivel por prioridad, cada uno un `chainl` sobre el siguiente.

## Confusiones y errores frecuentes
- Pensar que `many` devuelve un solo resultado: devuelve **todas** las repeticiones posibles, la más larga primero.
- Usar `chainr` para la resta o la división (`8 − 3 − 2` debe dar 3, no 7).
- Olvidar que la potencia suele asociar a la **derecha**.

## Lo que el original deja flojo
El material define los combinadores, pero no muestra el efecto de la asociatividad con números. La práctica lo hace explícito.

## Conexiones
- Tema 04: la gramática por niveles de prioridad.
- Tema 11: insertar la semántica directamente en el analizador.

## Autoevaluación rápida
1. ¿Qué devuelve `many (symbol 'a') "aab"`?
2. ¿Qué diferencia hay entre `chainl` y `chainr`?
3. ¿Cuántos niveles necesitas para `+`, `*` y `^`?

## Fuentes originales

- [[Humano/Materias/Automatas/MAINt.pdf]]

## Retroalimentación

Crea un comentario con `./estudiar.sh comentar`. Los comentarios se conservan fuera de esta nota para no perderlos al regenerar.
