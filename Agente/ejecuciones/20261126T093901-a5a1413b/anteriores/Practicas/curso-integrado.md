---
origen: ia
estado: pendiente_revision_humana
perfil: estudio
materia: automatas
tipo: practica
ejecucion: 20261109T023633-adcdcd53
fuentes: ["Humano/Materias/Automatas/3..md", "Humano/Materias/Automatas/MAINt.pdf", "Humano/Materias/Automatas/primer parcial revisión/Drawing 2025-10-20 00.46.31.excalidraw.md", "Humano/Materias/Automatas/Drawing 2025-11-18 09.59.36.excalidraw.md", "Humano/Materias/Automatas/Notebook/automatasPractica1.excalidraw.md"]
tags: [dos-cerebros, ia, practica]
---
# Recuperación, explicación y aplicación: banco del curso

> [!warning] Propuesta de IA
> Pendiente de revisión humana. No sustituye las fuentes ni acredita dominio.

[[Humano/Estudio/automatas/00 - Mapa de estudio|Mapa de estudio]]

[[Humano/Estudio/automatas/Apuntes/curso-integrado|Apuntes]] · [[Humano/Estudio/automatas/Observaciones/curso-integrado|Observaciones]] · [[Humano/Estudio/automatas/Simulacros/curso-integrado|Simulacros]] · [[Humano/Estudio/automatas/Soluciones/curso-integrado|Soluciones]]

## Uso y evaluación
Primero responder sin consultar; después justificar y aplicar. Este producto contiene preguntas, no respuestas. Las claves seleccionadas y las resoluciones de la práctica guiada están en el producto Soluciones de esta entrega. No se inventa una ruta de publicación para ese enlace: la asociación es por el título del producto y los identificadores G1–G10 y M1–M10.
Criterios generales: definición y notación precisas; respeto de ε y del alfabeto; derivaciones válidas; conservación del lenguaje; tipos compatibles; consumo completo; cuantificadores correctos; reconocimiento explícito de límites. Para cada tarea: 0 sin intento, 1 idea parcial, 2 desarrollo mayormente correcto, 3 desarrollo correcto y justificado. Los ejercicios deteriorados se evalúan identificando lo que falta, sin adivinarlo.

## Práctica guiada del sistema
G1. Recuperación: explicar data y type con un ejemplo del paquete de cada uno. Aplicación: descomponer `Parser s a` y explicar por qué hace falta conservar el resto y una lista de resultados. Distinguir qué parte de «generalizar las salidas» queda sin ejemplo en la nota. [[Humano/Materias/Automatas/3.]]; [[Humano/Materias/Automatas/MAINt.pdf]] (pp.45–47,72). Consulta posterior: Soluciones, G1.
G2. Definir X*, alfabeto, lenguaje y frase. Explicar por qué ∅ y {ε} son distintos. Dado L={ab,aa,baa}, determinar pertenencia a L* de abaabaaabaa, aaaabaaaa, baaaaabaaaab y baaaaabaa; justificar por segmentación o imposibilidad. [[Humano/Materias/Automatas/MAINt.pdf]] (pp.12–15). Consulta posterior: Soluciones, G2.
G3. Construir gramáticas sobre {a,b} para todos los palíndromos y para ssᴿ. Derivar abba, explicar consistencia y completitud y proponer AST y función de concreción. [[Humano/Materias/Automatas/MAINt.pdf]] (pp.15–21,32–33). Consulta posterior: Soluciones, G3.
G4. Para S→SS|s, dar dos derivaciones más a la izquierda de sss y representar su agrupación. Comparar el tratamiento de ε con S→sS|ε y justificar si conservan el lenguaje. [[Humano/Materias/Automatas/MAINt.pdf]] (pp.23–26,32). Consulta posterior: Soluciones, G4.
G5. Factorizar A→ab|ac|d y eliminar recursión directa de B→Bb|a. En la gramática del primer parcial, identificar qué impide aceptar bbCB→bbcB sin explicación. [[Humano/Materias/Automatas/MAINt.pdf]] (pp.27–28); [[Humano/Materias/Automatas/primer parcial revisión/Drawing 2025-10-20 00.46.31.excalidraw]]. Consulta posterior: Soluciones, G5.
G6. Explicar symbol, succeed, failp, <|>, <*> y <$>. Calcular todos los resultados y su orden para many(symbol 'a') sobre aab. Explicar cómo se decide pertenencia completa. [[Humano/Materias/Automatas/MAINt.pdf]] (pp.47–61). Consulta posterior: Soluciones, G6.
G7. Usando la gramática de paréntesis, definir un álgebra que calcule profundidad y ancho exterior; explicar las ventajas y costes de AST+fold frente a semántica directa. [[Humano/Materias/Automatas/MAINt.pdf]] (pp.113–115,133–136). Consulta posterior: Soluciones, G7.
G8. Formalizar M0 con sus transiciones del apunte y verificar bac. Para M1, calcular el conjunto alcanzado tras ba y explicar cómo se vuelve estado de un AFD. [[Humano/Materias/Automatas/MAINt.pdf]] (pp.80–89). Consulta posterior: Soluciones, G8.
G9. Aplicar los siete pasos de diseño al esquema de viaje del manual, calcular tiempos por tramo y espera y detectar la dificultad de Den Haag con words. [[Humano/Materias/Automatas/MAINt.pdf]] (pp.69–77). Consulta posterior: Soluciones, G9.
G10. Redactar dos pruebas con todos los cuantificadores: no regularidad de {aⁿbⁿ} y no libertad de contexto de {aⁿbⁿcⁿ|n>0}. Explicar qué puede corroborarse de la nota del «sexto caso» y qué queda pendiente. [[Humano/Materias/Automatas/MAINt.pdf]] (pp.149–156); [[Humano/Materias/Automatas/Drawing 2025-11-18 09.59.36.excalidraw]]. Consulta posterior: Soluciones, G10.

## Catálogo de ejercicios originales: capítulo 2
Se preserva la numeración y se reorganiza el texto; no se incluyen aquí las respuestas del apéndice. Referencia de todos los enunciados de este bloque: [[Humano/Materias/Automatas/MAINt.pdf]] (pp.15–42). Consulta posterior: Soluciones, apartado «Claves preexistentes del capítulo 2»; los no cubiertos allí siguen como ejercicios abiertos.
2.1: clasificar las cuatro cadenas de G2 en L*. 2.2: elementos de ∅*. 2.3: probar ∅L=L∅=∅ y {ε}L=L{ε}=L. 2.4: justificar L⁰={ε} mediante una definición inductiva de potencias. 2.5: comparar las dos estrellas, sobre conjuntos y sobre lenguajes.
2.6: gramáticas para todas las secuencias sobre {a} y {a,b}. 2.7: palíndromos sobre {a,b}. 2.8: {ssᴿ|s∈{a,b}*}. 2.9: cadenas binarias con cantidad par de unos. 2.10: cadenas sobre {a,b} con igual cantidad de ambos símbolos.
2.11: por qué una frase terminal requiere al menos un paso desde S. 2.12: lenguaje de S→ε. 2.13: lenguaje de S→Aa,A→B,B→Aa. 2.14: lenguaje de S→aA,A→bS,S→ε. 2.15: decidir si el L finito de 2.1 es LC.
2.16: árboles y tipo Palc para los ejemplos extraídos como 00abaaba00 y 00baaab00; resolver primero el significado de 00. 2.17: para S→if b then S else S | if b then S | a, dar dos árboles de if b then if b then a else a; el inciso 2 pide literalmente otra gramática «ambigua» equivalente; explicar cómo Java evita el else pendiente según lo que pueda respaldarse, marcando pendiente lo no entregado. 2.18: quitar recursión de L→B|L;L,B→0|1; el texto habla de comas y exige revisar el separador. 2.19: describir y quitar recursión de S→AB,A→ε|aaA,B→ε|Bb. 2.20: gramática correspondiente a Expr=Add Expr Expr|Mul Expr Expr|Con Int.
2.21: para Pal, AST de los dos ejemplos de 2.16, función de concreción y conteo de a. 2.22: para Mir, AST de los ejemplos extraídos como 00abaaba00 y 00 abbbba00, concreción y conversión Mir→Pal. 2.23: tipos de paridad, representaciones de ejemplos extraídos como 000010100 y 00 0101000, concreción y valor binario. 2.24: BitList sin recursión izquierda, AST de ejemplos extraídos como 000;1;000 y 000;0;100, concreción y concatenación; comprobar la tipografía antes de fijar cadenas.
2.25: pasar lenguajes básicos a EBNF. 2.26: lenguaje de G?. 2.27: intersección y diferencia por predicados. 2.28: gramáticas para L1={aⁿbⁿcᵐ} y L2={aⁿbᵐcᵐ}, y clasificación de su intersección.
2.29: pregunta extraída como L*=L*, con distinción perdida; identificar la información faltante. 2.30: un L con L=L*. 2.31: condiciones para L+=L*\{ε}. 2.32: decidir si L=Lᴿ implica que todas sus frases son palíndromos.
2.33: con S→AA y A→AAA|a|bA|Ab, enumerar frases en hasta cuatro pasos, dar cuatro derivaciones de babbab y una construcción para bᵐabⁿabᵖ, m,n,p≥0. 2.34: con S→aaB,A→bBb|ε,B→Aa, demostrar que aabbaabba no se deriva. 2.35: gramática de {wcwᴿ|w∈{a,b}*} y derivación de abcba. 2.36: describir S→ε|A,A→aAb|ab y simplificar. 2.37: describir y simplificar S→ε|A,A→Aa|a y, por separado, S→ε|A,A→AaA|a. 2.38: equivalencia de S→ε|aS, S→ε|Sa y S→ε|a|SS.
2.39: transformar A→aAb|ε en una gramática con producción vacía solo en el inicial y sin aparición del inicial en alternativas. 2.40: lenguaje de A→AaA|a y versiones sin recursión izquierda y sin derecha. 2.41: lenguaje X→a|Xb, versión sin recursión izquierda y otra que además cumpla la condición de 2.39. 2.42: S→T|US,T→aSa|Ua,U→S|SUT: una gramática con alternativas de longitud≤2 y otra con solo dos no terminales.
2.43: cadenas binarias que empiezan en 1 y tienen exactamente un 0. 2.44: paréntesis emparejados no vacíos y árbol de ()(())(). 2.45: paréntesis y corchetes emparejados no vacíos, con ejemplo [()](). 2.46: dos derivaciones más a la izquierda de they are flying planes con Sentence→Subject Predicate., Subject→they, Predicate→Verb NounPhrase|AuxVerb Verb Noun, Verb→are|flying, AuxVerb→are, NounPhrase→Adjective Noun, Adjective→flying,Noun→planes; parte de flying aparece mutilada como ying en la extracción. 2.47: buscar ambigüedades en español; se incluyen como ejemplos de partida las frases holandesas «Vliegen met hartafwijking niet gevaarlijk», «Jessye Norman kan niet zingen» y «Alcohol is voor vrouwen schadelijker dan mannen». 2.48: revisar no ambigüedad de la solución de 2.45.
2.49: derivación de una frase con símbolos inusuales extraída como |3|4 seguido de un carácter ilegible; gramática pendiente de lectura visual. 2.50: probar por inducción que la gramática de PAL es consistente y completa. 2.51: probar que la gramática de 2.33 contiene todas las cadenas con número positivo y par de a. 2.52: algoritmo de divisibilidad por 7 en unario I. 2.53: divisibilidad por 7 en binario inverso, con 4 representado por 001. 2.54: algoritmo que decide igualdad de cantidades de a y b.

## Catálogo de ejercicios originales: capítulos 3 y 4
Referencias: [[Humano/Materias/Automatas/MAINt.pdf]] (pp.49–67,77). Consulta posterior: Soluciones, apartados de claves 3 y4.
3.1: parser capital. 3.2: symbol como instancia de satisfy. 3.3: epsilon mediante succeed. 3.4: probar f<$>succeed a=succeed(f a). 3.5: tipo y resultados de list<$>symbol 'a' sobre [] y x:xs. 3.6: añadir <*>p y repetir el análisis. 3.7: booleanos. 3.8: parsers de los lenguajes básicos. 3.9: PAL2, palin2 y palina para contar a; el enunciado repite el mismo ejemplo y debe contrastarse. 3.10: AST English y parser de they are flying planes; comparar con 2.46.
3.11: justificar asociación derecha de <|>. 3.12: definir <,> para devolver parejas y su tipo. 3.13: proponer nombre más preciso para <$>. 3.14: comparar <$> y map. 3.15: expresar <*> y <,> uno mediante el otro y <$>. 3.16: expresar <$> mediante <*>. 3.17: tipos de f,open,f<$>open y sus aplicaciones en parens. 3.18: asociación conveniente de <*>. 3.19: función test de pertenencia completa.
3.20: many(symbol 'a') sobre [],a,b,ab,aab. 3.21: orden de los cuatro resultados sobre aaa. 3.22: lenguajes básicos con option,many,many1. 3.23: psequence y choice. 3.24: token mediante psequence. 3.25: analizar la semántica de chainl. 3.26: identifier con letra inicial y continuación letra/dígito/_. 3.27: + asociado a derecha y otro operador a izquierda; el segundo operador falta en el enunciado extraído y el apéndice usa resta.
3.28: probar las tres leyes de distribución/composición de <$> incluidas en el apunte. 3.29: pPal concreto→abstracto. 3.30: pMir. 3.31: pBitList. 3.32: punto fijo, incluyendo 12.34,-123.456 y enteros, atendiendo al valor posicional de la fracción. 3.33: flotantes con E y exponente entero opcionales. 3.34: asignación simplificada de Java variable=expresión;. 3.35: sentencias simplificadas de Java. 3.36: esbozar un parser de programas Java; los detalles no entregados quedan pendientes.
4.1: parser para la gramática histórica de FloatLiteral: IntPart . FractPart? ExponentPart? FloatSuffix? | . FractPart ExponentPart? FloatSuffix? | IntPart ExponentPart FloatSuffix? | IntPart ExponentPart? FloatSuffix; IntPart y FractPart son Digits; Digits→Digits Digit|Digit; ExponentPart→(e|E) SignedInteger; SignedInteger→Sign? Digits; Sign→+|-; FloatSuffix→f|F|d|D. 4.2: evaluador que puede ignorar sufijo. 4.3: esquema de parser de sintaxis fija con funciones semánticas parametrizables.

## Catálogo de ejercicios originales: capítulo 5
Referencia: [[Humano/Materias/Automatas/MAINt.pdf]] (pp.102–105). El apéndice entregado no contiene claves de estos ejercicios; quedan como banco de aplicación.
5.1: gramática regular para L*. 5.2: eliminar unitarias y ε salvo inicial de S→aA|A,A→aS|B,B→C|ε,C→cC|a. 5.3: definir ndfsa cuando d:𝒫(Q)→X→𝒫(Q). 5.4: AFD como AFN equivalente. 5.5: clausura bajo complemento. 5.6: intersección mediante complemento/unión y mediante producto (Q1×Q2, transición por componentes y finales F1×F2). 5.7: construir AFN de dos gramáticas cuya disposición está dañada; pendiente visual, sin reconstruir alternativas.
5.8: describir ε+b(ε*), (bc)*+∅ y a(b*)+c*. 5.9: distributividad semántica R(S+T)=RS+RT y (R+S)T=RT+ST. 5.10: ejemplos de concatenación conmutativa y no conmutativa de lenguajes de ER. 5.11: encontrar V,W con lenguajes distintos pero Lre(R(S+V))=Lre(R(S+W)), bajo la condición impresa S≠∅; V,W pueden depender de R,S. 5.12: ER binarias sin segmento 01; ejemplos 1110 y000. 5.13: gramáticas de ((a+bb)*+c)* y a*+b*+ab. 5.14: ER de dos gramáticas; la segunda corresponde al cambio entre S,T con 0 y1 y la disposición de reglas exige revisión antes de fijar el enunciado completo. 5.15: AFN y luego AFD de a*+b*+ab y (1+11+0)*(00)*. 5.16: ER para dos AFD dibujados con inicial S; pendiente inspección visual de arcos y finales.

## Catálogo de ejercicios originales: capítulos 6 y 8
Referencias: [[Humano/Materias/Automatas/MAINt.pdf]] (pp.117–118,125,130–131,142,147). Consulta posterior: Soluciones, claves 6 y8.
6.1: álgebra y fold para LNTree a b=Leaf a|Node(LNTree a b)b(LNTree a b). 6.2: height,flatten,maxBinTree,camino más corto,mapBinTree,replace como folds de BinTree. 6.3: allPaths y path2Value con Direction=Left|Right. 6.4: tipo Resist con resistencias básicas, paralelo y serie; álgebra,fold y resistencia equivalente usando 1/r=1/r1+1/r2 y r=r1+r2. 6.5: isSum y lista vars sobre Expr con Def; aclarar la especificación de isSum. 6.6: explicar derivación simbólica der, analizar por qué las fórmulas de producto/cociente usan subexpresiones originales y obtener una versión composicional restringida a constantes,variables,suma y resta.
6.7: PalAlgebra,foldPal,a2cPal,aCountPal,pfoldPal sin AST intermedio e interpretación de las álgebras; la mención a foldPal como parser requiere revisar tipos. 6.8: MirAlgebra,foldMir,a2cMir,m2pMir,pfoldMir e interpretaciones. 6.9: EvenAlgebra,foldEven,a2cEven,valEven. 6.10: BitListAlgebra,foldBitList,a2cBitList,pfoldBitList. 6.11: para B→SR,R→;SR|ε,S→D|U|N,D→x|y,U→X|Y,N→(B), definir AST, representar x;(y;Y);X, álgebra,fold,concreción y checkBlock que exige declaración previa en ámbito actual o exterior.
8.1: frente profundo: height,frontAtLevel y cuatro soluciones siguiendo rep_min. 8.2: repetir para frente alto, aclarando el nivel de hojas buscado. 8.3: añadir variables al compilador pequeño. 8.4: añadir definiciones.

## Catálogo de ejercicios originales: capítulo 9
Referencia: [[Humano/Materias/Automatas/MAINt.pdf]] (pp.151,154,157–158). Consulta posterior: Soluciones, claves 9.
9.1: no regularidad de {a^(k²)|k≥0}. 9.2: no regularidad de cadenas sobre {a,b} con nr(a)<nr(b). 9.3: no regularidad de {a^k b^m | k≤m≤2k}. 9.4: no regularidad de {a^k b^l a^m | k>5,l>3,m≤l}. 9.5: cuadrados no LC. 9.6: {a^i|i primo} no LC. 9.7: {ww|w∈{a,b}*} no LC. 9.8: cadenas binarias con igual cantidad de 0 y1 no regulares. 9.9: clasificar {a^i b^j|0≤i≤j}, construyendo gramática si corresponde y demostrando. 9.10: clasificar ww como LC y regular, justificando cada respuesta. 9.11: clasificar gramática y lenguaje de S→fAg|ε,A→S|AA|gf y describir el lenguaje sin referirse a G. 9.12: lo mismo para S→ε|0|1|S0. Debe comprobarse la lectura de reglas desalineadas con el original antes de una evaluación formal.

## Preguntas conservadas de las notas
Explicar por qué generalizar salidas puede requerir parámetros de tipo y distinguirlo de aplicación parcial; identificar el ejemplo faltante. Proponer dos sintaxis abstractas para 2.21 sin adjudicar al dibujo un contenido no extraído. Revisar la gramática completa del primer parcial y el AST del número con exponente de dos dígitos. Determinar qué significan E,0 y el no terminal D en sus últimas líneas, manteniendo pendientes las ambigüedades. Recuperar el contexto del «sexto caso» antes de explicarlo. [[Humano/Materias/Automatas/3.]]; [[Humano/Materias/Automatas/Notebook/automatasPractica1.excalidraw]]; [[Humano/Materias/Automatas/primer parcial revisión/Drawing 2025-10-20 00.46.31.excalidraw]]; [[Humano/Materias/Automatas/Drawing 2025-11-18 09.59.36.excalidraw]].

## Fuentes registradas

- [[Humano/Materias/Automatas/3.]]
- [[Humano/Materias/Automatas/MAINt.pdf]]
- [[Humano/Materias/Automatas/primer parcial revisión/Drawing 2025-10-20 00.46.31.excalidraw]]
- [[Humano/Materias/Automatas/Drawing 2025-11-18 09.59.36.excalidraw]]
- [[Humano/Materias/Automatas/Notebook/automatasPractica1.excalidraw]]

## Retroalimentación

Crea un comentario con el script `comentar`. Los comentarios se conservan fuera de esta nota para no perderlos al regenerar.
