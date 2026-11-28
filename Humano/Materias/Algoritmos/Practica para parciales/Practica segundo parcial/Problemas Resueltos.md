# Exámenes Pasados
## Pregunta 1
<font color="#ff0000">¿Cuál es la diferencia de plantear un algoritmo dinámico Bottom UP contra uno Top Down?</font>
### Respuesta
El enfoque Top-Down (de arriba hacia abajo) empieza con el problema grande completo y utiliza recursividad para ir bajando hasta llegar a los casos base (guardando los resultados a medida que los encuentra).
El enfoque Bottom-up empieza resolviendo subproblemas más pequeños (casos base) hasta llegar al problema más grande utilizando ciclos para ir guardando los resultados en una tabla hasta llegar a construir la solución del problema original.

El top-Down empieza por el problema grande y usa recursividad, guardando los resultados a medida que baja hacia los casos base (a esto se le llama memorización).

---
## Pregunta 2
<font color="#ff0000">El problema de decidir cuál de 8 monedas es la más liviana, dado que las restantes 7 pesan igual y todas son ligeramente más pesadas que la que se busca, es un problema de divide para vencer, una solución es dividir las monedas en dos partes de cuatro, pesarlas y quedarse con la porción de 4 monedas más livianas, a su vez estas se dividen en dos grupos de a dos, se realiza el pesaje y nuevamente nos quedamos con las dos monedas más livianas el último paso consiste en pesar una moneda contra la otra y así decidimos cuál es la más liviana. En este algoritmo se requieren de 3 pesadas para determinar la moneda más liviana. </font>
<font color="#ff0000">¿Es posible hacerlo en menos pesadas? si encuentras una versión más rápida, ¿es posible generalizar el procedimiento para n monedas? Si fuera el caso, ¿qué restricciones y/o condiciones se deben cumplir?</font>
### Respuesta
**1. ¿Es posible hacerlo en menos pesadas?**
Sí, es posible resolverlo en **2 pesadas** en lugar de 3. La justificación es que una balanza de dos platillos ofrece 3 resultados posibles (se inclina a la izquierda, se inclina a la derecha, o hay equilibrio). Al dividir las 8 monedas en tres grupos (3, 3 y 2), maximizamos la cantidad de información obtenida en la primera pesada, reduciendo el problema a un máximo de 3 monedas para la segunda pesada.

**2. ¿Es posible generalizar el procedimiento para $n$ monedas?**
Sí, es completamente generalizable. La estrategia general consiste en dividir el total de $n$ monedas en **3 grupos** de manera lo más equitativa posible (dos grupos de igual tamaño para la balanza y un tercer grupo que queda fuera).

Dado que cada uso de la balanza reduce el grupo de monedas sospechosas a un tercio de su tamaño original, la cantidad máxima de monedas que se pueden evaluar con $k$ pesadas es $3^k$.

Por lo tanto, para $n$ monedas, el número mínimo de pesadas necesarias es **$\lceil \log_3(n) \rceil$** (el entero superior al logaritmo en base 3 de $n$).

**3. ¿Qué restricciones y/o condiciones se deben cumplir?**
Para que esta generalización funcione, se asumen tres condiciones estrictas:
- Debe existir **exactamente una** moneda diferente en todo el conjunto de $n$ monedas.
- Debemos **saber de antemano la naturaleza** de la moneda diferente (es decir, saber específicamente que es "más liviana" o "más pesada"). Si no supiéramos esto, el algoritmo cambia y requiere más pesadas.
- Todas las restantes $n-1$ monedas deben tener un peso idéntico.

---
## Pregunta 3
<font color="#ff0000">Indica 2 diferencias entre los algoritmos voraces (avaros) y la programación dinámica, explica de manera detallada la diferencia.</font>
### Respuesta

**Diferencia 1: Toma de Decisiones y Uso de Memoria**
- **Algoritmos Avaros (Voraces):** Toman decisiones basadas únicamente en el mayor beneficio inmediato en cada paso (el óptimo local). Una vez que toman una decisión, esta es definitiva e irrevocable; **nunca miran hacia atrás** ni reconsideran opciones pasadas. Además, no utilizan memoria para guardar cálculos previos.
- **Programación Dinámica:** Divide el problema en subproblemas superpuestos y **utiliza memoria** (mediante tablas o arreglos) para guardar los resultados de cada subproblema resuelto. Sus decisiones se toman de forma exhaustiva pero inteligente, evaluando y reutilizando cálculos pasados para no repetir el trabajo.
    
**Diferencia 2: Garantía del Resultado Final (Óptimo Global)**
- **Algoritmos Avaros:** **No siempre garantizan** encontrar la mejor solución total (el óptimo global). Aunque funcionan a la perfección en problemas muy específicos (como el código de Huffman o caminos mínimos), en muchos otros casos, elegir lo que parece mejor en el momento conduce a un resultado final subóptimo.
- **Programación Dinámica:** **Sí garantiza siempre** encontrar la solución absoluta más óptima. Como su estructura evalúa implícitamente todas las combinaciones posibles apoyándose en su memoria de subproblemas, nunca deja escapar la mejor configuración final.

---
## Pregunta 4
Considera el problema de encontrar el k-simo numero menor de una secuencia de valores. Hay varias maneras de resolver el problema, puede ser: ordenando la secuencia, recursivamente, con estrategia divide para vencer, etc. En esta ocasión se pide usar divide para vencer, ¿puedes explicar y plantear un algoritmo que permita hacer este cometido? Indica la complejidad de tu propuesta de solución
### Respuesta Algoritmo Quickselect (Divide y Vencerás)

Para resolver este problema de manera óptima mediante la estrategia de **Divide y Vencerás**, utilizaremos el algoritmo **Quickselect**. Este método se basa en la lógica de partición de Quicksort, pero con una diferencia clave: en lugar de ordenar recursivamente ambos lados del arreglo, Quickselect descarta la mitad donde sabe que el elemento buscado no puede estar, ahorrando tiempo de procesamiento.

**1. Explicación de la estrategia:**

El algoritmo sigue estos pasos fundamentales:

1. **Selección del pivote:** Se elige un elemento del arreglo como referencia (idealmente de forma aleatoria para optimizar el rendimiento).
    
2. **Partición:** Se reorganiza el arreglo de modo que todos los elementos menores o iguales al pivote queden a su izquierda, y todos los mayores queden a su derecha. Al finalizar este paso, el pivote se encuentra en su posición definitiva ordenada (llamémosla `pos`).
    
3. **Evaluación (Caso Base y Recursividad):**
    
    - Si `pos == k`, el pivote es exactamente el $k$-ésimo elemento menor. El algoritmo termina y retorna el pivote.
        
    - Si `k < pos`, el elemento que buscamos es menor que el pivote, por lo que descartamos la mitad derecha y llamamos recursivamente al algoritmo solo en el **subarreglo izquierdo**.
        
    - Si `k > pos`, el elemento buscado es mayor que el pivote. Descartamos la mitad izquierda y llamamos recursivamente al algoritmo en el **subarreglo derecho** (ajustando el valor de $k$ restándole los elementos descartados y el pivote).
**2. Propuesta de Algoritmo (Pseudocódigo):**
``` Pseudocode
Función Quickselect(arreglo, k):
    Si el arreglo tiene 1 solo elemento:
        Retornar arreglo[0]
        
    1. Elegir un pivote aleatorio en el arreglo.
    2. Particionar el arreglo alrededor del pivote.
       (Sea 'pos' el índice final del pivote tras la partición).
       
    3. Si k == pos:
        Retornar arreglo[pos]
    4. Si k < pos:
        Retornar Quickselect(arreglo_izquierdo, k)
    5. Si k > pos:
        Retornar Quickselect(arreglo_derecho, k - pos - 1)
```
**3. Análisis de Complejidad:**

- **Caso Promedio:** La complejidad temporal es **$O(n)$** (lineal). Al descartar aproximadamente la mitad del arreglo en cada llamada recursiva, el trabajo total es proporcional a la suma de la serie geométrica $n + \frac{n}{2} + \frac{n}{4} \dots \approx 2n$, lo que resulta en $O(n)$.
    
- **Peor de los Casos:** La complejidad temporal es **$O(n^2)$** (cuadrática). Esto ocurre si sistemáticamente se elige un mal pivote (como el máximo o el mínimo), reduciendo el tamaño del problema en solo un elemento por llamada. Sin embargo, al implementar la selección de un **pivote aleatorio**, la probabilidad de caer en el peor de los casos es estadísticamente insignificante.

---
## Pregunta 5
En el problema de kuapsack (mochila) sin repetición, al aplicar programación dinámica se utiliza una matriz, la cual, si se revisa por columnas puede existir muchas repetición de los valores que se van generando
¿Es posible, reducir de alguna manera el tamaño de la matriz? Explica tu respuesta ya sea positiva o negativa. Usa un ejemplo
### Respuesta
Es posible reducir el espacio en memoria de una matriz bidimensional $O(n \cdot W)$ a un solo arreglo unidimensional de tamaño $O(W)$.
- **Fundamento:** Para calcular los valores de la fila actual, el algoritmo solo necesita consultar los datos de la fila inmediatamente anterior ($i-1$). No requiere almacenar todo el historial de objetos procesados.
- **La Estrategia Clave:** El arreglo unidimensional se debe recorrer y actualizar estrictamente de **derecha a izquierda** (desde la capacidad máxima $W$ hasta $0$).
- **¿Por qué en reversa?:** Al calcular el valor para una capacidad $w$, la fórmula necesita consultar el valor "viejo" de una capacidad menor ($w - peso_i$), que se encuentra a su izquierda. Si actualizáramos de izquierda a derecha, el valor en $w - peso_i$ ya habría sido modificado en ese mismo turno, lo que provocaría contar el mismo objeto más de una vez (violando la regla de "sin repetición"). Al ir de derecha a izquierda, garantizamos que los valores de la izquierda permanezcan intactos hasta que los necesitemos.
**Fórmula de Recurrencia Optimizada:**
$$M[w] = \max(M[w], M[w - peso_i] + valor_i)$$

**Análisis de Complejidad:**
- **Temporal:** Se mantiene en $O(n \cdot W)$ porque el número de cálculos es el mismo.
    
- **Espacial:** Se reduce drásticamente de $O(n \cdot W)$ a **$O(W)$**.

---
## Pregunta 6
¿Cuál es el concepto principal que se debe cumplir para decir que una solución usa divide para vencer?
### Respuesta
**Respuesta directa:** El concepto principal y condición obligatoria que se debe cumplir es que **el problema original pueda dividirse en subproblemas más pequeños del mismo tipo, y que estos subproblemas sean mutuamente independientes (no se solapen).**

**Desglose para el examen (Los 3 Pilares):** Para afirmar que una solución usa "Divide y Vencerás", debe cumplir estrictamente esta secuencia:

1. **Dividir (Divide):** Fraccionar el problema en dos o más subproblemas más pequeños e independientes.
    
2. **Vencer (Conquer):** Resolver estos subproblemas de forma recursiva. (Si el subproblema es lo suficientemente pequeño, se resuelve directamente como un "caso base").
    
3. **Combinar (Combine):** Juntar las soluciones de esos subproblemas para construir la solución del problema original.
    

_(Nota clave para diferenciar: Si los subproblemas se solapan o repiten cálculos, ya no es Divide y Vencerás puro, sino que requiere Programación Dinámica)._

---
## Pregunta 7
Considera el algoritmo de la subsecuencia incremental mas larga LIS, sobre un arreglo por ejemplo: si la secuencia es {4,6,2,8,3,9,4,5}, la subsecuencia sería: {4,6,8,9}. Explica que modificaciones podrías hacer al algoritmo si quisieras encontrar la subsecuencia incremental más larga en una matriz, dado que la subsecuencia se define en un recorrido de la matriz por filas. Calcular su complejidad O
![[Problema2.11.11.2025.excalidraw|300]]
### Respuesta
**Análisis del problema:** El enunciado indica que el recorrido es "por filas". Esto significa leer la matriz de izquierda a derecha, bajando fila por fila (orden _row-major_). Al hacer esto, la matriz bidimensional de tamaño $F \times C$ (Filas $\times$ Columnas) se comporta exactamente igual que un arreglo unidimensional de tamaño $N$, donde $N = F \cdot C$.

**Modificaciones propuestas al algoritmo:**

Tienes dos formas de plantear la modificación (puedes poner ambas para demostrar dominio):

1. **Modificación Física (Aplanamiento):** * **Paso previo:** Recorrer la matriz por filas y copiar todos sus elementos en un nuevo arreglo unidimensional normal de tamaño $F \cdot C$.
    
    - **Paso final:** Ejecutar el algoritmo LIS clásico sin ninguna alteración sobre este nuevo arreglo.
        
2. **Modificación Lógica (Mapeo de Índices - Más elegante, no gasta memoria extra):**
    
    - En lugar de anidar bucles de la forma `for(i=0..F)` y `for(j=0..C)`, modificamos el LIS clásico usando un solo índice $k$ que vaya desde $0$ hasta $(F \cdot C) - 1$.
        
    - Para consultar el valor en la matriz, mapeamos el índice unidimensional a coordenadas 2D usando matemáticas simples:
        
        - `fila = k / C` (División entera)
            
        - `columna = k % C` (Módulo)
            
    - Aplicamos la lógica normal de LIS (Programación Dinámica o Búsqueda Binaria) usando esos mapeos.
        

**Cálculo de la Complejidad $O$:**

Sustituimos la variable de tamaño tradicional $N$ por el tamaño total de la matriz $(F \cdot C)$. La complejidad dependerá de la versión del algoritmo LIS que decidas usar:

- **Versión Clásica (Programación Dinámica):**
    
    - El LIS clásico tiene complejidad $O(N^2)$.
        
    - **Complejidad adaptada:** **$O((F \cdot C)^2)$** * **Versión Optimizada (Programación Dinámica + Búsqueda Binaria):**
        
    - El LIS optimizado tiene complejidad $O(N \log N)$.
        
    - **Complejidad adaptada:** **$O(F \cdot C \cdot \log(F \cdot C))$**
        

_(Tip para el examen: Menciona la versión de $O(N \log N)$ para demostrar que conoces la versión más eficiente del algoritmo)._

---
## Pregunta 8
En algoritmos voraces se dice que se debe tener tres funciones para lograr definir de manera correcta una solución. Describe estas tres funciones. Como dato: una de las funciones a las que se hace referencia es la selección del "mejor" candidato.
### Respuesta
Para que un algoritmo voraz esté correctamente definido y pueda construir una solución paso a paso, se apoya en un conjunto de candidatos y utiliza estrictamente **tres funciones de control**:

1. **Función de Selección (El "mejor" candidato):**
    
    - **Descripción:** Es la encargada de elegir, en cada paso, al elemento del conjunto de candidatos que parezca más prometedor o beneficioso en ese instante local.
        
    - **Criterio:** Utiliza una heurística voraz (por ejemplo: el de mayor valor, el de menor peso, el más corto, etc.). Una vez seleccionado un candidato, esta decisión es definitiva y nunca se cambia ni se reconsidera.
        
2. **Función de Factibilidad (Viabilidad):**
    
    - **Descripción:** Comprueba si el candidato seleccionado por la función anterior puede ser incorporado a la solución parcial sin violar ninguna de las restricciones del problema.
        
    - **Acción:** Si el candidato es factible, se añade permanentemente a la solución. Si no es factible (por ejemplo, si excede el peso máximo de una mochila o genera un ciclo en un grafo), se descarta por completo y nunca se vuelve a evaluar.
        
3. **Función de Solución (Criterio de parada):**
    
    - **Descripción:** Se encarga de evaluar en cada iteración si la solución parcial actual ya es completa y resuelve el problema en su totalidad.
        
    - **Acción:** Determina si el algoritmo ha alcanzado su objetivo (por ejemplo, haber cubierto un costo total, haber conectado todos los nodos o haberse quedado sin candidatos válidos) para detener la ejecución y retornar el resultado.

---
## Pregunta 9
Considera el problema del fraccionamiento de dinero, desarrolla una solución con programación dinámica que permita resolver el problema de manera eficiente.
### Respuesta
El problema del fraccionamiento de dinero (dar el cambio con el mínimo número de monedas) falla frecuentemente si se usa un enfoque voraz con ciertos sistemas monetarios. La **Programación Dinámica** asegura una solución óptima global y eficiente para cualquier combinación de monedas.

**1. Planteamiento de la Ecuación de Recurrencia:**

Definimos $M[w]$ como la cantidad mínima de monedas necesarias para pagar un valor exacto $w$. Si disponemos de un conjunto de denominaciones de monedas $C = \{c_1, c_2, \dots, c_n\}$, la relación matemática se formaliza así:

$$M[w] = \begin{cases} 0 & \text{si } w = 0 \\ \min_{i: c_i \le w} \{ M[w - c_i] + 1 \} & \text{si } w > 0 \end{cases}$$

Si para un valor $w$ no es posible dar cambio con las monedas disponibles, el valor se define como infinito ($\infty$).

**2. Algoritmo Eficiente (Enfoque Bottom-Up):**
```
Función CambiarDinero(Monto_Total, Monedas):
    1. Crear un arreglo 'M' de tamaño (Monto_Total + 1)
    2. Inicializar M[0] = 0
    3. Llenar el resto del arreglo M con un valor infinito (∞)

    4. Para w desde 1 hasta Monto_Total:
        Para cada moneda 'c' en el conjunto de Monedas:
            Si c <= w:
                M[w] = mínimo(M[w], M[w - c] + 1)
                
    5. Retornar M[Monto_Total]
```
**3. Análisis de Complejidad:**

- **Complejidad Temporal:** **$O(V \cdot n)$**, donde $V$ es el monto total a fraccionar y $n$ es la cantidad de denominaciones de monedas disponibles. Esto es sumamente eficiente en comparación con el enfoque recursivo puro, el cual tiene una complejidad exponencial.
    
- **Complejidad Espacial:** **$O(V)$**, ya que solo requerimos un arreglo unidimensional de tamaño equivalente al valor total para almacenar las subsoluciones calculadas.

---
## Pregunta 10
El problema de la sumatoria máxima de una subsecuencia o subarreglo contiguo, el problema te da una lista de números (generalmente mezclando positivos y negativos) y te pide encontrar un bloque de elementos contiguos cuya suma sea la mayor posible
### Respuesta
Para una lista [3, -4, 5, -2, 6]
Haciendo el recuento final de lo que guardó la memoria del algoritmo en cada paso, los resultados quedan así: 
* Elemento `3` ➡️ Suma actual: 3 | Máximo global: 3 
* Elemento `-4` ➡️ Suma actual: -1 | Máximo global: 3 
* Elemento `5` ➡️ Suma actual: 5 (Aquí se reinició la racha) | Máximo global: 5 
* Elemento `-2` ➡️ Suma actual: 3 | Máximo global: 5 
* Elemento `6` ➡️ Suma actual: 9 | Máximo global: 9
El valor máximo absoluto que se registró en todo el proceso fue **9**, el cual corresponde a la subsecuencia contigua `[5, -2, 6]`. La regla matemática (o ecuación de recurrencia) de la Programación Dinámica para este algoritmo (llamado Algoritmo de Kadane) se formaliza de la siguiente manera: $$S_i = \max(A_i, S_{i-1} + A_i)$$ Donde $A_i$ es el número en la posición actual y $S_{i-1}$ es la suma acumulada que traías de la posición anterior.

---
# Simulacro

## Pregunta 1
Tienes una mochila que soporta exactamente **15 kg**. Encuentras tres tipos de polvo precioso (recuerda que el polvo se puede fraccionar y llevar la cantidad exacta que quieras):

- **Oro:** Hay 10 kg en total, y ese montón vale $60.
    
- **Plata:** Hay 5 kg en total, y ese montón vale $40.
    
- **Platino:** Hay 8 kg en total, y ese montón vale $50.
    

Para maximizar el valor dentro de tu mochila: ¿Qué estrategia (Exhaustiva, Divide y Vencerás, Avara o Dinámica) es la ideal aquí, y qué pequeño cálculo harías primero con esos números para decidir qué polvo meter primero a la mochila?
### Respuesta
usaría un algoritmo avaro/voráz para saber que estoy guardando, cual es su precio de lo que tengo en la mochila y que es lo siguiente que puedo agregar, primero para saber exactamanete cuanto cuesta cada kg de polvo, voy a dividir el precio entre kg ya sabiendo su precio por kg puedo saber que cada kg de oro equivale a 6, cada kg de plata equivale a 8 y cada kg de platino equivale a 6.25, gracias a esto, se que la plata es el que cuesta más entonces ese será el primer monto que agregaré, seguidamente agregaré los 8 kg de platino y al finalizar lo que se pueda de oro que sería 2kg llevandome un total de $102

>[!NOTE] Nota curiosa para tu examen
> Este problema clásico se llama la "Mochila Fraccional". Como es _polvo_ y puedes partirlo, el algoritmo avaro funciona perfecto y te garantiza la ganancia máxima. Si fueran _lingotes de oro_ enteros (que no puedes partir y tienes que decidir si llevas el lingote completo o lo dejas), el algoritmo avaro fallaría y ¡ahí sí necesitarías usar Programación Dinámica!

## Pregunta 2
Imagina que en el examen te dan el número `839472` y te piden comprobar si es divisible entre 11 utilizando la estrategia de **Divide y Vencerás**.

Tus apuntes dicen que un número grande se puede "reducir" dividiéndolo y sumando partes hasta que queden máximo dos dígitos.

Para empezar a resolver este subproblema: ¿Cómo separarías o agruparías los dígitos del número `839472` en tu _primer paso_ de división, sabiendo que la regla dice que debes tomar fragmentos desde la posición menos significativa (es decir, desde la derecha)?

### Respuesta
**Solución paso a paso (Divide y Vencerás - Divisibilidad entre 11):**

1. **Primera División:** Tomamos el número `839472` y lo dividimos en subproblemas de dos dígitos desde la posición menos significativa (derecha): `72`, `94` y `83`.
    
2. **Primera Reducción (Combinar):** Sumamos los bloques obtenidos:
    
    $83 + 94 + 72 = 249$
    
3. **Llamada recursiva (Nueva División):** Como el resultado `249` tiene más de 2 dígitos, no hemos llegado al caso base. Volvemos a dividir de derecha a izquierda: `49` y `02` (o simplemente `2`).
    
4. **Segunda Reducción:** Sumamos los nuevos bloques:
    
    $2 + 49 = 51$
    
1. **Evaluación del Caso Base:** El número se ha reducido a `51` (dos dígitos). Según la regla del algoritmo, para que sea divisible entre 11, sus dos dígitos deben ser exactamente iguales. Como $5 \neq 1$, concluimos que el número original `839472` **no es divisible entre 11**.

## Pregunta 3
Imagina que tienes una barra de metal de 4 metros y esta tabla de precios en el mercado:

- Pedazo de 1m: $2
    
- Pedazo de 2m: $5
    
- Pedazo de 3m: $8
    
- Barra entera de 4m: $9
    

Si estás utilizando Programación Dinámica para encontrar la ganancia máxima, tu algoritmo empezará a explorar cortes. Cuando el algoritmo calcule por primera vez cuál es la ganancia máxima que se le puede sacar a un trozo pequeño de **2 metros**... ¿Qué hará inmediatamente después con esa respuesta y por qué esto es la clave para que el algoritmo sea tan rápido resolviendo la barra de 4 metros?
### Respuesta
esto trabajara como un arbol, donde tendremos que comparar cada precio, si empezamos por el arbol de un pedazo de 2m que a su vez es la hoja de un arbol de 3m y de 4m, entonces comparamos con cual gano más con la barra de 2m sin cortes o cortando 2 barras de 1 m, ganaria 5 a 4 la barra de 2m, ahora comparamos con los demás, por ejemplo en el arbol de 3m, sabiendo ya el resultado de 2m contra 2 de 1m que es lo que me conviene mas cortaar la barra de 3 m en 2m y 1m que equivale a 7 o la barra sin cortar que equivale a 8, y así tambien con la barra de 4 que conviene cortar 2 barras de 2m equivalentes a 10 o 1 de 1m y otra de 3m equivalente a 10 o la barra entera de 4m equivalente a 9

