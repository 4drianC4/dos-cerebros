---
origen: ia
estado: pendiente_revision_humana
perfil: estudio
materia: automatas
tipo: observaciones
ejecucion: 20261109T023633-adcdcd53
fuentes: ["Humano/Materias/Automatas/3..md", "Humano/Materias/Automatas/Gramáticas libres de contexto.md", "Humano/Materias/Automatas/MAINt.pdf", "Humano/Materias/Automatas/Notebook/AutomatasEjemplo1.excalidraw.md", "Humano/Materias/Automatas/Notebook/AutomatasPractica2.excalidraw.md", "Humano/Materias/Automatas/Notebook/automatasPractica1.excalidraw.md", "Humano/Materias/Automatas/primer parcial revisión/Drawing 2025-10-20 00.46.31.excalidraw.md", "Humano/Materias/Automatas/CamScanner 17-07-2025 16.51.pdf", "Humano/Materias/Automatas/Notebook/SintaxisConcretayAbscracta.excalidraw.md", "Humano/Materias/Automatas/Notebook/dearbolacadconcreta.excalidraw.md", "Humano/Materias/Automatas/segundo parcial/Drawing 2025-11-10 10.29.56.excalidraw.md", "Humano/Materias/Automatas/Drawing 2025-11-18 09.59.36.excalidraw.md"]
tags: [dos-cerebros, ia, observaciones]
---
# Vacíos, contradicciones y revisión pendiente

> [!warning] Propuesta de IA
> Pendiente de revisión humana. No sustituye las fuentes ni acredita dominio.

[[Humano/Estudio/automatas/00 - Mapa de estudio|Mapa de estudio]]

[[Humano/Estudio/automatas/Apuntes/curso-integrado|Apuntes]] · [[Humano/Estudio/automatas/Practicas/curso-integrado|Practicas]] · [[Humano/Estudio/automatas/Simulacros/curso-integrado|Simulacros]] · [[Humano/Estudio/automatas/Soluciones/curso-integrado|Soluciones]]

## Estado
Observaciones generadas por IA; ninguna consta aceptada por una persona. No se modifican originales. Las incidencias de extracción se distinguen de correcciones sugeridas.

## Evidencia contrastable dentro del paquete
1. La nota principal limita type a tipos primitivos, pero el manual lo usa para funciones, listas, tuplas y alias como Parser y TS2. Ajuste respaldado dentro del paquete: describir type mediante los ejemplos de composición de tipos existentes. Falta el ejemplo prometido sobre generalizar salidas. [[Humano/Materias/Automatas/3.]]; [[Humano/Materias/Automatas/MAINt.pdf]] (pp. 45–47, 72).
2. Las definiciones de terminal/no terminal y de GLC están incompletas en la nota; el manual aporta las partes faltantes: terminales en frases, auxiliares estructurales, α∈(T∪N)* y S∈N. [[Humano/Materias/Automatas/Gramáticas libres de contexto#Reglas concretas]]; [[Humano/Materias/Automatas/Gramáticas libres de contexto#Definición 5: Gramáticas libres de contexto]]; [[Humano/Materias/Automatas/MAINt.pdf]] (pp. 17–18).
3. La explicación breve de ambigüedad debe leerse como existencia de una misma frase con dos derivaciones más a la izquierda distintas. El manual distingue cambios de orden de cambios de estructura. [[Humano/Materias/Automatas/Gramáticas libres de contexto#Gramática ambigua]]; [[Humano/Materias/Automatas/MAINt.pdf]] (pp. 23–25).
4. S→SS|s no genera ε, mientras S→sS|ε sí. El manual las presenta como resultado de transformación en su discusión de sintaxis abstracta. Es una contradicción interna de conservación del lenguaje. [[Humano/Materias/Automatas/MAINt.pdf]] (pp. 23, 32).
5. Digs admite ε; el natural construido con many también. Más adelante se prescribe many1 para exigir dígitos. Deben distinguirse los ejemplos iniciales de las versiones restringidas. [[Humano/Materias/Automatas/MAINt.pdf]] (pp. 21, 59, 173).
6. listOf se describe como posiblemente vacío, pero su fórmula comienza por p. Si p requiere un elemento, no acepta una lista vacía. Esto afecta Fun con cero argumentos frente a LoA→ε. [[Humano/Materias/Automatas/MAINt.pdf]] (pp. 60, 62–64).
7. El ejercicio 2.44 pide secuencias no vacías; el ejemplo S→(S)S|ε de 3.3.1 admite vacío. Son especificaciones diferentes. [[Humano/Materias/Automatas/MAINt.pdf]] (pp. 41, 55).
8. La revisión cambia bbCB por bbcB sin producción para C. No hay respaldo para equiparar C y c. Tampoco se completa la eliminación en B ni la factorización en A. [[Humano/Materias/Automatas/primer parcial revisión/Drawing 2025-10-20 00.46.31.excalidraw]]
9. El AST de Signo? no tiene constructor de ausencia; Digs1 [Dig] permite lista vacía aunque Dig+ la excluye. El esquema exige además punto decimal y exponente de exactamente dos dígitos. [[Humano/Materias/Automatas/primer parcial revisión/Drawing 2025-10-20 00.46.31.excalidraw]]
10. «Cadenas de longitud par por las 2 S» no tiene gramática asociada. Dos no terminales no establecen por sí solos una longitud: queda pendiente recuperar el dibujo. La pregunta «2.21… otra forma» también queda incompleta. [[Humano/Materias/Automatas/Notebook/AutomatasPractica2.excalidraw]]; [[Humano/Materias/Automatas/Notebook/automatasPractica1.excalidraw]]

## Propuestas de IA pendientes de contrastar
Las siguientes no se presentan como correcciones apoyadas por la fuente citada; se conserva la afirmación original para revisión.
- Original: X* se escribe como el conjunto finito {ε,#,*,@,#*,@*,*@,***}. Propuesta: tratarlo como ejemplos incluidos en X*, no enumeración completa, y verificar X4. La definición inductiva del paquete permite producir otros elementos. [[Humano/Materias/Automatas/Notebook/AutomatasEjemplo1.excalidraw]]; [[Humano/Materias/Automatas/MAINt.pdf]] (pp. 12–13).
- Original: el contraste entre enfoque inductivo y predicativo llama constructivo al «último», y después reserva al predicado la pertenencia. Propuesta: revisar si «último» debía referirse al inductivo; no convertir cualquier predicado en algoritmo decisor sin condiciones. [[Humano/Materias/Automatas/MAINt.pdf]] (p. 14).
- Original: en la construcción de LM se declara un nuevo S pero N omite añadirlo. Propuesta: N=N_L∪N_M∪{S}. [[Humano/Materias/Automatas/MAINt.pdf]] (p. 34).
- Original: «no ambiguas, es decir, factorizadas… y sin recursividad…». Propuesta: separar esas tres propiedades; la equivalencia no está demostrada y no debe asumirse. [[Humano/Materias/Automatas/MAINt.pdf]] (p. 70).
- Original: definición regular A→xB|x seguida de «al menos un no terminal». Propuesta: en el lado derecho, «a lo sumo uno»; mantener las fórmulas como evidencia original. [[Humano/Materias/Automatas/MAINt.pdf]] (p. 91).
- Original: «obligatory = first . option». Propuesta: revisar la aplicación al valor predeterminado; una forma con argumentos explícitos sería `obligatory p d = first (option p d)`. [[Humano/Materias/Automatas/MAINt.pdf]] (p. 59).
- Original: `type Env name value = [name,value]`. Propuesta: `[(name,value)]`, acorde con la descripción y los patrones (y,v). [[Humano/Materias/Automatas/MAINt.pdf]] (p. 120).
- Original: compileExpr emite código izquierdo, derecho y Apply; execute calcula op a b tomando a del tope. Propuesta: comprobar Num 8 Min Num 3; el orden impreso produciría 3-8. Evaluar cambiar execute a op b a o invertir la emisión, sin alterar ambas cosas simultáneamente. Además, la igualdad de p. 125 usa env para valores y para programas, aunque sus tipos difieren. [[Humano/Materias/Automatas/MAINt.pdf]] (pp. 124–125).
- Original: `p = foldAbstractTree f . parseAbstractTree`. Propuesta: con el Parser de listas de éxitos, transformar la componente de resultado mediante <$>; la composición directa no coincide con el tipo declarado. [[Humano/Materias/Automatas/MAINt.pdf]] (pp. 134–135).
- Original: `nfaA [] = A`, con resultado declarado [State]. Propuesta: revisar si debe ser [A]. La especialización enumera seis conjuntos e ignora ∅ en los casos de fracaso. [[Humano/Materias/Automatas/MAINt.pdf]] (p. 90).
- Original: construcción inversa de expresiones regulares con ecuaciones recursivas de estados. Propuesta: distinguir ecuaciones de lenguajes y expresiones regulares finitas; falta explicitar la eliminación de ecuaciones/ciclos para completar esa presentación. [[Humano/Materias/Automatas/MAINt.pdf]] (pp. 99–102).
- Original: apéndice 3.32 combina integer con fracción positiva mediante (+), pese a pedir -123.456; fractpart aplica fromInteger a digit, definido antes como Char. Propuesta: aplicar el signo al número completo y convertir los dígitos con una función del tipo adecuado. [[Humano/Materias/Automatas/MAINt.pdf]] (pp. 49, 66, 176–177).
- Original: isSum se describe como detectar una suma, pero la solución devuelve True para Num y Var y combina Add con &&. Propuesta: precisar si se quiere detectar constructor raíz Add o una expresión formada solo por sumas; ambas especificaciones difieren. [[Humano/Materias/Automatas/MAINt.pdf]] (pp. 125, 181).
- Original: umbral |z|>c en el lema LC y |z|≥c en su formulación negativa; r=max(c,d) en el ejemplo. Propuesta: mantener estrictamente el umbral y elegir un tamaño positivo suficientemente grande, por ejemplo max(c,d,1)+1, al redactar una demostración nueva. [[Humano/Materias/Automatas/MAINt.pdf]] (pp. 153–154).
- Original: prueba LC cambia «al menos»/«a lo sumo», vwx/vwz y usa «longitud… cualquier producción» al introducir m. Propuesta: revisar visualmente y rehacer la prueba antes de estudiarla como demostración validada; no ocultar esos cambios. [[Humano/Materias/Automatas/MAINt.pdf]] (pp. 155–156).

## Enunciados y respuestas deteriorados
Los ejercicios 2.16,2.21–2.24,3.9 muestran cadenas rodeadas de 00 que podrían provenir de comillas; no se borran como si se hubiera visto el original. En 3.9 los dos ejemplos aparecen iguales. El 2.17.2 pide literalmente otra gramática «ambigua»; no se cambia a «no ambigua». El 2.18 habla de comas pero imprime ; en una producción, mientras el apéndice usa comas. El 2.29 pierde una distinción de operadores; 2.49 pierde símbolos; 3.27 pierde el operador de la segunda condición; 5.7 y5.14 tienen producciones desalineadas; 5.16 depende de diagramas. [[Humano/Materias/Automatas/MAINt.pdf]] (pp. 26,30,32–33,39,42,54,64,104–105,165).
El parser del compilador pequeño permite if recursivo donde la gramática concreta impresa restringe Expr1; usa natural donde la gramática dice Int. El scanner del viaje divide Den Haag en dos palabras, pese a usarlo como estación del ejemplo; parse_result elige el primer éxito sin exigir consumo completo. Se requieren casos de prueba explícitos antes de usar esos listados como implementación fiable. [[Humano/Materias/Automatas/MAINt.pdf]] (pp. 69,74,143–144).

## Pendientes visuales y pautas
CamScanner no tiene OCR aprovechable. Los dibujos de sintaxis, árbol a cadena y segundo parcial solo contienen %%. Los demás son extracciones parciales; no se reconstruyen flechas ni el «sexto caso». MAINt.pdf tiene tablas, diagramas y símbolos sin revisión visual. [[Humano/Materias/Automatas/CamScanner 17-07-2025 16.51.pdf]]; [[Humano/Materias/Automatas/Notebook/SintaxisConcretayAbscracta.excalidraw]]; [[Humano/Materias/Automatas/Notebook/dearbolacadconcreta.excalidraw]]; [[Humano/Materias/Automatas/segundo parcial/Drawing 2025-11-10 10.29.56.excalidraw]]; [[Humano/Materias/Automatas/Drawing 2025-11-18 09.59.36.excalidraw]]; [[Humano/Materias/Automatas/MAINt.pdf]].
Para estudiar: explicar definiciones sin consultar; comprobar ε y consumo total en cada parser; distinguir propiedad de una gramática de propiedad de su lenguaje; justificar equivalencia antes y después de transformar; anotar los cuantificadores antes de elegir palabras de bombeo. El prefacio respalda la autoexplicación y resolución autónoma; estas comprobaciones concretas son pautas propuestas por IA. [[Humano/Materias/Automatas/MAINt.pdf]] (pp. 5–6).

## Fuentes registradas

- [[Humano/Materias/Automatas/3.]]
- [[Humano/Materias/Automatas/Gramáticas libres de contexto]]
- [[Humano/Materias/Automatas/MAINt.pdf]]
- [[Humano/Materias/Automatas/Notebook/AutomatasEjemplo1.excalidraw]]
- [[Humano/Materias/Automatas/Notebook/AutomatasPractica2.excalidraw]]
- [[Humano/Materias/Automatas/Notebook/automatasPractica1.excalidraw]]
- [[Humano/Materias/Automatas/primer parcial revisión/Drawing 2025-10-20 00.46.31.excalidraw]]
- [[Humano/Materias/Automatas/CamScanner 17-07-2025 16.51.pdf]]
- [[Humano/Materias/Automatas/Notebook/SintaxisConcretayAbscracta.excalidraw]]
- [[Humano/Materias/Automatas/Notebook/dearbolacadconcreta.excalidraw]]
- [[Humano/Materias/Automatas/segundo parcial/Drawing 2025-11-10 10.29.56.excalidraw]]
- [[Humano/Materias/Automatas/Drawing 2025-11-18 09.59.36.excalidraw]]

## Retroalimentación

Crea un comentario con el script `comentar`. Los comentarios se conservan fuera de esta nota para no perderlos al regenerar.
