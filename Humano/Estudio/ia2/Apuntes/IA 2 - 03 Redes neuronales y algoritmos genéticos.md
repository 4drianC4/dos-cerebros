---
origen: ia
estado: pendiente_revision_humana
perfil: estudio
materia: ia2
tipo: apunte
ejecucion: 20261126T134832-e86a4d44
fuentes: ["Humano/Materias/Inteligencia Artificial 2/Inteligencia Artificial.md"]
tags: [dos-cerebros, ia, apunte, ia2]
---
# Inteligencia Artificial 2 · 03 Redes neuronales y algoritmos genéticos

> [!info] Apunte mejorado por IA
> Reescrito y ampliado a partir de tus apuntes originales (lista al final). Las secciones con ➕ añaden conocimiento que no estaba en clase. Pendiente de revisión humana.

[[Humano/Estudio/ia2/IA 2 - Mapa de estudio|Mapa de estudio]] · [[Humano/Estudio/ia2/Observaciones/IA 2 - 03 Redes neuronales y algoritmos genéticos - Observaciones|Observaciones]] · [[Humano/Estudio/ia2/Practicas/IA 2 - 03 Redes neuronales y algoritmos genéticos - Práctica|Práctica]] · [[Humano/Estudio/ia2/Soluciones/IA 2 - 03 Redes neuronales y algoritmos genéticos - Soluciones|Soluciones]]

> [!note] Temas 1.9 y 4.2 del temario; desarrollo ampliado ➕.

## Neurona artificial ➕
`y = f(Σ wᵢ xᵢ + b)`: entradas x, **pesos** w, sesgo b y **función de activación** f (escalón, sigmoide `1/(1+e^{−z})`, ReLU `max(0, z)`).

### Perceptrón
Una neurona con activación escalón; aprende con la regla `wᵢ ← wᵢ + η (t − y) xᵢ` (η = tasa de aprendizaje, t = salida deseada).
Ejemplo: aprender **AND** con pesos iniciales 0, η = 1, umbral en 0: tras unas pocas épocas converge, por ejemplo, a w₁ = 1, w₂ = 1, b = −1,5.
Limitación: solo separa clases **linealmente separables**; no puede aprender **XOR** (Minsky y Papert, 1969).

### Redes multicapa y retropropagación
Capas ocultas permiten fronteras no lineales (XOR se resuelve con una capa oculta). El entrenamiento:
1. **Propagación hacia adelante:** calcular la salida.
2. **Error:** comparar con la salida deseada (por ejemplo, error cuadrático).
3. **Retropropagación:** calcular el gradiente del error respecto de cada peso con la regla de la cadena.
4. **Descenso por gradiente:** `w ← w − η · ∂E/∂w`.
Hiperparámetros: número de capas y neuronas, η, épocas, tamaño de lote.

## Algoritmos genéticos ➕
Búsqueda inspirada en la **evolución natural** (Holland). Ciclo:
1. **Representación:** cada solución es un **cromosoma** (cadena binaria, permutación…).
2. **Población inicial** aleatoria.
3. **Aptitud (fitness):** qué tan buena es cada solución.
4. **Selección:** los más aptos tienen más probabilidad de reproducirse (ruleta, torneo).
5. **Cruce (crossover):** combinar dos padres (por ejemplo, en un punto).
6. **Mutación:** cambiar bits al azar con baja probabilidad (mantiene diversidad).
7. **Reemplazo** y repetir hasta converger o cumplir generaciones.

### Ejemplo: maximizar f(x) = x², x ∈ [0, 31]
Cromosomas de 5 bits. Población: 01101 (13 → 169), 11000 (24 → 576), 01000 (8 → 64), 10011 (19 → 361). Total 1170; probabilidades de ruleta 0,14; 0,49; 0,06; 0,31.
Cruce de 01101 y 11000 en el punto 4: **01100** (12) y **11001** (25 → 625, mejora). Tras varias generaciones la población converge a **11111** (31 → 961).

## ➕ Comparación

| | Redes neuronales | Algoritmos genéticos |
|---|---|---|
| Para | aprender funciones a partir de datos | optimizar o buscar soluciones |
| Mecanismo | ajuste de pesos por gradiente | selección, cruce y mutación |
| Necesita | datos (y derivabilidad) | solo una función de aptitud |
Se pueden combinar: **neuroevolución** (evolucionar pesos o arquitecturas de redes).

## Fuentes originales

- [[Humano/Materias/Inteligencia Artificial 2/Inteligencia Artificial]]

## Retroalimentación

Crea un comentario con `./estudiar.sh comentar`. Los comentarios se conservan fuera de esta nota para no perderlos al regenerar.
