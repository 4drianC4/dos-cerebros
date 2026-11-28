---
origen: ia
estado: pendiente_revision_humana
perfil: estudio
materia: algoritmos
tipo: simulacro
ejecucion: 20261126T095829-8ac05c97
fuentes: ["Humano/Materias/Algoritmos/Draws/1.Correctitud/0.Ejercicios.excalidraw.md", "Humano/Materias/Algoritmos/Teoria/1. Correctitud.md", "Humano/Materias/Algoritmos/examenesPasados/PP/Algoritmos Avanzados/While y While.md", "Humano/Materias/Algoritmos/examenesPasados/PP/Algoritmos Avanzados/Ejercicio Recursivo.md", "Humano/Materias/Algoritmos/Practica para parciales/Practica segundo parcial/Problemas Resueltos.md", "Humano/Materias/Algoritmos/Practica para parciales/Practica tercer parcial/Grafos.md", "Humano/Materias/Algoritmos/Practica para parciales/Practica tercer parcial/MapaConceptualGrafos.canvas", "Humano/Materias/Algoritmos/Practica para parciales/Practica tercer parcial/2. Cadenas.md", "Humano/Materias/Algoritmos/Teoria/10.1 String Matching.md", "Humano/Materias/Algoritmos/Practica para parciales/Practica tercer parcial/4. Flujos Máximos y el Método de Ford-Fulkerson en Redes de Transporte.md", "Humano/Materias/Algoritmos/Practica para parciales/Practica tercer parcial/5. Informe de Briefing Fundamentos y Aplicación de la Programación Lineal.md", "Humano/Materias/Algoritmos/Practica para parciales/Practica tercer parcial/7. Geometría Computacional Fundamentos, Algoritmos y Aplicaciones.md"]
tags: [dos-cerebros, ia, simulacro, algoritmos]
---
# Simulación del sistema: evaluación integradora de Algoritmos

> [!warning] Propuesta de IA
> Pendiente de revisión humana. No sustituye las fuentes ni acredita dominio.

[[Humano/Estudio/algoritmos/Algoritmos - Mapa de estudio|Mapa de estudio]] · [[Humano/Estudio/algoritmos/Observaciones/Algoritmos - Observaciones|Observaciones]] · [[Humano/Estudio/algoritmos/Practicas/Algoritmos - Práctica|Práctica]] · [[Humano/Estudio/algoritmos/Soluciones/Algoritmos - Soluciones|Soluciones]]

# Condiciones
Simulación generada por el sistema, pendiente de revisión humana. No predice el examen docente ni sus ponderaciones. Tiempo sugerido: 110 minutos. Puntaje: 100. Resolver sin apuntes; abrir soluciones después. Los datos nuevos son ejercicios propuestos por IA, no nuevos hechos atribuidos a las fuentes. Los enlaces remiten a secciones del producto «Soluciones de práctica y simulacro».

# S1. Correctitud — 20 puntos, 20 minutos
Dados tres enteros representables, diseñar un algoritmo que los ordene ascendentemente. Escribir P y Q preservando valores y multiplicidades, presentar S y justificar cada intercambio. Indicar si se necesita sumar los valores y qué riesgo de representación evitaría una variable auxiliar. Separar correctitud parcial y terminación. Criterios: contrato 7; proceso 6; demostración 5; representación 2. [[Humano/Estudio/algoritmos/Soluciones/Algoritmos - Soluciones#Solucion S1|Solución después del intento]].

Fuentes: [[Humano/Materias/Algoritmos/Draws/1.Correctitud/0.Ejercicios.excalidraw]]; [[Humano/Materias/Algoritmos/Teoria/1. Correctitud#Lógica de Hoare]].

# S2. Eficiencia — 15 puntos, 15 minutos
Analizar i=0; mientras i<n: j=i; mientras j<n: a=2a; j++; después a=a+1; i++. Suponer n entero no negativo y a inicializado. Hallar número de ejecuciones del cuerpo interno y orden asintótico. Comparar con T(n)=2T(n/2)+10, T(1)=5: obtener orden y, para n potencia de dos, fórmula cerrada. Criterios: sumatoria 5; simplificación 4; recurrencia 4; supuestos 2. [[Humano/Estudio/algoritmos/Soluciones/Algoritmos - Soluciones#Solucion S2|Solución después del intento]].

Fuentes: [[Humano/Materias/Algoritmos/examenesPasados/PP/Algoritmos Avanzados/While y While]]; [[Humano/Materias/Algoritmos/examenesPasados/PP/Algoritmos Avanzados/Ejercicio Recursivo]].

# S3. Elección de estrategia — 15 puntos, 15 minutos
a) Resolver mochila fraccional de 15 kg con oro 10 kg/60, plata 5 kg/40 y platino 8 kg/50. b) Explicar por qué la misma regla no basta para objetos indivisibles. c) Plantear la reducción de espacio de mochila 0/1 y justificar sentido de actualización. Criterios: cálculo 6; distinción de modelos 4; memoria y actualización 5. [[Humano/Estudio/algoritmos/Soluciones/Algoritmos - Soluciones#Solucion S3|Solución después del intento]].

Fuente: [[Humano/Materias/Algoritmos/Practica para parciales/Practica segundo parcial/Problemas Resueltos]].

# S4. Grafos y cadenas — 20 puntos, 25 minutos
a) Elegir método para cada caso: grafo sin pesos; pesos no negativos; pesos negativos sin ciclos negativos relevantes; DAG. Explicar inicialización y papel de cola, prioridad u orden topológico. b) Para texto ababaca y patrón a, explicar cómo un arreglo de sufijos permite contar ocurrencias. c) Explicar hash, colisiones y comprobación de coincidencias en Rabin-Karp. Criterios: métodos y condiciones 8; estructuras e inicialización 4; sufijos 4; hash y límites 4. [[Humano/Estudio/algoritmos/Soluciones/Algoritmos - Soluciones#Solucion S4|Solución después del intento]].

Fuentes: [[Humano/Materias/Algoritmos/Practica para parciales/Practica tercer parcial/Grafos]]; [[Humano/Materias/Algoritmos/Practica para parciales/Practica tercer parcial/MapaConceptualGrafos.canvas]]; [[Humano/Materias/Algoritmos/Practica para parciales/Practica tercer parcial/2. Cadenas]]; [[Humano/Materias/Algoritmos/Teoria/10.1 String Matching#Rabin-Karp]].

# S5. Flujo y programación lineal — 15 puntos, 20 minutos
a) Un flujo factible vale 19 y se exhibe un corte de capacidad 19. Justificar qué permite concluir. Si un camino residual tiene capacidades 6,2,5, determinar cómo calcular su aumento. Tratar ambas situaciones como escenarios separados. b) Maximizar 4x₁+5x₂ con x₁,x₂≥0, 2x₁+x₂≥1000 y 2x₁+3x₂≥1500. Examinar existencia de región y de óptimo finito; evaluar críticamente la etiqueta «no factible» del material. Criterios: certificado 5; residual 3; análisis del modelo lineal 7. [[Humano/Estudio/algoritmos/Soluciones/Algoritmos - Soluciones#Solucion S5|Solución después del intento]].

Fuentes: [[Humano/Materias/Algoritmos/Practica para parciales/Practica tercer parcial/4. Flujos Máximos y el Método de Ford-Fulkerson en Redes de Transporte#5. Teorema de Flujo Máximo y Corte Mínimo]]; [[Humano/Materias/Algoritmos/Practica para parciales/Practica tercer parcial/4. Flujos Máximos y el Método de Ford-Fulkerson en Redes de Transporte#4. Análisis de la Red Residual y Caminos de Aumento]]; [[Humano/Materias/Algoritmos/Practica para parciales/Practica tercer parcial/5. Informe de Briefing Fundamentos y Aplicación de la Programación Lineal#Casos Prácticos y Resultados de Optimización]].

# S6. Geometría — 15 puntos, 15 minutos
Para A=(0,0), B=(4,0), C=(0,3), hallar área por determinante y Herón, orientación del giro A→B→C y rotación de B en π/2 alrededor del origen. Explicar cómo se usan giros y pila en Graham Scan y qué falta precisar en su descripción textual. Criterios: áreas 6; giro y convención 3; rotación 3; Graham Scan y límites 3. [[Humano/Estudio/algoritmos/Soluciones/Algoritmos - Soluciones#Solucion S6|Solución después del intento]].

Fuente: [[Humano/Materias/Algoritmos/Practica para parciales/Practica tercer parcial/7. Geometría Computacional Fundamentos, Algoritmos y Aplicaciones]].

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
