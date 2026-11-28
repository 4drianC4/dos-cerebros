---
origen: ia
estado: pendiente_revision_humana
perfil: estudio
materia: algoritmos
tipo: practica
ejecucion: 20261109T023016-f51531f1
tags: [dos-cerebros, ia, practica]
---
# Práctica de recuperación, explicación y aplicación

> [!warning] Propuesta de IA
> Pendiente de revisión humana. No sustituye las fuentes ni acredita dominio.

[[Humano/Estudio/algoritmos/00 - Mapa de estudio|Mapa de estudio]]

[[Humano/Estudio/algoritmos/Apuntes/curso-integrado|Apuntes]] · [[Humano/Estudio/algoritmos/Observaciones/curso-integrado|Observaciones]] · [[Humano/Estudio/algoritmos/Simulacros/curso-integrado|Simulacros]] · [[Humano/Estudio/algoritmos/Soluciones/curso-integrado|Soluciones]]

# Instrucciones
Actividad generada por el sistema, pendiente de revisión humana. Resolver primero sin consultar el compendio; luego contrastar con las fuentes y registrar dudas. Cada actividad vale 4 puntos: 1 por supuestos y definiciones, 2 por desarrollo y 1 por justificación o límites. Total: 48 puntos. No se incluyen respuestas. Los enlaces de solución identifican secciones del producto generado «Soluciones de práctica y simulacro»; no son rutas de fuentes originales.

# P1. Contratos básicos
Para suma, división entera, división real, intercambio y ordenamiento de dos y tres enteros, escribir P y Q usando A,B,C como valores iniciales. Elegir uno y proponer S. Declarar rangos de máquina y conservación de valores cuando corresponda. Criterio específico: Q debe expresar el resultado completo y P debe justificar las operaciones. [Abrir después del intento](#solucion-p1).

Fuente: [[Material/Carrera/Algoritmos/Draws/1.Correctitud/0.Ejercicios.excalidraw]].

# P2. Ambigüedad de raíz y mínimo
Explicar las dos interpretaciones posibles de «raíz cuadrada entera» y qué dato falta para escoger. Después, para hallar el mínimo de n valores, plantear P,Q,S, un invariante y un argumento de terminación. Criterio específico: separar la formulación del problema de su implementación y no atribuir al dibujo fórmulas no extraídas. [Abrir después del intento](#solucion-p2).

Fuentes: [[Material/Carrera/Algoritmos/Draws/1.Correctitud/0.Ejercicios.excalidraw]]; [[Material/Carrera/Algoritmos/Practica para parciales/Practica primer parcial/Drawing 2026-04-20 11.54.40.excalidraw]].

# P3. Conteo y recurrencias
a) Derivar una sumatoria para i=1..n y j=i..2n con cuerpo res=res+i·j. b) Analizar T(1)=5 y T(n)=2T(n/2)+10 por sustitución y Maestro. c) Para while(n<m) que duplica n y ejecuta un for de i=1 mientras i<n, explicar por qué el costo interno no es constante entre vueltas. Criterio específico: distinguir costo exacto, modelo de operaciones y orden asintótico. [Abrir después del intento](#solucion-p3).

Fuentes: [[Material/Carrera/Algoritmos/examenesPasados/PP/Algoritmos Avanzados/For y For]]; [[Material/Carrera/Algoritmos/examenesPasados/PP/Algoritmos Avanzados/Ejercicio Recursivo]]; [[Material/Carrera/Algoritmos/examenesPasados/PP/Algoritmos Avanzados/While y For]].

# P4. Búsqueda y ordenamiento
Comparar búsqueda secuencial y binaria considerando orden y acceso a datos. Intercalar [1,4,9] y [2,3,8]. Explicar qué cambia si Mergesort recibe siete elementos. Describir inserción y eliminación en el montículo mínimo del material. Criterio específico: no confundir altura recursiva y costo total; identificar afirmaciones que requieren contraste. [Abrir después del intento](#solucion-p4).

Fuentes: [[Material/Carrera/Algoritmos/Teoria/8. Búsquedas y Ordenamiento]]; [[Material/Carrera/Algoritmos/Teoria/9.2 Divide para vencer#Pregunta]].

# P5. Estrategias
Diferenciar fuerza bruta, backtracking, divide para vencer, voraz y dinámica. Usar candado, Sudoku, MergeSort, cambio de 42 con 25/10/5/1 y Fibonacci como ejemplos. Explicar selección, factibilidad y solución en el esquema voraz. Criterio específico: justificar cada elección y evitar garantías universales sin supuestos. [Abrir después del intento](#solucion-p5).

Fuentes: [[Material/Carrera/Algoritmos/Teoria/9.1 Busqueda Exaustiva]]; [[Material/Carrera/Algoritmos/Teoria/9.2 Divide para vencer]]; [[Material/Carrera/Algoritmos/Teoria/9.3 Algoritmos Avaros (Greedy Algorithms)]]; [[Material/Carrera/Algoritmos/Teoria/9.4 Programación Dinámica]]; [[Material/Carrera/Algoritmos/Practica para parciales/Practica segundo parcial/Problemas Resueltos#Pregunta 8]].

# P6. Monedas y selección
Resolver el problema de ocho monedas con una más liviana y explicar condiciones de generalización. Después, describir Quickselect para el tercer menor de [7,2,9,1,5], declarando la convención de k y trazando una partición elegida. Criterio específico: justificar ramas, tamaños restantes y complejidad esperada frente a peor caso. [Abrir después del intento](#solucion-p6).

Fuente: [[Material/Carrera/Algoritmos/Practica para parciales/Practica segundo parcial/Problemas Resueltos#Exámenes Pasados]].

# P7. Dinámica y memoria
Comparar top-down y bottom-up. Para mochila 0/1 con un único objeto de peso 2 y valor 3, capacidad 4, mostrar por qué el sentido de actualización importa. Formular cambio mínimo y explicar cómo representar montos imposibles. Resolver corte de barra de longitud 4 con precios 2,5,8,9. Criterio específico: definir estado, base, transición y orden de cálculo. [Abrir después del intento](#solucion-p7).

Fuente: [[Material/Carrera/Algoritmos/Practica para parciales/Practica segundo parcial/Problemas Resueltos]].

# P8. LIS y contigüidad
Aplanar por filas la matriz [2,4,1,8;5,2,7,0;1,5,9,8;7,9,1,2]. Proponer una subsecuencia estrictamente creciente de seis elementos e indicar posiciones. Explicar cómo comprobar que es máxima. Comparar este problema con el subarreglo contiguo máximo de [3,−4,5,−2,6]. Criterio específico: distinguir orden de recorrido, crecimiento estricto y contigüidad; no afirmar haber recuperado el marcado visual. [Abrir después del intento](#solucion-p8).

Fuentes: [[Material/Carrera/Algoritmos/Practica para parciales/Practica segundo parcial/Problema2.11.11.2025.excalidraw]]; [[Material/Carrera/Algoritmos/Practica para parciales/Practica segundo parcial/Problemas Resueltos#Pregunta 7]]; [[Material/Carrera/Algoritmos/Practica para parciales/Practica segundo parcial/Problemas Resueltos#Pregunta 10]].

# P9. Caminos
Crear una tabla para BFS, Dijkstra, Bellman-Ford y caminos en DAG: hipótesis, estructura u orden de procesamiento, inicialización y limitaciones. Explicar qué aporta |V|−1 y qué problema introduce un ciclo negativo. Criterio específico: distinguir texto respaldado y precisiones propuestas por IA. [Abrir después del intento](#solucion-p9).

Fuentes: [[Material/Carrera/Algoritmos/Practica para parciales/Practica tercer parcial/1. Guía de Estudio de Grafos#Cuestionario de Repaso]]; [[Material/Carrera/Algoritmos/Practica para parciales/Practica tercer parcial/Grafos]]; [[Material/Carrera/Algoritmos/Practica para parciales/Practica tercer parcial/MapaConceptualGrafos.canvas]].

# P10. Cadenas
Definir prefijo y sufijo con ABRACADABRA; representar las ramas compartidas de cama/camino; explicar final de palabra, terminador y compactación. Para ababaca, contar ocurrencias de a a partir de un intervalo del arreglo de sufijos. Comparar inocente, Rabin-Karp, autómata y KMP e identificar información faltante para calcular edición entre amorosa y morosa. Criterio específico: no convertir cotas contradictorias ni dibujos ausentes en hechos verificados. [Abrir después del intento](#solucion-p10).

Fuentes: [[Material/Carrera/Algoritmos/Practica para parciales/Practica tercer parcial/2. Cadenas]]; [[Material/Carrera/Algoritmos/Teoria/10.1 String Matching]]; [[Material/Carrera/Algoritmos/Practica para parciales/Practica tercer parcial/MapaConceptualCadenas.excalidraw]].

# P11. Flujos
Definir capacidad, conservación, red residual, camino de aumento y corte. Para un camino residual con capacidades 7,3,5, indicar cómo determinar el aumento y qué representa la arista inversa. Explicar una certificación de optimalidad y revisar compatibilidad entre no negatividad y antisimetría para todo par. Criterio específico: usar una convención coherente y distinguir flujo factible de máximo. [Abrir después del intento](#solucion-p11).

Fuentes: [[Material/Carrera/Algoritmos/Practica para parciales/Practica tercer parcial/3. Optimización Estratégica de Capacidades mediante el Teorema Max-Flujo Min-Cut]]; [[Material/Carrera/Algoritmos/Practica para parciales/Practica tercer parcial/4. Flujos Máximos y el Método de Ford-Fulkerson en Redes de Transporte]].

# P12. Programación lineal y geometría
a) Formular y resolver gráficamente el ejemplo z=4x₁+5x₂ con las dos restricciones ≤ del material, declarando no negatividad. Comparar maximización y minimización; explicar el movimiento conceptual de Simplex. b) Examinar si las restricciones ≥ producen región vacía o una maximización no acotada. c) Para A=(0,0), B=(4,0), C=(0,3), calcular distancia AB, orientación A→B→C y área. Explicar combinación convexa, diferencias recta/segmento, Graham Scan y tipos de problemas geométricos. Criterio específico: justificar factibilidad y convenciones; rotular correcciones no respaldadas. [Abrir después del intento](#solucion-p12).

Fuentes: [[Material/Carrera/Algoritmos/Practica para parciales/Practica tercer parcial/5. Informe de Briefing Fundamentos y Aplicación de la Programación Lineal]]; [[Material/Carrera/Algoritmos/Practica para parciales/Practica tercer parcial/6. Guía de Estudio Fundamentos de la Programación Lineal]]; [[Material/Carrera/Algoritmos/Practica para parciales/Practica tercer parcial/7. Geometría Computacional Fundamentos, Algoritmos y Aplicaciones]]; [[Material/Carrera/Algoritmos/Practica para parciales/Practica tercer parcial/8. Guía de Estudio Geometría Computacional]].

## Fuentes registradas

- [[Material/Carrera/Algoritmos/Draws/1.Correctitud/0.Ejercicios.excalidraw]]
- [[Material/Carrera/Algoritmos/Practica para parciales/Practica primer parcial/Drawing 2026-04-20 11.54.40.excalidraw]]
- [[Material/Carrera/Algoritmos/examenesPasados/PP/Algoritmos Avanzados/For y For]]
- [[Material/Carrera/Algoritmos/examenesPasados/PP/Algoritmos Avanzados/Ejercicio Recursivo]]
- [[Material/Carrera/Algoritmos/examenesPasados/PP/Algoritmos Avanzados/While y For]]
- [[Material/Carrera/Algoritmos/Teoria/8. Búsquedas y Ordenamiento]]
- [[Material/Carrera/Algoritmos/Teoria/9.1 Busqueda Exaustiva]]
- [[Material/Carrera/Algoritmos/Teoria/9.2 Divide para vencer]]
- [[Material/Carrera/Algoritmos/Teoria/9.3 Algoritmos Avaros (Greedy Algorithms)]]
- [[Material/Carrera/Algoritmos/Teoria/9.4 Programación Dinámica]]
- [[Material/Carrera/Algoritmos/Practica para parciales/Practica segundo parcial/Problemas Resueltos]]
- [[Material/Carrera/Algoritmos/Practica para parciales/Practica segundo parcial/Problema2.11.11.2025.excalidraw]]
- [[Material/Carrera/Algoritmos/Practica para parciales/Practica tercer parcial/1. Guía de Estudio de Grafos]]
- [[Material/Carrera/Algoritmos/Practica para parciales/Practica tercer parcial/Grafos]]
- [[Material/Carrera/Algoritmos/Practica para parciales/Practica tercer parcial/MapaConceptualGrafos.canvas]]
- [[Material/Carrera/Algoritmos/Practica para parciales/Practica tercer parcial/2. Cadenas]]
- [[Material/Carrera/Algoritmos/Teoria/10.1 String Matching]]
- [[Material/Carrera/Algoritmos/Practica para parciales/Practica tercer parcial/MapaConceptualCadenas.excalidraw]]
- [[Material/Carrera/Algoritmos/Practica para parciales/Practica tercer parcial/3. Optimización Estratégica de Capacidades mediante el Teorema Max-Flujo Min-Cut]]
- [[Material/Carrera/Algoritmos/Practica para parciales/Practica tercer parcial/4. Flujos Máximos y el Método de Ford-Fulkerson en Redes de Transporte]]
- [[Material/Carrera/Algoritmos/Practica para parciales/Practica tercer parcial/5. Informe de Briefing Fundamentos y Aplicación de la Programación Lineal]]
- [[Material/Carrera/Algoritmos/Practica para parciales/Practica tercer parcial/6. Guía de Estudio Fundamentos de la Programación Lineal]]
- [[Material/Carrera/Algoritmos/Practica para parciales/Practica tercer parcial/7. Geometría Computacional Fundamentos, Algoritmos y Aplicaciones]]
- [[Material/Carrera/Algoritmos/Practica para parciales/Practica tercer parcial/8. Guía de Estudio Geometría Computacional]]

## Retroalimentación

Crea un comentario con el script `comentar`. Los comentarios se conservan fuera de esta nota para no perderlos al regenerar.
