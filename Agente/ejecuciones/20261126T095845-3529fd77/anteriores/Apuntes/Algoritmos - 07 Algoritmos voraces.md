---
origen: ia
estado: pendiente_revision_humana
perfil: estudio
materia: algoritmos
tipo: apunte
ejecucion: 20261126T095829-8ac05c97
fuentes: ["Humano/Materias/Algoritmos/Teoria/9.3 Algoritmos Avaros (Greedy Algorithms).md", "Humano/Materias/Algoritmos/Practica para parciales/Practica segundo parcial/Problemas Resueltos.md"]
tags: [dos-cerebros, ia, apunte, algoritmos]
---
# Algoritmos Avanzados · 07 Algoritmos voraces

> [!info] Apunte mejorado por IA
> Reescrito y ampliado a partir de tus apuntes originales (lista al final). Las secciones con ➕ añaden conocimiento que no estaba en clase. Pendiente de revisión humana.

[[Humano/Estudio/algoritmos/Algoritmos - Mapa de estudio|Mapa de estudio]] · [[Humano/Estudio/algoritmos/Observaciones/Algoritmos - Observaciones|Observaciones]] · [[Humano/Estudio/algoritmos/Practicas/Algoritmos - Práctica|Práctica]] · [[Humano/Estudio/algoritmos/Simulacros/Algoritmos - Simulacro|Simulacro]] · [[Humano/Estudio/algoritmos/Soluciones/Algoritmos - Soluciones|Soluciones]]

## Idea
Construir la solución **paso a paso** eligiendo en cada paso lo que parece mejor **en ese momento** (óptimo local), **sin mirar el futuro ni volver atrás**. Funciona cuando las decisiones locales llevan al óptimo global.

## Las tres funciones de un voraz (examen)
1. **Función de selección:** elige el mejor candidato restante.
2. **Función de factibilidad:** comprueba si añadirlo mantiene una solución parcial válida.
3. **Función solución (objetivo):** decide cuándo la solución está completa.
➕ Muchos textos añaden el **conjunto de candidatos** y la **función objetivo** a optimizar.

## ➕ Cuándo un voraz es correcto
Se necesitan dos propiedades:
- **Elección voraz:** existe una solución óptima que empieza con la elección voraz.
- **Subestructura óptima:** tras elegir, lo que queda es un subproblema del mismo tipo cuya solución óptima completa la global.
Si no se puede demostrar, el voraz puede fallar.

## Ejemplos

### Cambio de monedas
Monedas 25, 10, 5, 1; cambio de 42. Voraz: tomar la moneda más grande que no se pase: **25** → quedan 17 → 10 → 7 → 5 → 2 → 1 → 1. Total 5 monedas (óptimo).
> [!warning] El voraz no siempre funciona
> Con monedas {1, 3, 4} y cambio 6: voraz da 4 + 1 + 1 (3 monedas), pero el óptimo es 3 + 3 (2 monedas). Para sistemas arbitrarios se usa programación dinámica (tema 08).

### Mochila fraccionaria (examen)
Capacidad 15 kg, polvos fraccionables. Ordenar por **valor por kilo** y llenar con el mejor hasta agotarlo; luego el siguiente; del último se toma la fracción que quepa. Es óptimo porque se puede fraccionar.
➕ En la **mochila 0/1** (sin fraccionar) este voraz falla: hay que usar programación dinámica.

### Código de Huffman
Comprimir dando códigos binarios más cortos a los símbolos más frecuentes. Algoritmo: tomar siempre los dos nodos de menor frecuencia y unirlos.
➕ Ejemplo: A:5, B:9, C:12, D:13, E:16, F:45 → F = `0`, C = `100`, D = `101`, A = `1100`, B = `1101`, E = `111`.

### Árbol de expansión mínima (MST)
Conectar todos los nodos con el menor costo total.
- ➕ **Kruskal:** ordenar aristas por peso y agregar la más barata que no forme ciclo (estructura union-find). O(E log E).
- ➕ **Prim:** crecer un árbol desde un nodo agregando la arista más barata que lo conecta a un nodo nuevo. O(E log V) con montículo.

### ➕ Selección de actividades
Elegir el máximo de actividades que no se solapan: ordenar por **hora de fin** y tomar cada actividad compatible con la última elegida.

### ➕ Dijkstra
También es voraz: elige siempre el nodo no visitado con menor distancia provisional (tema 09).

## Voraz frente a programación dinámica (examen)
1. **Decisiones:** el voraz toma una sola decisión por paso y no la revisa; la PD evalúa todas las opciones de cada subproblema y elige la mejor usando resultados guardados.
2. **Garantía y costo:** el voraz es más rápido y simple, pero solo es óptimo si se cumple la elección voraz; la PD es óptima siempre que haya subestructura óptima, a cambio de más tiempo y memoria (tabla).

## Fuentes originales

- [[Humano/Materias/Algoritmos/Teoria/9.3 Algoritmos Avaros (Greedy Algorithms)]]
- [[Humano/Materias/Algoritmos/Practica para parciales/Practica segundo parcial/Problemas Resueltos]]

## Retroalimentación

Crea un comentario con `./estudiar.sh comentar`. Los comentarios se conservan fuera de esta nota para no perderlos al regenerar.
