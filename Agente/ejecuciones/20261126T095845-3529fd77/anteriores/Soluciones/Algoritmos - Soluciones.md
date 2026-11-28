---
origen: ia
estado: pendiente_revision_humana
perfil: estudio
materia: algoritmos
tipo: soluciones
ejecucion: 20261126T095829-8ac05c97
fuentes: ["Humano/Materias/Algoritmos/Draws/1.Correctitud/0.Ejercicios.excalidraw.md", "Humano/Materias/Algoritmos/Practica para parciales/Practica primer parcial/Drawing 2026-04-20 11.54.40.excalidraw.md", "Humano/Materias/Algoritmos/Teoria/1. Correctitud.md", "Humano/Materias/Algoritmos/examenesPasados/PP/Algoritmos Avanzados/For y For.md", "Humano/Materias/Algoritmos/examenesPasados/PP/Algoritmos Avanzados/Ejercicio Recursivo.md", "Humano/Materias/Algoritmos/examenesPasados/PP/Algoritmos Avanzados/While y For.md", "Humano/Materias/Algoritmos/examenesPasados/PP/Algoritmos Avanzados/While y While.md", "Humano/Materias/Algoritmos/Teoria/8. Búsquedas y Ordenamiento.md", "Humano/Materias/Algoritmos/Teoria/9.1 Busqueda Exaustiva.md", "Humano/Materias/Algoritmos/Teoria/9.2 Divide para vencer.md", "Humano/Materias/Algoritmos/Teoria/9.3 Algoritmos Avaros (Greedy Algorithms).md", "Humano/Materias/Algoritmos/Teoria/9.4 Programación Dinámica.md", "Humano/Materias/Algoritmos/Practica para parciales/Practica segundo parcial/Problemas Resueltos.md", "Humano/Materias/Algoritmos/Practica para parciales/Practica segundo parcial/Problema2.11.11.2025.excalidraw.md", "Humano/Materias/Algoritmos/Practica para parciales/Practica tercer parcial/Grafos.md", "Humano/Materias/Algoritmos/Practica para parciales/Practica tercer parcial/1. Guía de Estudio de Grafos.md", "Humano/Materias/Algoritmos/Practica para parciales/Practica tercer parcial/MapaConceptualGrafos.canvas", "Humano/Materias/Algoritmos/Practica para parciales/Practica tercer parcial/2. Cadenas.md", "Humano/Materias/Algoritmos/Teoria/10.1 String Matching.md", "Humano/Materias/Algoritmos/Practica para parciales/Practica tercer parcial/MapaConceptualCadenas.excalidraw.md", "Humano/Materias/Algoritmos/Practica para parciales/Practica tercer parcial/3. Optimización Estratégica de Capacidades mediante el Teorema Max-Flujo Min-Cut.md", "Humano/Materias/Algoritmos/Practica para parciales/Practica tercer parcial/4. Flujos Máximos y el Método de Ford-Fulkerson en Redes de Transporte.md", "Humano/Materias/Algoritmos/Practica para parciales/Practica tercer parcial/5. Informe de Briefing Fundamentos y Aplicación de la Programación Lineal.md", "Humano/Materias/Algoritmos/Practica para parciales/Practica tercer parcial/6. Guía de Estudio Fundamentos de la Programación Lineal.md", "Humano/Materias/Algoritmos/Practica para parciales/Practica tercer parcial/7. Geometría Computacional Fundamentos, Algoritmos y Aplicaciones.md"]
tags: [dos-cerebros, ia, soluciones, algoritmos]
---
# Soluciones de práctica y simulacro

> [!warning] Propuesta de IA
> Pendiente de revisión humana. No sustituye las fuentes ni acredita dominio.

[[Humano/Estudio/algoritmos/Algoritmos - Mapa de estudio|Mapa de estudio]] · [[Humano/Estudio/algoritmos/Observaciones/Algoritmos - Observaciones|Observaciones]] · [[Humano/Estudio/algoritmos/Practicas/Algoritmos - Práctica|Práctica]] · [[Humano/Estudio/algoritmos/Simulacros/Algoritmos - Simulacro|Simulacro]]

# Uso y procedencia
Abrir después del intento. Resoluciones generadas por IA, pendientes de revisión humana. Cuando una solución desarrolla datos nuevos, es una aplicación propuesta de conceptos de la fuente, no una transcripción de una respuesta original. Las correcciones conceptuales que exceden el respaldo se identifican como **Propuesta de IA pendiente de contrastar**. Los encabezados siguientes son destinos internos de los enlaces de preguntas; el controlador deberá conservarlos o resolver sus enlaces al publicar.

# Solucion P1
Propuesta de contratos sobre enteros matemáticos con valores iniciales x=A e y=B:
- Suma: Q exige s=A+B. S: s←x+y; retornar s. En máquina, P debe asegurar que entradas y suma son representables.
- División real: P incluye B≠0; Q matemático, c=A/B. Una implementación de punto flotante necesita una especificación de precisión; no debe prometer igualdad real exacta sin condiciones.
- División entera: **Propuesta de IA pendiente de contrastar**, adoptar división euclidiana con B>0: Q exige A=Bq+r y 0≤r<B. Si solo se devuelve q, el resto puede ser una condición existencial. La fuente no fija esta convención ni la de signos.
- Intercambio: Q exige x=B e y=A. S: auxiliar←x; x←y; y←auxiliar.
- Ordenar dos: Q exige x≤y y multiconjunto {x,y}={A,B}; si x>y, intercambiar.
- Ordenar tres: Q exige a≤b≤c y multiconjunto {a,b,c}={A,B,C}. Una solución es comparar e intercambiar (a,b), después (b,c) y finalmente (a,b).

El multiconjunto preserva valores repetidos, algo que una mera igualdad de conjuntos no expresa adecuadamente. Esta formalización es propuesta de IA a partir de los ejercicios, no recuperación de fórmulas visuales. Rúbrica, 4 puntos: dominios y representación 1; contratos completos 2; proceso justificado 1. [[Humano/Materias/Algoritmos/Draws/1.Correctitud/0.Ejercicios.excalidraw]]

# Solucion P2
**Evidencia original:** raíz entera siempre posible y, a la vez, existencia solo para cuadrados A·A. **Propuesta de IA pendiente de contrastar:** raíz exacta: P exige x positivo y cuadrado perfecto; Q exige r≥0, r entero y r²=x. Raíz inferior: para x entero no negativo, Q exige r≥0 y r²≤x<(r+1)². Falta decidir qué problema pretendía el dibujo. [[Humano/Materias/Algoritmos/Draws/1.Correctitud/0.Ejercicios.excalidraw]]

Para el mínimo, **desarrollo propuesto por IA**: P: n≥1 y A[0..n−1] existe y es comparable. Q: resultado m pertenece a la secuencia y m≤A[j] para todo j. S: m←A[0]; i←1; mientras i<n: si A[i]<m, m←A[i]; i←i+1; retornar m. Invariante: 1≤i≤n y m es el mínimo de A[0..i−1]. Inicialización: el prefijo de un elemento tiene mínimo A[0]. Conservación: comparar el siguiente valor produce el mínimo del prefijo ampliado. Salida: i=n cubre la secuencia. Terminación: n−i es entero no negativo y disminuye en cada vuelta. No se afirma que esta demostración estuviera dibujada en la fuente. Rúbrica: ambigüedad 1; contrato/proceso del mínimo 1; invariante 1; terminación 1. [[Humano/Materias/Algoritmos/Practica para parciales/Practica primer parcial/Drawing 2026-04-20 11.54.40.excalidraw]] [[Humano/Materias/Algoritmos/Teoria/1. Correctitud#Lógica de Hoare]]

# Solucion P3
a) El cuerpo interno se ejecuta 2n−i+1 veces. Sumando i=1..n: Σ(2n−i+1)=n(2n+1)−n(n+1)/2=(3n²+n)/2. Con el modelo completo del documento: T_interno=12n−6i+7 y T=9n²+5n+1, O(n²). El número de cuerpos y el costo de todas las instrucciones son cantidades distintas. [[Humano/Materias/Algoritmos/examenesPasados/PP/Algoritmos Avanzados/For y For]]

b) Para n potencia de dos, T(n)=2^kT(n/2^k)+10(2^k−1); con k=log₂n y T(1)=5 se obtiene 15n−10. Maestro: a=b=2, f(n)=Θ(1), log₂2=1, caso 1, Θ(n). [[Humano/Materias/Algoritmos/examenesPasados/PP/Algoritmos Avanzados/Ejercicio Recursivo#Método de Sustitución]] [[Humano/Materias/Algoritmos/examenesPasados/PP/Algoritmos Avanzados/Ejercicio Recursivo#Teorema Maestro]]

c) Los tamaños son n₀,2n₀,…,2^(k−1)n₀, por lo que se suma una progresión geométrica en lugar de multiplicar por un cuerpo fijo. La fuente da T=3(k+1)+4n₀(2^k−1)+1 y sustituye 2^k n₀=m. **Propuesta de IA pendiente de contrastar:** usar k=⌈log₂(m/n₀)⌉ cuando 0<n₀<m; k=0 si n₀≥m. La igualdad con m solo vale en casos especiales. Rúbrica: sumatoria 1; recurrencia 1; costo variable 1; supuestos 1. [[Humano/Materias/Algoritmos/examenesPasados/PP/Algoritmos Avanzados/While y For]]

# Solucion P4
Secuencial no requiere orden y tiene peor caso O(n); binaria requiere orden y se beneficia del acceso directo para lograr O(log n) en el modelo usual. No basta contar comparaciones si acceder al centro exige recorrer una lista. Intercalación: comparar primeras posiciones y consumir el menor produce [1,2,3,4,8,9]. La fuente respalda ese mecanismo de combinación. [[Humano/Materias/Algoritmos/Teoria/8. Búsquedas y Ordenamiento#Tipo de búsquedas]] [[Humano/Materias/Algoritmos/Teoria/9.2 Divide para vencer#Pregunta]]

**Propuesta de IA pendiente de contrastar:** frente al original «Mergesort requiere cantidad par», siete elementos pueden dividirse en tres y cuatro, ordenar ambas partes y fusionar. Frente al original «Quicksort tiene complejidad logarítmica», distinguir altura y costo total; el trabajo de particiones equilibradas conduce a O(n log n), y el peor caso a O(n²). [[Humano/Materias/Algoritmos/Teoria/8. Búsquedas y Ordenamiento#Métodos rápidos]]

Montículo mínimo: insertar al final por niveles y subir mientras se viole padre≤hijo. Para eliminar la raíz, reemplazarla con el último elemento y descender intercambiando con el menor hijo hasta restaurar orden. Se preserva la forma completa por niveles. Rúbrica: búsqueda 1; fusión 1; correcciones rotuladas 1; montículo 1. [[Humano/Materias/Algoritmos/Teoria/8. Búsquedas y Ordenamiento#Montículo Hipsort]]

# Solucion P5
Fuerza bruta: recorrer combinaciones del candado 000..999. Backtracking: construir una solución de Sudoku y retroceder al violar restricciones. Divide para vencer: partir MergeSort y combinar sublistas ordenadas. Voraz: para cambio de 42, comenzar con 25 por ser la mayor moneda admisible; la aplicación repetida da 25+10+5+1+1. Dinámica: guardar valores de Fibonacci para no recalcular subproblemas.

En el esquema voraz: selección escoge candidato local; factibilidad verifica restricciones; solución verifica finalización. Elegir la mayor moneda admisible no prueba por sí mismo optimalidad para toda denominación. **Propuesta de IA pendiente de contrastar:** ni ausencia de memoria define a todo voraz ni memoria garantiza que una recurrencia dinámica sea correcta; estas son precisiones frente a las generalizaciones del banco. Rúbrica: distinguir estrategias 2; funciones 1; límites de garantía 1. [[Humano/Materias/Algoritmos/Teoria/9.1 Busqueda Exaustiva#Variantes clave]] [[Humano/Materias/Algoritmos/Teoria/9.2 Divide para vencer#Concepto principal:]] [[Humano/Materias/Algoritmos/Teoria/9.3 Algoritmos Avaros (Greedy Algorithms)#Pregunta]] [[Humano/Materias/Algoritmos/Teoria/9.4 Programación Dinámica#Pregunta]] [[Humano/Materias/Algoritmos/Practica para parciales/Practica segundo parcial/Problemas Resueltos#Pregunta 3]] [[Humano/Materias/Algoritmos/Practica para parciales/Practica segundo parcial/Problemas Resueltos#Pregunta 8]]

# Solucion P6
Separar ocho monedas en grupos de tres, tres y dos. Pesar los grupos de tres: si hay desequilibrio, la falsa está en el grupo liviano; si hay equilibrio, en el grupo de dos. Con tres sospechosas, pesar una contra otra: desequilibrio identifica la más liviana y equilibrio señala la tercera. Con dos, compararlas. Son dos pesadas como máximo. Una sola pesada tiene tres resultados y no distingue ocho identidades; de ahí la cota informativa. La generalización registrada es ⌈log₃n⌉, con exactamente una falsa, dirección de diferencia conocida y todas las demás iguales. [[Humano/Materias/Algoritmos/Practica para parciales/Practica segundo parcial/Problemas Resueltos#Pregunta 2]]

Aplicación propuesta de Quickselect: tercer menor equivale a k=2 con índices desde cero. Pivote 5 sobre [7,2,9,1,5]: partición válida [2,1],5,[7,9]; hay dos valores menores, así que 5 ocupa pos=2 y es la respuesta. La fuente da O(n) promedio y O(n²) peor caso. **Propuesta de IA pendiente de contrastar:** no toda partición elimina media secuencia, y aleatorizar no suprime el peor caso. Rúbrica: pesadas 1; condiciones/cota 1; traza 1; complejidad matizada 1. [[Humano/Materias/Algoritmos/Practica para parciales/Practica segundo parcial/Problemas Resueltos#Pregunta 4]]

# Solucion P7
Top-down parte del problema completo y reutiliza resultados calculados recursivamente; bottom-up construye desde bases en orden de dependencias. [[Humano/Materias/Algoritmos/Practica para parciales/Practica segundo parcial/Problemas Resueltos#Pregunta 1]]

Mochila, aplicación propuesta: comenzar M=[0,0,0,0,0]. Para el único objeto (peso 2, valor 3), recorrer w=4,3,2 deja [0,0,3,3,3]. En cambio, de izquierda a derecha, al llegar a w=4 se usa M[2]=3 ya modificado y se obtiene 6, contando dos veces el objeto. La actualización correcta usa la información anterior de M[w−peso]. Tiempo O(nW), espacio O(W). [[Humano/Materias/Algoritmos/Practica para parciales/Practica segundo parcial/Problemas Resueltos#Pregunta 5]]

Cambio: M[0]=0; demás ∞; para cada w>0, M[w]=min_{c≤w}(M[w−c]+1). Si todos los candidatos son imposibles, queda ∞. Recorrer importes crecientes y denominaciones; tiempo O(Vn), espacio O(V). [[Humano/Materias/Algoritmos/Practica para parciales/Practica segundo parcial/Problemas Resueltos#Pregunta 9]]

Barra: óptimos para longitudes 0,1,2,3,4 son 0,2,5,8,10. Para longitud 4: máximo de 2+8,5+5,8+2 y 9, que es 10. Guardar cada óptimo evita repetir sus cálculos. La tabla es desarrollo de IA sobre los precios de la fuente. Rúbrica: enfoques 1; mochila y dirección 1; cambio 1; barra y reutilización 1. [[Humano/Materias/Algoritmos/Practica para parciales/Practica segundo parcial/Problemas Resueltos#Simulacro]]

# Solucion P8
Secuencia por filas: [2,4,1,8,5,2,7,0,1,5,9,8,7,9,1,2]. Una subsecuencia propuesta es [2,4,5,7,8,9], posiciones 1,2,5,7,12,14 contando desde uno. Es creciente y respeta el recorrido; no se afirma que sea el marcado del dibujo. [[Humano/Materias/Algoritmos/Practica para parciales/Practica segundo parcial/Problema2.11.11.2025.excalidraw]]

**Desarrollo de IA pendiente de revisión:** para demostrar maximalidad, calcular d[i]=1+max{d[j]:j<i y A[j]<A[i]}, con máximo vacío igual a 0. Se obtiene d=[1,2,1,3,3,2,4,1,2,3,5,5,4,6,2,3]; máximo 6. Este cálculo no fue extraído visualmente. La adaptación de tamaños da O((FC)²) para dinámica clásica u O(FC log(FC)) con la versión optimizada. [[Humano/Materias/Algoritmos/Practica para parciales/Practica segundo parcial/Problemas Resueltos#Pregunta 7]]

Kadane exige contigüidad: para [3,−4,5,−2,6], las mejores sumas que terminan en cada posición son [3,−1,5,3,9]. El máximo es 9, en [5,−2,6]. LIS permite saltar posiciones y optimiza longitud creciente, no suma contigua. Rúbrica: aplanamiento/posiciones 1; justificación de máximo 1; complejidad 1; distinción con Kadane 1. [[Humano/Materias/Algoritmos/Practica para parciales/Practica segundo parcial/Problemas Resueltos#Pregunta 10]]

# Solucion P9
BFS: sin pesos o con igual costo positivo por arista; cola FIFO y niveles. Dijkstra: cola de prioridad por distancia y extracción del mínimo; el texto dice positivos. Bellman-Ford: actualización de todas las aristas |V|−1 veces; canvas agrega ausencia de ciclos negativos. DAG: DFS para obtener orden topológico y procesamiento de distancias en ese orden. En los métodos de origen único, distancia del origen 0 y demás ∞; BFS identifica vecinos no descubiertos y les asigna distancia actual+1. [[Humano/Materias/Algoritmos/Practica para parciales/Practica tercer parcial/Grafos]] [[Humano/Materias/Algoritmos/Practica para parciales/Practica tercer parcial/1. Guía de Estudio de Grafos#Cuestionario de Repaso]] [[Humano/Materias/Algoritmos/Practica para parciales/Practica tercer parcial/MapaConceptualGrafos.canvas]]

**Propuesta de IA pendiente de contrastar:** Dijkstra admite también pesos cero. La razón habitual de |V|−1 es que un camino simple tiene como máximo ese número de aristas; con las hipótesis pertinentes basta propagar mejoras hasta esa longitud. Un ciclo negativo alcanzable puede hacer disminuir sin límite el costo hacia nodos afectados. En DAG no basta con visitar mediante DFS: es necesario usar el orden para actualizar distancias. Rúbrica: selección 1; estructuras/inicialización 1; pasadas 1; condiciones negativas 1.

# Solucion P10
ABRA es prefijo de ABRACADABRA y DABRA es su sufijo desde la posición 7. En TRIE, cama y camino comparten c→a→m y se separan después; una palabra finaliza en un nodo marcado aunque existan descendientes. El terminador evita que un sufijo sea prefijo de otro; debe precisarse su carácter especial y la convención para n. Compactar sustituye cadenas de un solo hijo por aristas con etiquetas más largas. En el intervalo de posiciones 1..4 del arreglo de sufijos para patrón a, el conteo es 4−1+1=4. [[Humano/Materias/Algoritmos/Practica para parciales/Practica tercer parcial/2. Cadenas#1. Los Ladrillos del Lenguaje: Prefijos y Sufijos]] [[Humano/Materias/Algoritmos/Practica para parciales/Practica tercer parcial/2. Cadenas#2. El TRIE: El Diccionario de Prefijos Compartidos]] [[Humano/Materias/Algoritmos/Practica para parciales/Practica tercer parcial/2. Cadenas#5. Adaptaciones y Evolución: Tries Compactos y Arreglos de Sufijos]]

Inocente: desplazar y comparar; Rabin-Karp: filtrar mediante hashes, con posibles colisiones; autómata: estados y transiciones; KMP: arreglo de prefijos PI según el mapa. El paquete no recupera todas sus tablas ni respalda las frases de saltos fijos o 23 caracteres. Para amorosa/morosa se necesita precisar operaciones y costos. **Ejemplo propuesto por IA, condicionado:** si borrar, insertar y sustituir cuestan una unidad, borrar la primera a basta y la diferencia de longitudes exige al menos una operación; distancia 1. Ese costo unitario no está fijado por la nota original. Rúbrica: piezas/TRIE 1; sufijos/conteo 1; métodos 1; límites y edición condicionada 1. [[Humano/Materias/Algoritmos/Teoria/10.1 String Matching]] [[Humano/Materias/Algoritmos/Practica para parciales/Practica tercer parcial/MapaConceptualCadenas.excalidraw]]

# Solucion P11
Capacidad limita el flujo por arista; conservación equilibra entrada y salida en nodos intermedios. La red residual representa posibilidades de aumentar o cancelar flujo. Para el camino 7,3,5, el cuello es min(7,3,5)=3. Aumentar 3 consume esa capacidad en cada arista y habilita o incrementa la capacidad inversa correspondiente, que permite deshacer una decisión previa. Un corte separa fuente y sumidero y suma capacidades de S a T. Un flujo factible cuyo valor iguala la capacidad de un corte queda certificado como máximo y ese corte como mínimo. [[Humano/Materias/Algoritmos/Practica para parciales/Practica tercer parcial/4. Flujos Máximos y el Método de Ford-Fulkerson en Redes de Transporte#4. Análisis de la Red Residual y Caminos de Aumento]] [[Humano/Materias/Algoritmos/Practica para parciales/Practica tercer parcial/4. Flujos Máximos y el Método de Ford-Fulkerson en Redes de Transporte#5. Teorema de Flujo Máximo y Corte Mínimo]]

**Propuesta de IA pendiente de contrastar:** las fórmulas originales mezclan convenciones: si f(u,v) y f(v,u) fueran ambas no negativas y opuestas, serían ambas cero. Usar flujos no negativos sobre aristas originales con residuales inversas explícitas, o una formulación coherente de flujo neto antisimétrico. Rúbrica: definiciones 1; aumento 1; certificado 1; compatibilidad de convenciones 1. [[Humano/Materias/Algoritmos/Practica para parciales/Practica tercer parcial/3. Optimización Estratégica de Capacidades mediante el Teorema Max-Flujo Min-Cut#2. Marco Normativo de los Flujos: Restricciones y Leyes de Conservación]]

# Solucion P12
Con x₁,x₂≥0 y las restricciones ≤, los vértices propuestos para evaluación son (0,0), (500,0), (375,250), (0,500). Sus valores de z son 0,2000,2750,2500. Máximo 2750 en (375,250); mínimo 0 en (0,0), coincidentes con los resultados del material. La intersección se obtiene restando las restricciones activas: 2x₂=500, por lo que x₂=250 y x₁=375. Simplex se describe conceptualmente como pasar a un vértice vecino que mejore el objetivo. La enumeración de vértices es desarrollo de IA sobre el modelo. [[Humano/Materias/Algoritmos/Practica para parciales/Practica tercer parcial/5. Informe de Briefing Fundamentos y Aplicación de la Programación Lineal#Casos Prácticos y Resultados de Optimización]] [[Humano/Materias/Algoritmos/Practica para parciales/Practica tercer parcial/5. Informe de Briefing Fundamentos y Aplicación de la Programación Lineal#El Método Simplex]]

**Propuesta de IA pendiente de contrastar:** frente a «no factible» del ejemplo 6, (1000,0) satisface las dos restricciones ≥; todos los puntos (t,0) con t≥750 también las satisfacen, y z=4t crece sin límite. Hay región factible, pero no máximo finito. La guía repite la interpretación de región vacía, que no concuerda con estas desigualdades. [[Humano/Materias/Algoritmos/Practica para parciales/Practica tercer parcial/6. Guía de Estudio Fundamentos de la Programación Lineal#Clave de Respuestas]]

Aplicación geométrica: AB=4; determinante de AB=(4,0) y AC=(0,3) igual a 12; área ½·12=6. **Propuesta de IA pendiente de contrastar sobre convención:** giro AB→AC antihorario en ejes usuales; esto debe distinguirse de la frase original «P1 horario respecto de P2». La combinación convexa usa un mismo α∈[0,1] para ambas coordenadas. Una recta es ilimitada; un segmento exige además pertenencia entre extremos. Graham Scan ordena respecto de un pivote y mantiene candidatos en pila usando giros; falta en el texto la condición exacta de desapilado y desempate del pivote. Tipos de problemas: selección, construcción, decisión y consulta. Rúbrica: modelo/óptimos 1; no acotación rotulada 1; cálculo geométrico 1; definiciones y límites 1. [[Humano/Materias/Algoritmos/Practica para parciales/Practica tercer parcial/7. Geometría Computacional Fundamentos, Algoritmos y Aplicaciones#1.2. El Producto Cruzado y Orientación]] [[Humano/Materias/Algoritmos/Practica para parciales/Practica tercer parcial/7. Geometría Computacional Fundamentos, Algoritmos y Aplicaciones#2. Líneas y Segmentos]] [[Humano/Materias/Algoritmos/Practica para parciales/Practica tercer parcial/7. Geometría Computacional Fundamentos, Algoritmos y Aplicaciones#5. Algoritmos y Resolución de Problemas]]

# Solucion S1
**Formalización propuesta por IA:** P: a=A,b=B,c=C, todos enteros representables y comparables. Q: a≤b≤c y multiconjunto {a,b,c}={A,B,C}. S: si a>b, intercambiar a,b; si b>c, intercambiar b,c; si a>b, intercambiar a,b. Usar auxiliar para cada intercambio.

Justificación: tras la primera comparación, a≤b. Tras la segunda, c es un máximo de los tres: si hubo intercambio, recibe el antiguo b que era ≥a; si no, ya era ≥b≥a. La tercera ordena los dos restantes sin superar c. Cada intercambio preserva el multiconjunto. Termina porque solo ejecuta tres condicionales y un número finito de asignaciones. No requiere sumas; así evita desbordamientos de técnicas de intercambio aritmético. Esta prueba no es una transcripción visual. Rúbrica: P/Q y multiplicidades 7; tres comparaciones correctas 6; preservación y orden 5; representación 2. [[Humano/Materias/Algoritmos/Draws/1.Correctitud/0.Ejercicios.excalidraw]] [[Humano/Materias/Algoritmos/Teoria/1. Correctitud#Lógica de Hoare]]

# Solucion S2
Para cada i=0..n−1, el cuerpo interno se ejecuta n−i veces. Total Σ(i=0..n−1)(n−i)=n(n+1)/2. Bajo costo unitario fijo, Θ(n²). En el modelo detallado de la fuente, T=(9n²+35n+10)/2. Se presupone aritmética de costo constante; un análisis con enteros de precisión arbitraria necesitaría otro modelo. [[Humano/Materias/Algoritmos/examenesPasados/PP/Algoritmos Avanzados/While y While]]

La recurrencia se expande a 2^kT(n/2^k)+10(2^k−1); k=log₂n produce 15n−10 y Θ(n). Rúbrica: límites y suma 5; simplificación/orden 4; recurrencia 4; hipótesis 2. [[Humano/Materias/Algoritmos/examenesPasados/PP/Algoritmos Avanzados/Ejercicio Recursivo#Método de Sustitución]]

# Solucion S3
Densidades: plata 40/5=8; platino 50/8=6.25; oro 60/10=6. Tomar plata 5 kg, platino 8 kg y oro 2 kg ocupa 15 y vale 40+50+12=102. La fuente respalda la elección voraz para el modelo fraccional. En objetos indivisibles, elegir por densidad puede impedir una combinación mejor; la propia fuente distingue ambos problemas. Para mochila 0/1, almacenar M[0..W] y actualizar w descendente con M[w]=max(M[w],M[w−peso_i]+valor_i) si cabe el objeto. Así se consulta el estado de la fila anterior; el recorrido ascendente puede contar el objeto repetidamente. Tiempo O(nW), memoria O(W). Rúbrica: densidades/selección/valor 6; indivisibilidad y garantías 4; arreglo, transición y sentido 5. [[Humano/Materias/Algoritmos/Practica para parciales/Practica segundo parcial/Problemas Resueltos#Simulacro]] [[Humano/Materias/Algoritmos/Practica para parciales/Practica segundo parcial/Problemas Resueltos#Pregunta 5]]

# Solucion S4
Sin pesos: BFS con cola y niveles. Pesos no negativos: Dijkstra con prioridad por distancia; **Propuesta de IA pendiente de contrastar:** incluir cero amplía el «positivos» del texto. Pesos negativos sin ciclos negativos que afecten las rutas: Bellman-Ford con |V|−1 pasadas; la condición de ciclos aparece en el canvas. DAG: orden topológico obtenido mediante DFS y cálculo en ese orden. Origen a 0 y demás a ∞; BFS añade uno al descubrir un vecino. [[Humano/Materias/Algoritmos/Practica para parciales/Practica tercer parcial/Grafos]] [[Humano/Materias/Algoritmos/Practica para parciales/Practica tercer parcial/MapaConceptualGrafos.canvas]]

En el arreglo de sufijos, localizar el primer y último sufijo que empiezan con a. El ejemplo entrega posiciones 1 y 4: 4−1+1=4 ocurrencias. En Rabin-Karp, actualizar hash de ventana y comparar con el hash del patrón filtra candidatos; una igualdad de hashes puede ser colisión y debe verificarse para confirmar una coincidencia exacta. El texto distingue recorrido de hashes O(n) y peor caso O(nm). Rúbrica: métodos/condiciones 8; estructuras/inicialización 4; intervalo y conteo 4; colisiones/verificación/costos 4. [[Humano/Materias/Algoritmos/Practica para parciales/Practica tercer parcial/2. Cadenas#5. Adaptaciones y Evolución: Tries Compactos y Arreglos de Sufijos]] [[Humano/Materias/Algoritmos/Teoria/10.1 String Matching#Rabin-Karp]]

# Solucion S5
Escenario a: el teorema permite concluir flujo máximo 19 y corte mínimo 19 cuando el flujo es factible y el corte está correctamente calculado. En el escenario residual separado, el cuello es min(6,2,5)=2; ese es el aumento a lo largo de todo el camino. No sería coherente atribuir un camino residual aumentante al mismo flujo que ya quedó certificado máximo. [[Humano/Materias/Algoritmos/Practica para parciales/Practica tercer parcial/4. Flujos Máximos y el Método de Ford-Fulkerson en Redes de Transporte#5. Teorema de Flujo Máximo y Corte Mínimo]] [[Humano/Materias/Algoritmos/Practica para parciales/Practica tercer parcial/4. Flujos Máximos y el Método de Ford-Fulkerson en Redes de Transporte#4. Análisis de la Red Residual y Caminos de Aumento]]

Escenario b: **Propuesta de IA pendiente de contrastar**, frente a la etiqueta original «no LP factible»: tomando x₂=0 y x₁=t≥750 se cumplen 2t≥1000 y 2t≥1500. El objetivo 4t aumenta indefinidamente. Es factible y no acotado para maximizar; no existe óptimo finito. Rúbrica: certificado y condiciones 5; mínimo residual 3; testigo factible y familia no acotada, con corrección rotulada 7. [[Humano/Materias/Algoritmos/Practica para parciales/Practica tercer parcial/5. Informe de Briefing Fundamentos y Aplicación de la Programación Lineal#Casos Prácticos y Resultados de Optimización]]

# Solucion S6
Aplicación de las fórmulas entregadas: área por determinante = ½|4·3|=6. Lados 3,4,5; semiperímetro s=6; Herón=√(6·3·2·1)=6. AB×AC=12. **Propuesta de IA pendiente de contrastar sobre convención:** el giro AB→AC es antihorario en ejes usuales; la fuente habla de posición de P1 respecto de P2 y debe mantenerse esa referencia explícita. Rotación de B=(4,0) por π/2: (4cos(π/2),4sin(π/2))=(0,4). [[Humano/Materias/Algoritmos/Practica para parciales/Practica tercer parcial/7. Geometría Computacional Fundamentos, Algoritmos y Aplicaciones#1.1. Relaciones y Operaciones entre Puntos]] [[Humano/Materias/Algoritmos/Practica para parciales/Practica tercer parcial/7. Geometría Computacional Fundamentos, Algoritmos y Aplicaciones#1.2. El Producto Cruzado y Orientación]] [[Humano/Materias/Algoritmos/Practica para parciales/Practica tercer parcial/7. Geometría Computacional Fundamentos, Algoritmos y Aplicaciones#3.1. Triángulos y Círculos]]

Graham Scan selecciona pivote, ordena por ángulo, elimina colineales más cercanos según el esquema de la fuente y mantiene candidatos en una pila. Los giros permiten descartar candidatos incompatibles con la envolvente; faltan convención precisa de giro aceptado, regla de desapilado y desempate del punto inicial. No se completa como si esos detalles fueran texto docente recuperado. Rúbrica: dos áreas 6; signo y referencia 3; rotación 3; estructura y límites de Graham Scan 3. [[Humano/Materias/Algoritmos/Practica para parciales/Practica tercer parcial/7. Geometría Computacional Fundamentos, Algoritmos y Aplicaciones#5.2. Algoritmo Graham Scan]]

# Revisión posterior
Registrar por separado: respuesta producida, coincidencia con fuente, corrección propuesta y aceptación humana. La puntuación de estas rúbricas es una autoevaluación sugerida; no equivale a calificación docente ni demuestra mejora educativa.

## Fuentes originales

- [[Humano/Materias/Algoritmos/Draws/1.Correctitud/0.Ejercicios.excalidraw]]
- [[Humano/Materias/Algoritmos/Practica para parciales/Practica primer parcial/Drawing 2026-04-20 11.54.40.excalidraw]]
- [[Humano/Materias/Algoritmos/Teoria/1. Correctitud]]
- [[Humano/Materias/Algoritmos/examenesPasados/PP/Algoritmos Avanzados/For y For]]
- [[Humano/Materias/Algoritmos/examenesPasados/PP/Algoritmos Avanzados/Ejercicio Recursivo]]
- [[Humano/Materias/Algoritmos/examenesPasados/PP/Algoritmos Avanzados/While y For]]
- [[Humano/Materias/Algoritmos/examenesPasados/PP/Algoritmos Avanzados/While y While]]
- [[Humano/Materias/Algoritmos/Teoria/8. Búsquedas y Ordenamiento]]
- [[Humano/Materias/Algoritmos/Teoria/9.1 Busqueda Exaustiva]]
- [[Humano/Materias/Algoritmos/Teoria/9.2 Divide para vencer]]
- [[Humano/Materias/Algoritmos/Teoria/9.3 Algoritmos Avaros (Greedy Algorithms)]]
- [[Humano/Materias/Algoritmos/Teoria/9.4 Programación Dinámica]]
- [[Humano/Materias/Algoritmos/Practica para parciales/Practica segundo parcial/Problemas Resueltos]]
- [[Humano/Materias/Algoritmos/Practica para parciales/Practica segundo parcial/Problema2.11.11.2025.excalidraw]]
- [[Humano/Materias/Algoritmos/Practica para parciales/Practica tercer parcial/Grafos]]
- [[Humano/Materias/Algoritmos/Practica para parciales/Practica tercer parcial/1. Guía de Estudio de Grafos]]
- [[Humano/Materias/Algoritmos/Practica para parciales/Practica tercer parcial/MapaConceptualGrafos.canvas]]
- [[Humano/Materias/Algoritmos/Practica para parciales/Practica tercer parcial/2. Cadenas]]
- [[Humano/Materias/Algoritmos/Teoria/10.1 String Matching]]
- [[Humano/Materias/Algoritmos/Practica para parciales/Practica tercer parcial/MapaConceptualCadenas.excalidraw]]
- [[Humano/Materias/Algoritmos/Practica para parciales/Practica tercer parcial/3. Optimización Estratégica de Capacidades mediante el Teorema Max-Flujo Min-Cut]]
- [[Humano/Materias/Algoritmos/Practica para parciales/Practica tercer parcial/4. Flujos Máximos y el Método de Ford-Fulkerson en Redes de Transporte]]
- [[Humano/Materias/Algoritmos/Practica para parciales/Practica tercer parcial/5. Informe de Briefing Fundamentos y Aplicación de la Programación Lineal]]
- [[Humano/Materias/Algoritmos/Practica para parciales/Practica tercer parcial/6. Guía de Estudio Fundamentos de la Programación Lineal]]
- [[Humano/Materias/Algoritmos/Practica para parciales/Practica tercer parcial/7. Geometría Computacional Fundamentos, Algoritmos y Aplicaciones]]

## Retroalimentación

Crea un comentario con `./estudiar.sh comentar`. Los comentarios se conservan fuera de esta nota para no perderlos al regenerar.

## Fuentes originales

- [[Humano/Materias/Algoritmos/Draws/1.Correctitud/0.Ejercicios.excalidraw]]
- [[Humano/Materias/Algoritmos/Practica para parciales/Practica primer parcial/Drawing 2026-04-20 11.54.40.excalidraw]]
- [[Humano/Materias/Algoritmos/Teoria/1. Correctitud]]
- [[Humano/Materias/Algoritmos/examenesPasados/PP/Algoritmos Avanzados/For y For]]
- [[Humano/Materias/Algoritmos/examenesPasados/PP/Algoritmos Avanzados/Ejercicio Recursivo]]
- [[Humano/Materias/Algoritmos/examenesPasados/PP/Algoritmos Avanzados/While y For]]
- [[Humano/Materias/Algoritmos/examenesPasados/PP/Algoritmos Avanzados/While y While]]
- [[Humano/Materias/Algoritmos/Teoria/8. Búsquedas y Ordenamiento]]
- [[Humano/Materias/Algoritmos/Teoria/9.1 Busqueda Exaustiva]]
- [[Humano/Materias/Algoritmos/Teoria/9.2 Divide para vencer]]
- [[Humano/Materias/Algoritmos/Teoria/9.3 Algoritmos Avaros (Greedy Algorithms)]]
- [[Humano/Materias/Algoritmos/Teoria/9.4 Programación Dinámica]]
- [[Humano/Materias/Algoritmos/Practica para parciales/Practica segundo parcial/Problemas Resueltos]]
- [[Humano/Materias/Algoritmos/Practica para parciales/Practica segundo parcial/Problema2.11.11.2025.excalidraw]]
- [[Humano/Materias/Algoritmos/Practica para parciales/Practica tercer parcial/Grafos]]
- [[Humano/Materias/Algoritmos/Practica para parciales/Practica tercer parcial/1. Guía de Estudio de Grafos]]
- [[Humano/Materias/Algoritmos/Practica para parciales/Practica tercer parcial/MapaConceptualGrafos.canvas]]
- [[Humano/Materias/Algoritmos/Practica para parciales/Practica tercer parcial/2. Cadenas]]
- [[Humano/Materias/Algoritmos/Teoria/10.1 String Matching]]
- [[Humano/Materias/Algoritmos/Practica para parciales/Practica tercer parcial/MapaConceptualCadenas.excalidraw]]
- [[Humano/Materias/Algoritmos/Practica para parciales/Practica tercer parcial/3. Optimización Estratégica de Capacidades mediante el Teorema Max-Flujo Min-Cut]]
- [[Humano/Materias/Algoritmos/Practica para parciales/Practica tercer parcial/4. Flujos Máximos y el Método de Ford-Fulkerson en Redes de Transporte]]
- [[Humano/Materias/Algoritmos/Practica para parciales/Practica tercer parcial/5. Informe de Briefing Fundamentos y Aplicación de la Programación Lineal]]
- [[Humano/Materias/Algoritmos/Practica para parciales/Practica tercer parcial/6. Guía de Estudio Fundamentos de la Programación Lineal]]
- [[Humano/Materias/Algoritmos/Practica para parciales/Practica tercer parcial/7. Geometría Computacional Fundamentos, Algoritmos y Aplicaciones]]

## Retroalimentación

Crea un comentario con `./estudiar.sh comentar`. Los comentarios se conservan fuera de esta nota para no perderlos al regenerar.
