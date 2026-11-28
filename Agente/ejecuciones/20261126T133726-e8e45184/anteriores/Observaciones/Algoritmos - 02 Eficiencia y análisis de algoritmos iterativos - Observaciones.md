---
origen: ia
estado: pendiente_revision_humana
perfil: estudio
materia: algoritmos
tipo: observaciones
ejecucion: 20261126T132925-5463afde
fuentes: ["Humano/Materias/Algoritmos/Teoria/2. Eficiencia.md", "Humano/Materias/Algoritmos/Draws/analisis de algoritmos.excalidraw.md", "Humano/Materias/Algoritmos/examenesPasados/PP/Algoritmos Avanzados/For y For.md", "Humano/Materias/Algoritmos/examenesPasados/PP/Algoritmos Avanzados/While y For.md", "Humano/Materias/Algoritmos/examenesPasados/PP/Algoritmos Avanzados/While y While.md", "Humano/Materias/Algoritmos/examenesPasados/PP/Algoritmos Avanzados/primerParcialTeorico.excalidraw.md", "Humano/Materias/Algoritmos/Practica para parciales/Practica primer parcial/Drawing 2026-04-20 11.54.40.excalidraw.md"]
tags: [dos-cerebros, ia, observaciones, algoritmos]
---
# Algoritmos Avanzados · 02 Eficiencia y análisis de algoritmos iterativos · Observaciones

> [!warning] Propuesta de IA
> Pendiente de revisión humana. No sustituye las fuentes ni acredita dominio.

[[Humano/Estudio/algoritmos/Algoritmos - Mapa de estudio|Mapa de estudio]] · [[Humano/Estudio/algoritmos/Apuntes/Algoritmos - 02 Eficiencia y análisis de algoritmos iterativos|Apunte]] · [[Humano/Estudio/algoritmos/Practicas/Algoritmos - 02 Eficiencia y análisis de algoritmos iterativos - Práctica|Práctica]] · [[Humano/Estudio/algoritmos/Soluciones/Algoritmos - 02 Eficiencia y análisis de algoritmos iterativos - Soluciones|Soluciones]]

## Ideas clave
- Se cuenta cuántas veces se ejecutan las operaciones elementales en función del tamaño `n`. Lo que importa es el **orden de crecimiento**, no las constantes.
- Bucles anidados **independientes** multiplican; bucles cuyo límite depende del exterior se resuelven con **sumatorias**.
- Un contador que se **duplica** o se **divide a la mitad** da `log n` vueltas.
- `O` es cota superior, `Ω` inferior y `Θ` ajustada. «El algoritmo es O(n²)» no dice que sea lento: también es O(n²) uno lineal.

## Confusiones y errores frecuentes
- Contar `n` vueltas en `for i := 1 to n step 2` (son `⌈n/2⌉`, sigue siendo Θ(n)).
- Multiplicar bucles dependientes como si fueran independientes y sobreestimar el costo.
- Confundir peor caso con cota superior: el peor caso es una **entrada**; `O` es una **cota** de una función.
- Olvidar que `log` en base 2, 10 o `e` solo cambia una constante.

## Lo que el original deja flojo
Los ejercicios del parcial cuentan operaciones línea a línea, pero no siempre cierran con el orden asintótico ni justifican las constantes `c` y `n₀`.

## Conexiones
- Tema 03: los algoritmos recursivos se analizan con recurrencias en vez de sumatorias.
- Tema 04: estos conteos explican por qué la inserción es Θ(n²) en el peor caso.

## Autoevaluación rápida
1. ¿Cuántas veces se ejecuta el cuerpo de `i := n; while i > 1 do i := i div 2`?
2. ¿Cuánto vale `Σ_{i=1}^{n} i`?
3. ¿`n log n` es `O(n²)`? ¿Y `Θ(n²)`?

## Fuentes originales

- [[Humano/Materias/Algoritmos/Teoria/2. Eficiencia]]
- [[Humano/Materias/Algoritmos/Draws/analisis de algoritmos.excalidraw]]
- [[Humano/Materias/Algoritmos/examenesPasados/PP/Algoritmos Avanzados/For y For]]
- [[Humano/Materias/Algoritmos/examenesPasados/PP/Algoritmos Avanzados/While y For]]
- [[Humano/Materias/Algoritmos/examenesPasados/PP/Algoritmos Avanzados/While y While]]
- [[Humano/Materias/Algoritmos/examenesPasados/PP/Algoritmos Avanzados/primerParcialTeorico.excalidraw]]
- [[Humano/Materias/Algoritmos/Practica para parciales/Practica primer parcial/Drawing 2026-04-20 11.54.40.excalidraw]]

## Retroalimentación

Crea un comentario con `./estudiar.sh comentar`. Los comentarios se conservan fuera de esta nota para no perderlos al regenerar.
