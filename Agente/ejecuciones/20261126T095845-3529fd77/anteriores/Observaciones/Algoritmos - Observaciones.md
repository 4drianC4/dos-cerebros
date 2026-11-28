---
origen: ia
estado: pendiente_revision_humana
perfil: estudio
materia: algoritmos
tipo: observaciones
ejecucion: 20261126T095829-8ac05c97
fuentes: ["Humano/Materias/Algoritmos/Draws/1.Correctitud/0.Ejercicios.excalidraw.md", "Humano/Materias/Algoritmos/Teoria/1. Correctitud.md", "Humano/Materias/Algoritmos/examenesPasados/PP/Algoritmos Avanzados/While y For.md", "Humano/Materias/Algoritmos/Draws/analisis de algoritmos.excalidraw.md", "Humano/Materias/Algoritmos/examenesPasados/PP/Algoritmos Avanzados/Ejercicio Recursivo.md", "Humano/Materias/Algoritmos/Teoria/8. Búsquedas y Ordenamiento.md", "Humano/Materias/Algoritmos/Practica para parciales/Practica segundo parcial/Problemas Resueltos.md", "Humano/Materias/Algoritmos/Practica para parciales/Practica segundo parcial/Problema2.11.11.2025.excalidraw.md", "Humano/Materias/Algoritmos/Practica para parciales/Practica tercer parcial/1. Guía de Estudio de Grafos.md", "Humano/Materias/Algoritmos/Practica para parciales/Practica tercer parcial/Grafos.md", "Humano/Materias/Algoritmos/Practica para parciales/Practica tercer parcial/MapaConceptualGrafos.canvas", "Humano/Materias/Algoritmos/Practica para parciales/Practica tercer parcial/2. Cadenas.md", "Humano/Materias/Algoritmos/Practica para parciales/Practica tercer parcial/MapaConceptualCadenas.excalidraw.md", "Humano/Materias/Algoritmos/Teoria/10.1 String Matching.md", "Humano/Materias/Algoritmos/Practica para parciales/Practica tercer parcial/3. Optimización Estratégica de Capacidades mediante el Teorema Max-Flujo Min-Cut.md", "Humano/Materias/Algoritmos/Practica para parciales/Practica tercer parcial/4. Flujos Máximos y el Método de Ford-Fulkerson en Redes de Transporte.md", "Humano/Materias/Algoritmos/Practica para parciales/Practica tercer parcial/5. Informe de Briefing Fundamentos y Aplicación de la Programación Lineal.md", "Humano/Materias/Algoritmos/Practica para parciales/Practica tercer parcial/6. Guía de Estudio Fundamentos de la Programación Lineal.md", "Humano/Materias/Algoritmos/Practica para parciales/Practica tercer parcial/7. Geometría Computacional Fundamentos, Algoritmos y Aplicaciones.md", "Humano/Materias/Algoritmos/Practica para parciales/Practica tercer parcial/8. Guía de Estudio Geometría Computacional.md", "Humano/Materias/Algoritmos/Teoria/11.1 Geometría computacional.md"]
tags: [dos-cerebros, ia, observaciones, algoritmos]
---
# Observaciones de fidelidad, contradicciones y estudio

> [!warning] Propuesta de IA
> Pendiente de revisión humana. No sustituye las fuentes ni acredita dominio.

[[Humano/Estudio/algoritmos/Algoritmos - Mapa de estudio|Mapa de estudio]] · [[Humano/Estudio/algoritmos/Practicas/Algoritmos - Práctica|Práctica]] · [[Humano/Estudio/algoritmos/Simulacros/Algoritmos - Simulacro|Simulacro]] · [[Humano/Estudio/algoritmos/Soluciones/Algoritmos - Soluciones|Soluciones]]

# Estado de revisión
Estas observaciones son generación de IA sobre fuentes preexistentes de autoría no verificada. «Evidencia» identifica texto entregado; las correcciones que exceden ese respaldo se rotulan expresamente. No se modifican originales ni se declara aceptación humana.

# 1. Fuente principal y contratos
**Evidencia:** la raíz cuadrada se pide entera, positiva y siempre existente; también se afirma que solo A·A tiene raíz cuadrada entera. No es posible elegir una interpretación única con la extracción. [[Humano/Materias/Algoritmos/Draws/1.Correctitud/0.Ejercicios.excalidraw]]

**Propuesta de IA pendiente de contrastar:** separar dos contratos: raíz exacta, restringiendo x a cuadrados perfectos; o raíz entera inferior, que admite cualquier entero no negativo y exige r²≤x<(r+1)². La asignación r=sqrt(x) a un entero no especifica por sí misma representación, redondeo ni exactitud.

**Evidencia:** aparecen Z, N explicado como «Número», una comparación de dominios y restricciones de memoria. **Propuesta de IA pendiente de contrastar:** definir primero N y evitar afirmar que Z es más restringido que los naturales; si N significara naturales, estos serían subconjunto de Z. Para suma y división en máquina, explicitar rangos y representabilidad. La división requiere precisar B≠0 y, si es entera, su convención de cociente y resto. [[Humano/Materias/Algoritmos/Draws/1.Correctitud/0.Ejercicios.excalidraw]]

**Evidencia:** la teoría presenta reforzamiento, debilitamiento y una expresión sobre I, ¬B y f=0, pero sus dibujos no aportan reglas completas. **Propuesta de IA pendiente de contrastar:** distinguir corrección parcial de terminación; un invariante no prueba por sí solo que un ciclo termine. Recuperar las fórmulas originales antes de adoptar reglas de consecuencia o de repetición como transcripción docente. [[Humano/Materias/Algoritmos/Teoria/1. Correctitud#Lógica de Hoare]] [[Humano/Materias/Algoritmos/Teoria/1. Correctitud#Repeticiones]]

# 2. Costos e implementación
**Evidencia:** el análisis while-for termina en una suma que reconoce el crecimiento de n; el dibujo conserva el producto 4kn. La resolución usa 2^k n=m y deja res sin inicializar. [[Humano/Materias/Algoritmos/examenesPasados/PP/Algoritmos Avanzados/While y For]] [[Humano/Materias/Algoritmos/Draws/analisis de algoritmos.excalidraw]]

**Propuesta de IA pendiente de contrastar:** con enteros positivos n₀<m, el número general de vueltas es k=⌈log₂(m/n₀)⌉; si n₀≥m, k=0. Bajo el conteo de esa fuente, T=3(k+1)+4n₀(2^k−1)+1. La sustitución 4(m−n₀) es exacta cuando m/n₀ es potencia de dos. Hay que inicializar res y establecer el origen de m para evaluar el programa, además de analizar sus recorridos. Con n₀=0<m, duplicar n no conduce a la salida.

**Evidencia:** misterio tiene llamadas abreviadas y usa divisiones n/2; el costo cerrado es 15n−10. **Propuesta de IA pendiente de contrastar:** conservar Θ(n) para la estructura balanceada pertinente, pero no extender automáticamente el costo exacto a cualquier partición, tamaño o modelo de operaciones. [[Humano/Materias/Algoritmos/examenesPasados/PP/Algoritmos Avanzados/Ejercicio Recursivo#Recurrencia]]

# 3. Búsquedas y ordenamientos
**Evidencia:** la nota dice que Mergesort requiere cantidad par y que Quicksort tiene complejidad logarítmica. [[Humano/Materias/Algoritmos/Teoria/8. Búsquedas y Ordenamiento#Quicksort]] [[Humano/Materias/Algoritmos/Teoria/8. Búsquedas y Ordenamiento#Mergesort]]

**Propuesta de IA pendiente de contrastar:** Mergesort puede dividir tamaños impares en partes que difieren en uno. Para Quicksort, distinguir altura de la recursión y trabajo total: habitualmente O(n log n) esperado o con particiones equilibradas, O(n²) en el peor caso. «Bouquet sort» queda pendiente de identificación; no se asume que sea otro algoritmo por semejanza del nombre.

**Evidencia:** la búsqueda secuencial se describe tanto con parada al encontrar como con recorrido completo obligatorio. **Propuesta de IA pendiente de contrastar:** para devolver una ocurrencia, encontrarla permite parar; para certificar ausencia o recopilar todas, debe revisarse lo necesario del resto. [[Humano/Materias/Algoritmos/Teoria/8. Búsquedas y Ordenamiento#Búsqueda secuencial]]

# 4. Estrategias y optimización
**Evidencia:** se afirma que los voraces no usan memoria y que la dinámica siempre garantiza el óptimo. **Propuesta de IA pendiente de contrastar:** un voraz puede usar estructuras auxiliares; la corrección de una solución dinámica depende de que estado, recurrencia, casos base y orden de cálculo representen bien el problema. El nombre de la técnica no garantiza optimalidad. [[Humano/Materias/Algoritmos/Practica para parciales/Practica segundo parcial/Problemas Resueltos#Pregunta 3]]

**Evidencia:** independencia estricta y falta de solapamiento se presentan como requisitos absolutos de divide para vencer. **Propuesta de IA pendiente de contrastar:** tratarlos como distinción pedagógica del material; la mera aparición de subproblemas repetidos no convierte automáticamente un algoritmo en programación dinámica: también hace falta almacenar y reutilizar resultados. [[Humano/Materias/Algoritmos/Practica para parciales/Practica segundo parcial/Problemas Resueltos#Pregunta 6]]

**Evidencia:** Quickselect «descarta la mitad» y presenta el peor caso aleatorio como insignificante. **Propuesta de IA pendiente de contrastar:** descarta una partición cuyo tamaño puede variar; aleatorizar da una garantía esperada bajo el modelo usual, no elimina el peor caso. Aclarar k como rango desde uno o índice desde cero. [[Humano/Materias/Algoritmos/Practica para parciales/Practica segundo parcial/Problemas Resueltos#Pregunta 4]]

**Evidencia:** el dibujo de LIS afirma longitud seis sin mostrar el marcado en el texto; el mapeo matricial se califica como sin memoria extra. **Propuesta de IA pendiente de contrastar:** validar la subsecuencia mediante posiciones crecientes en el recorrido por filas y distinguir memoria evitada para copiar la matriz de memoria auxiliar del algoritmo LIS. [[Humano/Materias/Algoritmos/Practica para parciales/Practica segundo parcial/Problema2.11.11.2025.excalidraw]] [[Humano/Materias/Algoritmos/Practica para parciales/Practica segundo parcial/Problemas Resueltos#Pregunta 7]]

# 5. Grafos
**Evidencia:** la guía dice BFS «exclusivamente» sin peso, mientras Grafos contempla aristas del mismo valor. El canvas incorpora «sin ciclos negativos» junto a Bellman-Ford. Estas precisiones se recuperan de otras fuentes de la misma materia. [[Humano/Materias/Algoritmos/Practica para parciales/Practica tercer parcial/1. Guía de Estudio de Grafos#Cuestionario de Repaso]] [[Humano/Materias/Algoritmos/Practica para parciales/Practica tercer parcial/Grafos#1. Grafos sin peso: Búsqueda por Amplitud (BFS)]] [[Humano/Materias/Algoritmos/Practica para parciales/Practica tercer parcial/MapaConceptualGrafos.canvas]]

**Propuesta de IA pendiente de contrastar:** Dijkstra admite pesos no negativos, incluidos ceros. Con un ciclo negativo alcanzable, no hay distancia mínima finita para los destinos a los que puede propagarse ese ciclo. Bellman-Ford no debe describirse como mera adaptación operativa de Dijkstra. En DAG, obtener orden topológico es una fase: después se necesitan actualizaciones de distancias siguiendo ese orden.

# 6. Cadenas
**Evidencia:** la tabla de Suffix Tree da O(n² log n)/O(n log n), pero la explicación de Ukkonen dice lineal. El mapa y el texto usan distintas cotas y símbolos. **Pendiente:** identificar estructura compactada o no, representación de transiciones, significado de n y k y qué costos incluyen construcción, búsqueda o reporte de ocurrencias. No hay respaldo suficiente para elegir una única tabla corregida. [[Humano/Materias/Algoritmos/Practica para parciales/Practica tercer parcial/2. Cadenas#4. Análisis de Eficiencia: ¿Qué tan rápido somos?]] [[Humano/Materias/Algoritmos/Practica para parciales/Practica tercer parcial/MapaConceptualCadenas.excalidraw]]

**Propuesta de IA pendiente de contrastar:** distinguir trie de sufijos y árbol de sufijos compactado; usar terminador ausente del texto y fijar si se cuenta su sufijo. Orden alfabético de un TRIE depende de cómo se recorren sus hijos. Su relación con hashing no es una propiedad definitoria.

**Evidencia:** autómatas «saltan de 6 en 6», KMP se describe como aplanamiento de matriz y se menciona un umbral de 23 caracteres sin justificación. **Propuesta de IA pendiente de contrastar:** no aprender esos enunciados como reglas generales; recuperar transiciones y arreglo PI. En Rabin-Karp, separar hash rodante y verificación de coincidencias: O(n) para recorrer hashes no elimina por sí mismo O(nm) de peor caso. Needleman-Wunsch queda pendiente porque solo hay un título. [[Humano/Materias/Algoritmos/Teoria/10.1 String Matching#Autómatas Finitos]] [[Humano/Materias/Algoritmos/Teoria/10.1 String Matching#Knuth-Morris-Pratt]] [[Humano/Materias/Algoritmos/Teoria/10.1 String Matching#Rabin-Karp]] [[Humano/Materias/Algoritmos/Teoria/10.1 String Matching#Distancia de edición Neddleman Wunsch's]]

# 7. Redes de flujo
**Evidencia:** ambas fuentes combinan no negatividad para todo par con antisimetría. **Propuesta de IA pendiente de contrastar:** escoger una convención coherente: flujos no negativos sobre aristas originales y residuales inversas explícitas, o flujo neto antisimétrico con cotas compatibles. Imponer simultáneamente f(u,v)≥0 y f(v,u)≥0 junto con f(u,v)=−f(v,u) obliga a cero. [[Humano/Materias/Algoritmos/Practica para parciales/Practica tercer parcial/3. Optimización Estratégica de Capacidades mediante el Teorema Max-Flujo Min-Cut#2. Marco Normativo de los Flujos: Restricciones y Leyes de Conservación]] [[Humano/Materias/Algoritmos/Practica para parciales/Practica tercer parcial/4. Flujos Máximos y el Método de Ford-Fulkerson en Redes de Transporte#1. Fundamentos de las Redes de Flujo]]

**Evidencia:** la primera fuente atribuye ROI cero a inversiones fuera del corte mínimo. **Propuesta de IA pendiente de contrastar:** en el modelo estático, si solo se amplían aristas fuera de un corte mínimo fijo, ese corte conserva su cota. Esto no demuestra un resultado económico universal. Puede haber varios cortes mínimos y ampliar uno no garantiza aumentar el flujo. La terminación de Ford-Fulkerson y sus supuestos numéricos no se desarrollan en el paquete. [[Humano/Materias/Algoritmos/Practica para parciales/Practica tercer parcial/3. Optimización Estratégica de Capacidades mediante el Teorema Max-Flujo Min-Cut#4. Dualidad Max-Flujo Min-Cut: Análisis de Cuellos de Botella]]

# 8. Programación lineal
**Evidencia:** el ejemplo 6 se llama no factible y la guía lo explica como región vacía. **Propuesta de IA pendiente de contrastar:** las restricciones dadas sí admiten puntos, por ejemplo (1000,0). Con x₂=0 y x₁ creciendo, z=4x₁ aumenta sin cota. Es un caso factible y no acotado para maximización, no uno de región vacía. [[Humano/Materias/Algoritmos/Practica para parciales/Practica tercer parcial/5. Informe de Briefing Fundamentos y Aplicación de la Programación Lineal#Casos Prácticos y Resultados de Optimización]] [[Humano/Materias/Algoritmos/Practica para parciales/Practica tercer parcial/6. Guía de Estudio Fundamentos de la Programación Lineal#Clave de Respuestas]]

**Evidencia:** se generalizan politopo, óptimo en vértice y O(mn). **Propuesta de IA pendiente de contrastar:** una región de desigualdades lineales es un poliedro y puede ser vacía o no acotada; hacen falta condiciones para hablar de un óptimo finito en un vértice. O(mn) no constituye una cota general justificada para enumerar todos los vértices. Los ejemplos deben explicitar x₁,x₂≥0; de lo contrario, algunos resultados reportados cambian. [[Humano/Materias/Algoritmos/Practica para parciales/Practica tercer parcial/5. Informe de Briefing Fundamentos y Aplicación de la Programación Lineal#Estrategia de Resolución y Región Factible]]

# 9. Geometría
**Evidencia:** el informe cuenta n lados; el glosario cuenta n−1. **Propuesta de IA pendiente de contrastar:** con n vértices distintos hay n lados; si una lista repite el primero y contiene n entradas, tiene n−1 tramos. Aclarar qué cuenta n antes de corregir. La frase sobre cóncavos y ángulos >180° debe referirse a la existencia de al menos un ángulo reflejo en un polígono simple, no a todos. [[Humano/Materias/Algoritmos/Practica para parciales/Practica tercer parcial/7. Geometría Computacional Fundamentos, Algoritmos y Aplicaciones#4. Polígonos]] [[Humano/Materias/Algoritmos/Practica para parciales/Practica tercer parcial/8. Guía de Estudio Geometría Computacional#Glosario de Términos Clave]] [[Humano/Materias/Algoritmos/Teoria/11.1 Geometría computacional#Polígonos]]

**Evidencia:** se usan igualdad literal de coeficientes para rectas, se confunden rectas y segmentos y se habla de traslación por ángulo. **Propuesta de IA pendiente de contrastar:** incluir proporcionalidad de coeficientes para rectas; verificar que la intersección de rectas pertenezca a ambos segmentos; distinguir traslación y rotación. Para orientación, declarar giro P1→P2: en ejes cartesianos usuales, su determinante positivo corresponde a giro antihorario, compatible con decir que P1 está horario respecto de P2. No invertir esa referencia relativa. [[Humano/Materias/Algoritmos/Practica para parciales/Practica tercer parcial/7. Geometría Computacional Fundamentos, Algoritmos y Aplicaciones#2. Líneas y Segmentos]] [[Humano/Materias/Algoritmos/Practica para parciales/Practica tercer parcial/8. Guía de Estudio Geometría Computacional#Clave de Respuestas]] [[Humano/Materias/Algoritmos/Teoria/11.1 Geometría computacional#Relación entre puntos]] [[Humano/Materias/Algoritmos/Teoria/11.1 Geometría computacional#Producto cruzado]]

# Pautas de estudio propuestas
Priorizar contratos y pruebas sobre ejemplos concretos; después justificar sumatorias y recurrencias; luego comparar estrategias mediante sus supuestos. En grafos, cadenas, flujos y programación lineal, escribir las condiciones de aplicación antes del algoritmo. Mantener una lista separada de afirmaciones pendientes de contraste y revisar las imágenes originales antes de completar demostraciones visuales. Producir más notas o enlaces no demuestra mejora educativa.

## Fuentes originales

- [[Humano/Materias/Algoritmos/Draws/1.Correctitud/0.Ejercicios.excalidraw]]
- [[Humano/Materias/Algoritmos/Teoria/1. Correctitud]]
- [[Humano/Materias/Algoritmos/examenesPasados/PP/Algoritmos Avanzados/While y For]]
- [[Humano/Materias/Algoritmos/Draws/analisis de algoritmos.excalidraw]]
- [[Humano/Materias/Algoritmos/examenesPasados/PP/Algoritmos Avanzados/Ejercicio Recursivo]]
- [[Humano/Materias/Algoritmos/Teoria/8. Búsquedas y Ordenamiento]]
- [[Humano/Materias/Algoritmos/Practica para parciales/Practica segundo parcial/Problemas Resueltos]]
- [[Humano/Materias/Algoritmos/Practica para parciales/Practica segundo parcial/Problema2.11.11.2025.excalidraw]]
- [[Humano/Materias/Algoritmos/Practica para parciales/Practica tercer parcial/1. Guía de Estudio de Grafos]]
- [[Humano/Materias/Algoritmos/Practica para parciales/Practica tercer parcial/Grafos]]
- [[Humano/Materias/Algoritmos/Practica para parciales/Practica tercer parcial/MapaConceptualGrafos.canvas]]
- [[Humano/Materias/Algoritmos/Practica para parciales/Practica tercer parcial/2. Cadenas]]
- [[Humano/Materias/Algoritmos/Practica para parciales/Practica tercer parcial/MapaConceptualCadenas.excalidraw]]
- [[Humano/Materias/Algoritmos/Teoria/10.1 String Matching]]
- [[Humano/Materias/Algoritmos/Practica para parciales/Practica tercer parcial/3. Optimización Estratégica de Capacidades mediante el Teorema Max-Flujo Min-Cut]]
- [[Humano/Materias/Algoritmos/Practica para parciales/Practica tercer parcial/4. Flujos Máximos y el Método de Ford-Fulkerson en Redes de Transporte]]
- [[Humano/Materias/Algoritmos/Practica para parciales/Practica tercer parcial/5. Informe de Briefing Fundamentos y Aplicación de la Programación Lineal]]
- [[Humano/Materias/Algoritmos/Practica para parciales/Practica tercer parcial/6. Guía de Estudio Fundamentos de la Programación Lineal]]
- [[Humano/Materias/Algoritmos/Practica para parciales/Practica tercer parcial/7. Geometría Computacional Fundamentos, Algoritmos y Aplicaciones]]
- [[Humano/Materias/Algoritmos/Practica para parciales/Practica tercer parcial/8. Guía de Estudio Geometría Computacional]]
- [[Humano/Materias/Algoritmos/Teoria/11.1 Geometría computacional]]

## Retroalimentación

Crea un comentario con `./estudiar.sh comentar`. Los comentarios se conservan fuera de esta nota para no perderlos al regenerar.

## Fuentes originales

- [[Humano/Materias/Algoritmos/Draws/1.Correctitud/0.Ejercicios.excalidraw]]
- [[Humano/Materias/Algoritmos/Teoria/1. Correctitud]]
- [[Humano/Materias/Algoritmos/examenesPasados/PP/Algoritmos Avanzados/While y For]]
- [[Humano/Materias/Algoritmos/Draws/analisis de algoritmos.excalidraw]]
- [[Humano/Materias/Algoritmos/examenesPasados/PP/Algoritmos Avanzados/Ejercicio Recursivo]]
- [[Humano/Materias/Algoritmos/Teoria/8. Búsquedas y Ordenamiento]]
- [[Humano/Materias/Algoritmos/Practica para parciales/Practica segundo parcial/Problemas Resueltos]]
- [[Humano/Materias/Algoritmos/Practica para parciales/Practica segundo parcial/Problema2.11.11.2025.excalidraw]]
- [[Humano/Materias/Algoritmos/Practica para parciales/Practica tercer parcial/1. Guía de Estudio de Grafos]]
- [[Humano/Materias/Algoritmos/Practica para parciales/Practica tercer parcial/Grafos]]
- [[Humano/Materias/Algoritmos/Practica para parciales/Practica tercer parcial/MapaConceptualGrafos.canvas]]
- [[Humano/Materias/Algoritmos/Practica para parciales/Practica tercer parcial/2. Cadenas]]
- [[Humano/Materias/Algoritmos/Practica para parciales/Practica tercer parcial/MapaConceptualCadenas.excalidraw]]
- [[Humano/Materias/Algoritmos/Teoria/10.1 String Matching]]
- [[Humano/Materias/Algoritmos/Practica para parciales/Practica tercer parcial/3. Optimización Estratégica de Capacidades mediante el Teorema Max-Flujo Min-Cut]]
- [[Humano/Materias/Algoritmos/Practica para parciales/Practica tercer parcial/4. Flujos Máximos y el Método de Ford-Fulkerson en Redes de Transporte]]
- [[Humano/Materias/Algoritmos/Practica para parciales/Practica tercer parcial/5. Informe de Briefing Fundamentos y Aplicación de la Programación Lineal]]
- [[Humano/Materias/Algoritmos/Practica para parciales/Practica tercer parcial/6. Guía de Estudio Fundamentos de la Programación Lineal]]
- [[Humano/Materias/Algoritmos/Practica para parciales/Practica tercer parcial/7. Geometría Computacional Fundamentos, Algoritmos y Aplicaciones]]
- [[Humano/Materias/Algoritmos/Practica para parciales/Practica tercer parcial/8. Guía de Estudio Geometría Computacional]]
- [[Humano/Materias/Algoritmos/Teoria/11.1 Geometría computacional]]

## Retroalimentación

Crea un comentario con `./estudiar.sh comentar`. Los comentarios se conservan fuera de esta nota para no perderlos al regenerar.
