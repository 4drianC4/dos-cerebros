---
origen: ia
estado: pendiente_revision_humana
perfil: estudio
materia: algoritmos
tipo: soluciones
ejecucion: 20261126T132925-5463afde
fuentes: ["Humano/Materias/Algoritmos/Draws/1.Correctitud/0.Ejercicios.excalidraw.md", "Humano/Materias/Algoritmos/Teoria/1. Correctitud.md", "Humano/Materias/Algoritmos/examenesPasados/PP/Algoritmos Avanzados/While y While.md", "Humano/Materias/Algoritmos/examenesPasados/PP/Algoritmos Avanzados/Ejercicio Recursivo.md", "Humano/Materias/Algoritmos/Practica para parciales/Practica segundo parcial/Problemas Resueltos.md", "Humano/Materias/Algoritmos/Practica para parciales/Practica tercer parcial/Grafos.md", "Humano/Materias/Algoritmos/Practica para parciales/Practica tercer parcial/MapaConceptualGrafos.canvas", "Humano/Materias/Algoritmos/Practica para parciales/Practica tercer parcial/2. Cadenas.md", "Humano/Materias/Algoritmos/Teoria/10.1 String Matching.md", "Humano/Materias/Algoritmos/Practica para parciales/Practica tercer parcial/4. Flujos Máximos y el Método de Ford-Fulkerson en Redes de Transporte.md", "Humano/Materias/Algoritmos/Practica para parciales/Practica tercer parcial/5. Informe de Briefing Fundamentos y Aplicación de la Programación Lineal.md", "Humano/Materias/Algoritmos/Practica para parciales/Practica tercer parcial/7. Geometría Computacional Fundamentos, Algoritmos y Aplicaciones.md"]
tags: [dos-cerebros, ia, soluciones, algoritmos]
---
# Algoritmos Avanzados · Simulacro · Soluciones

> [!warning] Propuesta de IA
> Pendiente de revisión humana. No sustituye las fuentes ni acredita dominio.

[[Humano/Estudio/algoritmos/Algoritmos - Mapa de estudio|Mapa de estudio]] · [[Humano/Estudio/algoritmos/Simulacros/Algoritmos - Simulacro|Simulacro]]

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

## Fuentes originales

- [[Humano/Materias/Algoritmos/Draws/1.Correctitud/0.Ejercicios.excalidraw]]
- [[Humano/Materias/Algoritmos/Teoria/1. Correctitud]]
- [[Humano/Materias/Algoritmos/examenesPasados/PP/Algoritmos Avanzados/While y While]]
- [[Humano/Materias/Algoritmos/examenesPasados/PP/Algoritmos Avanzados/Ejercicio Recursivo]]
- [[Humano/Materias/Algoritmos/Practica para parciales/Practica segundo parcial/Problemas Resueltos]]
- [[Humano/Materias/Algoritmos/Practica para parciales/Practica tercer parcial/Grafos]]
- [[Humano/Materias/Algoritmos/Practica para parciales/Practica tercer parcial/MapaConceptualGrafos.canvas]]
- [[Humano/Materias/Algoritmos/Practica para parciales/Practica tercer parcial/2. Cadenas]]
- [[Humano/Materias/Algoritmos/Teoria/10.1 String Matching]]
- [[Humano/Materias/Algoritmos/Practica para parciales/Practica tercer parcial/4. Flujos Máximos y el Método de Ford-Fulkerson en Redes de Transporte]]
- [[Humano/Materias/Algoritmos/Practica para parciales/Practica tercer parcial/5. Informe de Briefing Fundamentos y Aplicación de la Programación Lineal]]
- [[Humano/Materias/Algoritmos/Practica para parciales/Practica tercer parcial/7. Geometría Computacional Fundamentos, Algoritmos y Aplicaciones]]

## Retroalimentación

Crea un comentario con `./estudiar.sh comentar`. Los comentarios se conservan fuera de esta nota para no perderlos al regenerar.
