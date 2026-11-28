---
origen: ia
estado: pendiente_revision_humana
perfil: estudio
materia: algoritmos
tipo: apunte
ejecucion: 20261126T133726-e8e45184
fuentes: ["Humano/Materias/Algoritmos/Teoria/1. Correctitud.md", "Humano/Materias/Algoritmos/Draws/1.Correctitud/0.Ejercicios.excalidraw.md", "Humano/Materias/Algoritmos/Draws/1.Correctitud/asignacion.excalidraw.md", "Humano/Materias/Algoritmos/Draws/1.Correctitud/Composicion.excalidraw.md", "Humano/Materias/Algoritmos/Draws/1.Correctitud/condicional.excalidraw.md", "Humano/Materias/Algoritmos/Draws/1.Correctitud/Formalidad.excalidraw.md", "Humano/Materias/Algoritmos/Draws/1.Correctitud/QueLeInteresaALaCorrectitud.excalidraw.md", "Humano/Materias/Algoritmos/Draws/1.Correctitud/ReforzamientoYDebilitacion.excalidraw.md", "Humano/Materias/Algoritmos/Draws/1.Correctitud/repeticion.excalidraw.md"]
tags: [dos-cerebros, ia, apunte, algoritmos]
---
# Algoritmos Avanzados · 01 Correctitud y lógica de Hoare

> [!info] Apunte mejorado por IA
> Reescrito y ampliado a partir de tus apuntes originales (lista al final). Las secciones con ➕ añaden conocimiento que no estaba en clase. Pendiente de revisión humana.

[[Humano/Estudio/algoritmos/Algoritmos - Mapa de estudio|Mapa de estudio]] · [[Humano/Estudio/algoritmos/Observaciones/Algoritmos - 01 Correctitud y lógica de Hoare - Observaciones|Observaciones]] · [[Humano/Estudio/algoritmos/Practicas/Algoritmos - 01 Correctitud y lógica de Hoare - Práctica|Práctica]] · [[Humano/Estudio/algoritmos/Soluciones/Algoritmos - 01 Correctitud y lógica de Hoare - Soluciones|Soluciones]]

## Qué es un algoritmo

Un **algoritmo** es un proceso bien definido para resolver un problema: una secuencia **finita** de pasos **lógicamente ordenados** que transforma entradas en salidas y da una solución **general** (sirve para cualquier entrada válida, no para un caso concreto).

| Propiedad | Significado | ¿Se estudia? |
|---|---|---|
| **Correcto** | Para toda entrada válida produce una salida válida | Sí |
| **Eficiente** | Usa bien el tiempo de procesamiento y la memoria | Sí (tema 02) |
| Robusto | Responde de forma controlada incluso ante entradas inválidas | No en clase |
| Completo | Cubre todas las combinaciones de entradas válidas | No en clase |

> [!warning] Corrección
> El apunte original define robustez como «siempre deben existir salidas válidas». La definición habitual es que el algoritmo **no falla de forma descontrolada ante entradas inesperadas o inválidas** (las detecta y responde con un error manejado).

## Tres formas de verificar la correctitud

1. **Assert:** comprobación en tiempo de ejecución de una condición (`assert x >= 0`). Detecta errores, no demuestra ausencia de errores.
2. **Casos de prueba:** ejecutar escenarios concretos y comparar con el resultado esperado. Solo cubren los casos probados.
3. **Sistema formal — lógica de Hoare:** reglas de inferencia que **demuestran** que un programa imperativo cumple su especificación para *todas* las entradas.

## La terna de Hoare `{P} S {Q}`

- **P (precondición):** lo que se cumple antes (condiciones sobre las entradas).
- **S:** el programa o instrucción.
- **Q (postcondición):** lo que debe cumplirse después (la respuesta esperada).

Lectura: *si S empieza en un estado que cumple P y termina, entonces el estado final cumple Q*. Esto es **correctitud parcial**; si además se demuestra que S siempre termina, es **correctitud total**.

Diseño por contrato: primero se fijan P y Q, después se escribe S. Antes de programar conviene responder: ¿qué pide el problema?, ¿qué resultado se espera?, ¿qué proceso lo produce?, ¿qué restricciones tiene el dominio? En los ejercicios de clase `x, y` son variables y `A, B` los valores concretos con que empiezan.

**Propiedad clave:** un proceso nunca debe volver falso el contexto; puede cambiar el estado, pero siempre a otro estado válido.

### Reforzar la entrada y debilitar la salida (regla de consecuencia)

Si `P' ⇒ P`, `{P} S {Q}` y `Q ⇒ Q'`, entonces `{P'} S {Q'}`.
- **Reforzar la precondición:** pedir más de lo necesario sigue siendo correcto.
- **Debilitar la postcondición:** prometer menos de lo demostrado sigue siendo correcto.

## Reglas para cada instrucción

### Asignación ➕ (forma precisa)
`{Q[x := E]} x := E {Q}` — para que Q se cumpla después, antes debía cumplirse Q sustituyendo x por E. El apunte lo expresa así: *después de la asignación, x cumple la condición que E cumplía antes*.

Ejemplo: `{x + 1 > 0} x := x + 1 {x > 0}`; es decir, basta `x > −1` antes.

### Composición secuencial
`{P} S1 {R}` y `{R} S2 {Q}` ⇒ `{P} S1; S2 {Q}`. El orden importa: primero α, luego β; la postcondición de α es la precondición de β.

### Condicional
`{P ∧ B} α {Q}` y `{P ∧ ¬B} β {Q}` ⇒ `{P} if B then α else β {Q}`. Las dos ramas deben llegar a la misma Q: hay un único punto de salida.

### Repetición e invariante
Para `while B do S`:
- **Invariante I:** se cumple antes del ciclo y después de cada iteración: `{I ∧ B} S {I}`.
- Al salir: `I ∧ ¬B ⇒ Q`.
- **Terminación:** una **función de cota** `f` entera, `f ≥ 0` mientras se repite, que **decrece** en cada vuelta. El apunte lo escribe `I ∧ ¬B ⇒ f = 0 (jamás negativo)`: la cota llega a 0 al terminar y nunca es negativa.

➕ **Ejemplo resuelto — suma de 1..n**
```
{n ≥ 0}
i := 0; s := 0
while i < n do        I: s = 0+1+…+i  ∧  0 ≤ i ≤ n     f = n − i
   i := i + 1
   s := s + i
{s = n(n+1)/2}
```
Al salir `i = n` (por `I ∧ ¬(i<n)`), luego `s = n(n+1)/2`. `f = n − i` decrece en 1 y es ≥ 0.

## Lo que le interesa (y no) a la correctitud

Le interesan las reglas formales de asignación, condicional (simple y múltiple) y repetición (condición de cabecera, de pie y por conteo). **No** le interesan los detalles sintácticos del lenguaje: `import/include`, declaraciones, `scanf/printf`, `System.in/out`. La correctitud es independiente del lenguaje.

## Ejercicios de clase: especificar P y Q

| Problema | Precondición P | Postcondición Q |
|---|---|---|
| Suma de dos números | `x = A ∧ y = B`, enteros | `s = A + B` |
| División | `x = A ∧ y = B ∧ B ≠ 0` | entera: `q = A div B`; real: `c = A / B` (ej. 5/2 = 2.5) |
| Intercambio | `x = A ∧ y = B` | `x = B ∧ y = A` |
| Raíz cuadrada entera | `x = A ∧ A ≥ 0` | `r² ≤ A < (r+1)²` |
| Ordenar 2 enteros | `x = A ∧ y = B` | `x ≤ y ∧ {x,y} = {A,B}` |
| Ordenar 3 enteros | `a=A ∧ b=B ∧ c=C` | `a ≤ b ≤ c` y es permutación de A,B,C (ej. 7,3,5 → 3,5,7) |

> [!warning] Corrección
> En la raíz cuadrada el original anota «solo los números A·A tienen raíz entera». Eso vale para la raíz **exacta**; la **raíz entera** existe para todo `A ≥ 0` y se especifica con `r² ≤ A < (r+1)²` (raíz entera de 10 = 3).

**Lecciones del ejercicio de la suma:** los enteros matemáticos (ℤ) no son los `int` de una máquina: el tamaño del tipo y la arquitectura limitan los valores representables y puede haber desbordamiento. Una especificación honesta lo incluye en P (por ejemplo `|A + B| ≤ MAXINT`). En la división, no especificar si es entera o real deja el problema ambiguo: es una precondición «débil».

**Ordenar:** la postcondición siempre tiene dos partes: *está ordenado* **y** *es una permutación de la entrada*. Olvidar la segunda permite «soluciones» que inventan valores.

## ➕ Errores frecuentes
- Escribir Q que se cumple trivialmente (por ejemplo, olvidar la parte de permutación al ordenar).
- Confundir invariante con condición del ciclo.
- Demostrar el invariante pero no la terminación (correctitud solo parcial).

## Fuentes originales

- [[Humano/Materias/Algoritmos/Teoria/1. Correctitud]]
- [[Humano/Materias/Algoritmos/Draws/1.Correctitud/0.Ejercicios.excalidraw]]
- [[Humano/Materias/Algoritmos/Draws/1.Correctitud/asignacion.excalidraw]]
- [[Humano/Materias/Algoritmos/Draws/1.Correctitud/Composicion.excalidraw]]
- [[Humano/Materias/Algoritmos/Draws/1.Correctitud/condicional.excalidraw]]
- [[Humano/Materias/Algoritmos/Draws/1.Correctitud/Formalidad.excalidraw]]
- [[Humano/Materias/Algoritmos/Draws/1.Correctitud/QueLeInteresaALaCorrectitud.excalidraw]]
- [[Humano/Materias/Algoritmos/Draws/1.Correctitud/ReforzamientoYDebilitacion.excalidraw]]
- [[Humano/Materias/Algoritmos/Draws/1.Correctitud/repeticion.excalidraw]]

## Retroalimentación

Crea un comentario con `./estudiar.sh comentar`. Los comentarios se conservan fuera de esta nota para no perderlos al regenerar.
