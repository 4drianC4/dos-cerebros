---
origen: ia
estado: pendiente_revision_humana
perfil: estudio
materia: estructura
tipo: soluciones
ejecucion: 20261126T094230-d6bec732
fuentes: ["Humano/Materias/EstructuraYSemantica22025/cap1/Cap1_Introduccion.pdf", "Humano/Materias/EstructuraYSemantica22025/cap1/Cap 1. Teoría de valores y tipos.md", "Humano/Materias/EstructuraYSemantica22025/cap2/Cap 2. Teoría de valores y tipos.md", "Humano/Materias/EstructuraYSemantica22025/cap2/TiposCompuestos.excalidraw.md", "Humano/Materias/EstructuraYSemantica22025/cap2/UnionDisyuntaRep.excalidraw.md", "Humano/Materias/EstructuraYSemantica22025/cap2/Mapeos.excalidraw.md", "Humano/Materias/EstructuraYSemantica22025/cap2/ConjuntoPotencia.excalidraw.md", "Humano/Materias/EstructuraYSemantica22025/cap2/ResolPractica.excalidraw.md", "Humano/Materias/EstructuraYSemantica22025/cap2/TiposRecursivos.excalidraw.md", "Humano/Materias/EstructuraYSemantica22025/cap2/Ejemplo cadena.excalidraw.md", "Humano/Materias/EstructuraYSemantica22025/cap2/cap2_Tipos.pdf", "Humano/Materias/EstructuraYSemantica22025/cap3/Cap3_Nombre_Enlaces.pdf", "Humano/Materias/EstructuraYSemantica22025/cap4/cap4_Expresiones_Asignaciones.pdf", "Humano/Materias/EstructuraYSemantica22025/cap4/Comandos.excalidraw.md", "Humano/Materias/EstructuraYSemantica22025/cap5/Cap5_Subprogramas.pdf", "Humano/Materias/EstructuraYSemantica22025/cap5/Mecanismodepasodeparametros.excalidraw.md", "Humano/Materias/EstructuraYSemantica22025/cap5/OrdenDeEvaluacion.excalidraw.md", "Humano/Materias/EstructuraYSemantica22025/cap5/efectoColateral.excalidraw.md", "Humano/Materias/EstructuraYSemantica22025/cap6/LP_Funcional.pdf", "Humano/Materias/EstructuraYSemantica22025/cap7/Prolog.pdf", "Humano/Materias/EstructuraYSemantica22025/Examenes pasados/Ejercicios_pp.pdf", "Humano/Materias/EstructuraYSemantica22025/Examenes pasados/EJERCICIOS_2025.pdf", "Humano/Materias/EstructuraYSemantica22025/Examenes pasados/Drawing 2025-09-29 11.40.02.excalidraw.md", "Humano/Materias/EstructuraYSemantica22025/Examenes pasados/ExamenPP1.excalidraw.md", "Humano/Materias/EstructuraYSemantica22025/Examenes pasados/ejemplo_examen1.pdf", "Humano/Materias/EstructuraYSemantica22025/Practica Segundo Parcial/EJERCICIOS_SEGUNDOP.pdf", "Humano/Materias/EstructuraYSemantica22025/Practica Segundo Parcial/ejemplo_examen.pdf", "Humano/Materias/EstructuraYSemantica22025/Practica Segundo Parcial/ejemplo_segundo.pdf", "Humano/Materias/EstructuraYSemantica22025/Practica Segundo Parcial/ejerciciosSegundo.pdf", "Humano/Materias/EstructuraYSemantica22025/Practica Segundo Parcial/spejemplo1.excalidraw.md", "Humano/Materias/EstructuraYSemantica22025/Practica Segundo Parcial/spejemplo2.excalidraw.md"]
tags: [dos-cerebros, ia, soluciones, estructura]
---
# Soluciones explicadas de práctica y simulacro

> [!warning] Propuesta de IA
> Pendiente de revisión humana. No sustituye las fuentes ni acredita dominio.

[[Humano/Estudio/estructura/Estructura 2-2025 - Mapa de estudio|Mapa de estudio]] · [[Humano/Estudio/estructura/Observaciones/Estructura 2-2025 - Observaciones|Observaciones]] · [[Humano/Estudio/estructura/Practicas/Estructura 2-2025 - Práctica|Práctica]] · [[Humano/Estudio/estructura/Simulacros/Estructura 2-2025 - Simulacro|Simulacro]]

# Uso y estado
Abrir después de intentar las preguntas. Resoluciones generadas por IA a partir del paquete, sin ejecutar programas. Las derivaciones se distinguen de respuestas preexistentes. Las correcciones sugeridas se rotulan expresamente y quedan pendientes de contraste. Este producto resuelve P1–P12 y S1–S7; los demás ejercicios históricos permanecen conservados en el apunte y no se declaran resueltos por este hecho.

# Solucion P1
Lenguaje: notaciones para expresar instrucciones. Sintaxis: estructura de escritura; semántica: significado. Fuente: programa original; objeto y ejecutable son resultados de traducción según las definiciones introductorias entregadas. Compilador: traducción previa en bloque en el modelo del curso; intérprete: procesamiento y ejecución paso a paso; transpilador: fuente→fuente. Razones: elegir herramientas según problemas, aprender lenguajes, ampliar expresión y comprender diseño/actualizarse. Imperativo cambia estado; OO encapsula estado/operaciones; funcional evalúa funciones; lógico consulta hechos/reglas mediante inferencia. Ejemplos admitidos del paquete: C, Smalltalk, Haskell y Prolog. No usar estas etiquetas como exclusiones absolutas para lenguajes multiparadigma. [[Humano/Materias/EstructuraYSemantica22025/cap1/Cap1_Introduccion.pdf]] [[Humano/Materias/EstructuraYSemantica22025/cap1/Cap 1. Teoría de valores y tipos#4. Concepto de transpilador, el caso de uso en Javascript]]

Rúbrica P1: 4 por definiciones diferenciadas, 4 por razones/paradigmas con explicación y 2 por advertir límites de las simplificaciones.

# Solucion P2
S×T={(a,1),(a,2),(b,1),(b,2),(c,1),(c,2)}, cardinalidad 6. S+T tiene cinco elementos etiquetados: izq(a),izq(b),izq(c),der(1),der(2). P(T)={∅,{1},{2},{1,2}}, cardinalidad 4. S→T tiene 2^3=8 funciones totales. S+S tiene seis alternativas etiquetadas; S∪S solo tres. Las cuentas corresponden a conjuntos finitos y, para mapeos, a todas las funciones totales sin restricciones adicionales. [[Humano/Materias/EstructuraYSemantica22025/cap2/TiposCompuestos.excalidraw]] [[Humano/Materias/EstructuraYSemantica22025/cap2/UnionDisyuntaRep.excalidraw]] [[Humano/Materias/EstructuraYSemantica22025/cap2/Mapeos.excalidraw]] [[Humano/Materias/EstructuraYSemantica22025/cap2/ConjuntoPotencia.excalidraw]]

Derivación de IA: elemento ≈ ({0,1}→Carácter)×Entero×Real×Entero, siguiendo el modelo formal del ejercicio, sin identificar Real matemático con representación double. Lista(A)=Unit+A×Lista(A). Tree(A)=A+Tree(A)×Tree(A), una alternativa para Leaft y otra para Branch. La ecuación de cardinalidad no basta para tratar todos los árboles como un conjunto finito. Para árboles finitos y A finito no vacío, la familia es infinita numerable; si A es vacío, el tipo inductivo no tiene árboles. Esta conclusión adicional es derivación de IA, no una respuesta explícita de las diapositivas. [[Humano/Materias/EstructuraYSemantica22025/cap2/ResolPractica.excalidraw]] [[Humano/Materias/EstructuraYSemantica22025/cap2/TiposRecursivos.excalidraw]] [[Humano/Materias/EstructuraYSemantica22025/cap2/cap2_Tipos.pdf]], páginas 20–21

Rúbrica P2: 4 por construcciones, 4 por fórmulas/formalización y 2 por hipótesis y tratamiento no finito.

# Solucion P3
String[10] y String[20] no identifican un lenguaje ni reglas concretas de igualdad, longitud efectiva, capacidad o asignación. La extracción pregunta y ofrece respuestas condicionadas, por lo que queda pendiente resolver un caso real. Operaciones: igualdad, concatenación, selección de caracteres y orden lexicográfico. Estática verifica anticipadamente en el modelo presentado; dinámica verifica al operar durante ejecución. Casting se ilustra con `(int)real`; la conversión automática se ilustra con concatenación Java. La definición original de coerción mezcla explícito/implícito: no se toma como distinción ya resuelta. [[Humano/Materias/EstructuraYSemantica22025/cap2/Ejemplo cadena.excalidraw]] [[Humano/Materias/EstructuraYSemantica22025/cap2/Cap 2. Teoría de valores y tipos#Cadenas]] [[Humano/Materias/EstructuraYSemantica22025/cap2/cap2_Tipos.pdf]] [[Humano/Materias/EstructuraYSemantica22025/Examenes pasados/Drawing 2025-09-29 11.40.02.excalidraw]]

Cuestiones: precedencia, asociatividad, orden de operandos, efectos, sobrecarga y mezcla de tipos. Con 3,4,5, `(3+4)*5=35`, mientras `3+(4*5)=23`. Esto demuestra diferencia de agrupación; no debe confundirse con cambiar únicamente el momento de evaluar operandos de un árbol ya fijado. **Propuesta de IA pendiente de contrastar:** precisar esa separación frente al original que describe ambos resultados como órdenes de evaluación. [[Humano/Materias/EstructuraYSemantica22025/cap4/cap4_Expresiones_Asignaciones.pdf]], páginas 3–7

Rúbrica P3: 4 por conceptos, 4 por explicación numérica y 2 por reconocer dependencia del lenguaje y ambigüedad original.

# Solucion P4
Estático: f conserva s global=2; q(3) imprime 6, p(2) imprime 4. Dinámico: durante q, f encuentra s=3 e imprime 9; durante p encuentra s global=2 e imprime 4. Es una derivación del pseudoprograma completo entregado, no una ejecución de C real con ámbito dinámico. [[Humano/Materias/EstructuraYSemantica22025/Examenes pasados/Ejercicios_pp.pdf]]

Enlace: identificador→entidad; ambiente: conjunto de enlaces. Declaración es ocurrencia de enlace; uso es aplicada. Colaterales: independientes; secuenciales: una posterior usa enlaces anteriores; recursivas: usan los que producen. Bloque comando pone enlaces locales al servicio de ejecutar un comando; bloque expresión los usa para obtener un valor. [[Humano/Materias/EstructuraYSemantica22025/cap3/Cap3_Nombre_Enlaces.pdf]], páginas 5–19

Rúbrica P4: 4 por salidas, 4 por ambientes y declaraciones, 2 por separar pseudosemántica de lenguaje implementado.

# Solucion P5
Alcance se refiere a visibilidad del enlace; vida, al intervalo creación–eliminación. Celda asignada puede tener contenido aún indefinido; estado de asignación no significa que toda lectura sea válida. Arreglo estático fija índices en compilación; dinámico al crear; flexible puede cambiar rango. Persistencia y transitoriedad se distinguen por supervivencia a la activación del programa en el modelo del curso. Referencia colgante intenta acceder tras terminar la vida del objeto. [[Humano/Materias/EstructuraYSemantica22025/cap4/cap4_Expresiones_Asignaciones.pdf]], páginas 13–21

Derivación de trazas: primero n:=7 y luego n:=n+1 deja 8; primero incremento desde 0 y luego n:=7 deja 7. Si el incremento lee 0, después ocurre n:=7 y finalmente se escribe el incremento pendiente, queda 1, bajo ese intercalado explícito. No son garantías de una ejecución concurrente en un lenguaje concreto. Dos asignaciones independientes a:=8 y b:=0 dan el mismo estado final en ambos órdenes, aunque cambie la secuencia. [[Humano/Materias/EstructuraYSemantica22025/cap4/cap4_Expresiones_Asignaciones.pdf]], páginas 24–25 [[Humano/Materias/EstructuraYSemantica22025/cap4/Comandos.excalidraw]]

Rúbrica P5: 4 por distinciones, 4 por trazas y 2 por declarar modelo de intercalado.

# Solucion P6
Para multiplicar y sumar sobre formal inicialmente 2: por valor, formal 2→20→21 y b queda 2; por valor-resultado, formal 2→20→21 y b pasa a 21 al retornar; por referencia, b cambia durante esas escrituras y termina 21. Por resultado, el formal no tiene copia inicial: multiplicarlo antes de inicializarlo no tiene un resultado numérico justificado. No se inventa 21 para ese caso. La variante original por resultado asigna primero 10 y por eso sí obtiene 11. [[Humano/Materias/EstructuraYSemantica22025/cap5/Cap5_Subprogramas.pdf]], páginas 11–17 [[Humano/Materias/EstructuraYSemantica22025/cap5/Mecanismodepasodeparametros.excalidraw]]

Pseudovectores: al terminar el cuerpo de adicionar, v=(1,2,3),w=(2,3,4),sum=(3,5,7), mientras global c sigue (0,0,0) bajo copia por resultado. Global a=(1,2,3),b=(2,3,4) no cambian. Tras retornar, c=(3,5,7). En normal, s=15 y u pasa a (3/15,5/15,7/15); tras retornar, c=(1/5,1/3,7/15). **Propuesta de IA pendiente de contrastar:** el original dibujado pone 1/7 en la última componente; se propone 7/15 porque el programa divide 7 entre 15. La fuente del dibujo documenta el valor cuestionado, no respalda esta corrección. [[Humano/Materias/EstructuraYSemantica22025/Examenes pasados/EJERCICIOS_2025.pdf]] [[Humano/Materias/EstructuraYSemantica22025/Examenes pasados/Drawing 2025-09-29 11.40.02.excalidraw]]

Ambiente visible en el punto final de normal: Vector→tipo arreglo[1..3] de Real; a,b,c→variables globales; adicionar,normal→procedimientos; u→formal local de tipo Vector; s→local Real; i→local de rango 1..3 que oculta i global. No se equipara ambiente con valores: el almacén allí tiene u normalizado y s=15; c aún conserva (3,5,7) hasta copia de salida. El valor final de i depende de reglas del pseudolenguaje, no especificadas. La variante Ada calcula √Σu²: con todo cero intenta 0/0 y carece de resultado de normalización válido bajo aritmética real. [[Humano/Materias/EstructuraYSemantica22025/Examenes pasados/EJERCICIOS_2025.pdf]]

Rúbrica P6: 4 por mecanismos, 4 por vector/ambiente y 2 por distinguir momentos de copia y valores no definidos.

# Solucion P7
Normal/perezosa no usan y: inc 5=6 y f=6+4·6=30. Normal puede repetir inc 5 al usar x dos veces; perezosa comparte ese resultado. Voraz demanda también 7.0/0.0 antes de entrar. Sin fijar reglas Float del lenguaje no se afirma universalmente que ello interrumpe: puede ser error o tener un valor especial en una implementación. **Propuesta de IA pendiente de contrastar:** matizar el supuesto de fallo por división de las notas cuando se aplica al ejemplo Float. [[Humano/Materias/EstructuraYSemantica22025/Examenes pasados/EJERCICIOS_2025.pdf]] [[Humano/Materias/EstructuraYSemantica22025/cap5/Cap5_Subprogramas.pdf]], páginas 20–23

cand es estricta en el primer argumento y no estricta en el segundo en el modelo denotacional presentado; second ignora el primero y necesita el segundo para producir su resultado. Con getInt, normal lee 3 y 0 y multiplica 0; voraz lee una vez 3 y devuelve 9. Los efectos cambian el programa observable. **Propuesta de IA pendiente de contrastar:** Church–Rosser no significa que toda estrategia termine; original cuestionado: «no se cumple la propiedad porque existe un error». Debe distinguirse confluencia del cálculo puro, estrategia y operaciones parciales/efectos. [[Humano/Materias/EstructuraYSemantica22025/cap5/Cap5_Subprogramas.pdf]], páginas 23–26 [[Humano/Materias/EstructuraYSemantica22025/cap5/efectoColateral.excalidraw]] [[Humano/Materias/EstructuraYSemantica22025/cap5/OrdenDeEvaluacion.excalidraw]]

Rúbrica P7: 4 por estrategias, 4 por efectos/estrictez y 2 por condiciones de división y confluencia.

# Solucion P8
Derivaciones de IA con macros del curso:
- `(λp.p 1 2)true →β true 1 2 →β (λb.1)2 →β 1`.
- `(λx.λy.λz.+ x z)3 4 →β (λy.λz.+ 3 z)4 →β λz.+ 3 z`. El argumento 4 se descarta; las opciones λz.3+z y λz.+3z son equivalentes.
- Twice inc 5 → inc(inc 5) → inc 6 →7. Voraz reduce primero el argumento interior; normal/perezosa llegan al mismo 7 en este ejemplo puro, aunque la secuencia cambia.
- suma 0 1 → λf.λx.0 f(1 f x) → λf.λx.1 f x → λf.λx.f x ≡1.
[[Humano/Materias/EstructuraYSemantica22025/Practica Segundo Parcial/ejemplo_examen.pdf]] [[Humano/Materias/EstructuraYSemantica22025/Practica Segundo Parcial/ejerciciosSegundo.pdf]] [[Humano/Materias/EstructuraYSemantica22025/cap6/LP_Funcional.pdf]]

Alfa cambia nombres ligados sin captura; beta sustituye argumento por ocurrencias libres del formal; normal carece de redex. Ω=(λx.x x)(λy.y y)→(λy.y y)(λy.y y) y repite: la fuente documenta que no tiene forma normal. **Propuesta de IA pendiente de contrastar:** la unicidad se entiende salvo renombre de variables ligadas y bajo las reglas del cálculo, matiz no desarrollado en el original. [[Humano/Materias/EstructuraYSemantica22025/cap6/LP_Funcional.pdf]]

Rúbrica P8: 4 por resultados con términos completos, 4 por pasos beta/aritmética y 2 por captura y divergencia.

# Solucion P9
Código Scheme basado en la solución preexistente:
```scheme
(define (suma xs)
  (if (null? xs)
      0
      (+ (car xs) (suma (cdr xs)))))
```
En lista finita propia, cada llamada reduce su longitud; base vacía devuelve 0. Countdown construye descendentes hasta cero; append conserva orden de xs antes de ys; primeros aplica selección de primera componente a cada par. get_nth usa índice 1 para la cabeza, pero reserva 0 para ""; no define un resultado seguro para índice negativo, lista corta o vacía no cubierta. [[Humano/Materias/EstructuraYSemantica22025/Practica Segundo Parcial/ejemplo_segundo.pdf]] [[Humano/Materias/EstructuraYSemantica22025/cap6/LP_Funcional.pdf]] [[Humano/Materias/EstructuraYSemantica22025/Practica Segundo Parcial/ejerciciosSegundo.pdf]]

Con F=λf.λn.IF(ISZERO n)0(ADD n(f(PRED n))) y S=YF: S2→F(S)2→ADD 2(S1)→ADD 2(ADD 1(S0))→ADD 2(ADD 1 0)→3. Se elige primero la condición para no expandir la rama recursiva del caso cero. MCD 2 3→MCD 3 2→MCD 2 1→MCD 1 0→1, evaluando MOD a nivel de macro. El paquete no expande MOD como término Church completo; esta no es una demostración íntegra en lambda puro. [[Humano/Materias/EstructuraYSemantica22025/Practica Segundo Parcial/spejemplo2.excalidraw]] [[Humano/Materias/EstructuraYSemantica22025/Practica Segundo Parcial/spejemplo1.excalidraw]]

Rúbrica P9: 4 por algoritmo/listas, 4 por recursión y 2 por dominios y macros no expandidas.

# Solucion P10
Hecho: afirmación sin premisas; regla: conclusión condicionada a metas; consulta: metas por resolver. Unificación obtiene sustituciones compatibles. is evalúa aritmética instanciada. fail obliga a buscar alternativas y finalmente fracasa si no queda una. El corte restringe alternativas en su contexto; no equivale a detener todo el programa. **Propuesta de IA pendiente de contrastar:** cada `_` es independiente y no limita a una primera solución, frente a la formulación original del PDF. [[Humano/Materias/EstructuraYSemantica22025/cap7/Prolog.pdf]]

Código basado en fragmentos preexistentes:
```prolog
ultimo_elemento(E, [E]).
ultimo_elemento(E, [_|T]) :- ultimo_elemento(E, T).
longitud([], 0).
longitud([_|T], N) :- longitud(T, M), N is M + 1.
```
Dominio de uso para esta actividad: lista propia finita suministrada. ultimo_elemento falla en []; longitud de [] es 0. Con member/write/fail se visita 1,2,3, escribiendo cada uno; sin separadores se observa típicamente 123, y el objetivo compuesto termina en fracaso. El formato adicional del intérprete no se fija. [[Humano/Materias/EstructuraYSemantica22025/Practica Segundo Parcial/spejemplo2.excalidraw]] [[Humano/Materias/EstructuraYSemantica22025/Practica Segundo Parcial/ejemplo_examen.pdf]]

Maria está preparada por las tres actividades; Juan por tutor(maria,juan); Susana por tutor(juan,susana). Tomas está preparado por sabe_todo; Alfredo por actividades. En la variante con examen_facil toda persona también tiene esa vía de aprobación, posiblemente con pruebas duplicadas. En la variante sin definición de examen_facil no se presupone que la consulta a ese predicado sea false: según el entorno puede denunciarse indefinición. La enumeración completa con la regla recursiva y el orden dados puede no terminar; las derivaciones individuales no prueban terminación global. [[Humano/Materias/EstructuraYSemantica22025/cap7/Prolog.pdf]] [[Humano/Materias/EstructuraYSemantica22025/Practica Segundo Parcial/spejemplo1.excalidraw]]

Rúbrica P10: 4 por conceptos/código, 4 por pruebas/búsqueda y 2 por listas vacías, variantes y terminación.

# Solucion P11
Programa propuesto por IA para representar exclusivamente el modelo ficticio del enunciado; el nombre medicamento_modelo evita presentar sus resultados como indicaciones reales:
```prolog
padece(pedro, gripe).
padece(pedro, hepatitis).
padece(juan, hepatitis).
padece(maria, gripe).
padece(carlos, intoxicacion).
sintoma_de(fiebre, gripe).
sintoma_de(cansancio, hepatitis).
sintoma_de(diarrea, intoxicacion).
sintoma_de(cansancio, gripe).
suprime(aspirina, fiebre).
suprime(lomotil, diarrea).
alivia_modelo(F, E) :- sintoma_de(S, E), suprime(F, S).
medicamento_modelo(P, F) :- padece(P, E), alivia_modelo(F, E).
tiene_sintoma(P, S) :- padece(P, E), sintoma_de(S, E).
```
Consultas/resultados lógicos: padece(pedro,E) da gripe/hepatitis y padece(maria,E) gripe; padece(P,gripe) da pedro/maria; tiene_sintoma(pedro,S) da fiebre/cansancio, con cansancio demostrable por dos caminos; tiene_sintoma(P,diarrea) da carlos; tiene_sintoma(P,cansancio) da pedro,juan,maria como conjunto; medicamento_modelo(pedro,F) da aspirina; tiene_sintoma(juan,S),tiene_sintoma(maria,S) comparte cansancio. Conjuntos de respuestas no equivalen a secuencias sin duplicados. La fuente respalda los hechos ficticios y la regla solicitada, no su validez clínica. [[Humano/Materias/EstructuraYSemantica22025/Practica Segundo Parcial/EJERCICIOS_SEGUNDOP.pdf]]

Para divisibilidad, propuesta de IA:
```prolog
divide(2, 6).
divide(2, 12).
divide(3, 6).
divide(3, 12).
divide(6, N) :- divide(2, N), divide(3, N).
```
Existe múltiplo de 2: divide(2,_) tiene éxito. divide(D,6) da 2,3,6; son divisores conocidos por esta base, no todos los matemáticos —1 no fue codificado—. divide(6,N) da 6,12. La regla nueva no pretende definir divisibilidad para todos los enteros. [[Humano/Materias/EstructuraYSemantica22025/Practica Segundo Parcial/EJERCICIOS_SEGUNDOP.pdf]]

Rúbrica P11: 4 por hechos/reglas, 4 por consultas y 2 por duplicados, alcance del conocimiento y carácter ficticio.

# Solucion P12
Para a=[1,2,3,4], map de cuadrado produce [1,4,9,16]; select de pares produce [2,4]; inject con suma produce 10. Son derivaciones del código, sin ejecución. crapulo('847') suma 8+4+7=19, después 1+9=10 y finalmente 1+0=1; la salida construida es 847→1, con espacios según el puts original. MCD imperativo actualiza dos variables con restos; el funcional devuelve la llamada recursiva y termina al segundo argumento cero. [[Humano/Materias/EstructuraYSemantica22025/Practica Segundo Parcial/ejerciciosSegundo.pdf]] [[Humano/Materias/EstructuraYSemantica22025/cap6/LP_Funcional.pdf]]

Una función de alto orden recibe o devuelve funciones; map con un bloque/función de transformación es ejemplo. Una propuesta de IA sencilla es aplicar la misma operación de recorrido con cuadrado e incremento: reutiliza el esquema y cambia la transformación. La fuente sustenta funciones como datos y muestra map, no aporta una medición de ventaja. Code ofrece control/personalización con mayor trabajo; low code mezcla código y visualización con dependencia de plataforma; no code acelera casos simples y limita personalización. **Propuesta de IA pendiente de contrastar:** relativizar «no resuelve problemas complejos» a plataforma y requisitos; el original lo enuncia de forma absoluta. [[Humano/Materias/EstructuraYSemantica22025/cap6/LP_Funcional.pdf]] [[Humano/Materias/EstructuraYSemantica22025/Practica Segundo Parcial/spejemplo1.excalidraw]]

Sobre Matz hay una respuesta preexistente, pero falta la exposición: no puede confirmarse la atribución. Una clave aislada de ExamenPP1 sin opciones completas no permite reconstruir respuestas fiables. Tampoco se resuelve una pregunta sobre código ausente eligiendo la alternativa más plausible. [[Humano/Materias/EstructuraYSemantica22025/Practica Segundo Parcial/spejemplo1.excalidraw]] [[Humano/Materias/EstructuraYSemantica22025/Examenes pasados/ExamenPP1.excalidraw]] [[Humano/Materias/EstructuraYSemantica22025/Examenes pasados/ejemplo_examen1.pdf]]

Rúbrica P12: 4 por programas, 4 por comparación/alto orden y 2 por control de evidencia.

# Solucion S1
Aplicar P1: traducción previa, ejecución paso a paso y fuente→fuente en el modelo introductorio; sintaxis es forma, semántica significado. Criterios respaldados: adecuación al problema y capacidad expresiva/aprendizaje. Paradigmas: comandos/estado, objetos/mensajes, funciones y reglas/inferencia. Rúbrica: 6 por distinciones sin confundir paradigma con ejecución; 4 por criterios y ejemplos explicados. [[Humano/Materias/EstructuraYSemantica22025/cap1/Cap1_Introduccion.pdf]] [[Humano/Materias/EstructuraYSemantica22025/cap1/Cap 1. Teoría de valores y tipos#4. Concepto de transpilador, el caso de uso en Javascript]]

# Solucion S2
Cardinalidades: 6,5,8,8, respectivamente, bajo finitud y mapeos totales. Tree(A)=A+Tree(A)×Tree(A), con constructores distintos. La variable A varía el tipo de elementos de una familia; una variable de almacén contiene un valor durante ejecución. Rúbrica: 2 por cada cardinalidad —8—; 4 por Tree con alternativas etiquetadas; 3 por distinguir parámetros de tipo y valores. [[Humano/Materias/EstructuraYSemantica22025/cap2/TiposCompuestos.excalidraw]] [[Humano/Materias/EstructuraYSemantica22025/cap2/UnionDisyuntaRep.excalidraw]] [[Humano/Materias/EstructuraYSemantica22025/cap2/Mapeos.excalidraw]] [[Humano/Materias/EstructuraYSemantica22025/cap2/ConjuntoPotencia.excalidraw]] [[Humano/Materias/EstructuraYSemantica22025/cap2/cap2_Tipos.pdf]], página 21

# Solucion S3
q(3) imprime 6 en estático y 9 en dinámico: se selecciona s de definición o de la cadena de llamada. Alcance es disponibilidad del enlace; vida es existencia del objeto; tipado regula tipos/operaciones; almacenamiento se refiere a localizaciones y contenido. Referencia colgante accede después del fin de vida; flexible cambia rango al añadir elementos. Rúbrica: 6 por traza y enlaces; 6 por cuatro distinciones coherentes; 3 por ejemplos válidos. [[Humano/Materias/EstructuraYSemantica22025/Examenes pasados/Ejercicios_pp.pdf]] [[Humano/Materias/EstructuraYSemantica22025/cap3/Cap3_Nombre_Enlaces.pdf]] [[Humano/Materias/EstructuraYSemantica22025/cap4/cap4_Expresiones_Asignaciones.pdf]]

# Solucion S4
En ambos mecanismos i termina 3 y j termina 5, porque no hay aliasing. Referencia actualiza los actuales durante las asignaciones; valor-resultado intercambia copias y las devuelve al salir. Igual resultado final no implica mismo mecanismo observable. cand(false,expresión_fallida) normal obtiene false sin exigir segundo argumento; voraz lo exige antes, con el fallo supuesto explícitamente en el enunciado. cand necesita el primero; el segundo solo en la rama verdadera. **Propuesta de IA pendiente de contrastar:** una estrategia que falla/no termina no refuta por sí sola confluencia del cálculo puro; original del curso expresa independencia de resultados con condiciones poco precisas. Rúbrica: 7 por intercambio/momentos, 5 por evaluación/estrictez y 3 por condiciones. [[Humano/Materias/EstructuraYSemantica22025/Examenes pasados/Ejercicios_pp.pdf]] [[Humano/Materias/EstructuraYSemantica22025/cap5/Cap5_Subprogramas.pdf]], páginas 22–24

# Solucion S5
`(λx.λy.+ x ((λx.- x 3)y))5 6 →β (λy.+5((λx.- x 3)y))6 →β +5((λx.- x 3)6) →β +5(-6 3) →δ +5 3 →δ 8`. El x interior tiene su propio enlace. Suc0→β λf.λx.f(0 f x)→β λf.λx.f x≡1. MCD2 3→MCD3 2→MCD2 1→MCD1 0→1; cada paso recursivo usa YF→F(YF) y calcula el resto correspondiente. IF, ISZERO, MOD y numerales se usan como macros; MOD no está desarrollado íntegramente en el paquete. Rúbrica: 5 por beta y ámbitos, 5 por sucesor, 5 por restos/base y límite de expansión. [[Humano/Materias/EstructuraYSemantica22025/cap6/LP_Funcional.pdf]] [[Humano/Materias/EstructuraYSemantica22025/Practica Segundo Parcial/spejemplo1.excalidraw]]

# Solucion S6
Código y condiciones de listas: los de P10. member/write/fail escribe cada solución y termina fallando; ! poda alternativas dentro de su contexto. Código y consultas de divisibilidad: los de P11; múltiplos conocidos de 6: 6,12; divisores conocidos de 6: 2,3,6. No añadir 1 sin una regla o hecho. Rúbrica: 8 por bases, recursión y listas vacías; 6 por separar impresión, soluciones y fallo final; 6 por regla, consultas y límite de conocimiento. [[Humano/Materias/EstructuraYSemantica22025/Practica Segundo Parcial/spejemplo2.excalidraw]] [[Humano/Materias/EstructuraYSemantica22025/cap7/Prolog.pdf]] [[Humano/Materias/EstructuraYSemantica22025/Practica Segundo Parcial/ejemplo_examen.pdf]] [[Humano/Materias/EstructuraYSemantica22025/Practica Segundo Parcial/EJERCICIOS_SEGUNDOP.pdf]]

# Solucion S7
Map de cuadrado: [1,4,9,16]; select par: [2,4]; inject suma: 10. Map recibe una transformación y reutiliza el recorrido. En la comparación pueden desarrollarse control/personalización frente a coste de programación, y rapidez visual frente a dependencia/limitaciones de plataforma, sin universalizar tiempos ni complejidad. La atribución a Matz queda pendiente porque falta su exposición; el código ausente también queda pendiente. Rúbrica: 4 por operaciones y alto orden, 4 por comparación contextualizada y 2 por no inventar evidencia. [[Humano/Materias/EstructuraYSemantica22025/Practica Segundo Parcial/ejerciciosSegundo.pdf]] [[Humano/Materias/EstructuraYSemantica22025/Practica Segundo Parcial/spejemplo1.excalidraw]] [[Humano/Materias/EstructuraYSemantica22025/Practica Segundo Parcial/ejemplo_segundo.pdf]] [[Humano/Materias/EstructuraYSemantica22025/Examenes pasados/ejemplo_examen1.pdf]]

# Interpretación de resultados
Práctica: aplicar la rúbrica de 10 puntos por actividad. Simulacro: sumar los puntos de cada sección hasta 100. Una respuesta con resultado correcto y razonamiento incompatible recibe solo los puntos de resultado que correspondan; reconocer un dato faltante debe valorarse cuando realmente impide resolver. Son criterios del sistema, no calificaciones docentes. El material está generado; no se afirma publicación validada ni aceptación por el estudiante.

## Fuentes originales

- [[Humano/Materias/EstructuraYSemantica22025/cap1/Cap1_Introduccion.pdf]]
- [[Humano/Materias/EstructuraYSemantica22025/cap1/Cap 1. Teoría de valores y tipos]]
- [[Humano/Materias/EstructuraYSemantica22025/cap2/Cap 2. Teoría de valores y tipos]]
- [[Humano/Materias/EstructuraYSemantica22025/cap2/TiposCompuestos.excalidraw]]
- [[Humano/Materias/EstructuraYSemantica22025/cap2/UnionDisyuntaRep.excalidraw]]
- [[Humano/Materias/EstructuraYSemantica22025/cap2/Mapeos.excalidraw]]
- [[Humano/Materias/EstructuraYSemantica22025/cap2/ConjuntoPotencia.excalidraw]]
- [[Humano/Materias/EstructuraYSemantica22025/cap2/ResolPractica.excalidraw]]
- [[Humano/Materias/EstructuraYSemantica22025/cap2/TiposRecursivos.excalidraw]]
- [[Humano/Materias/EstructuraYSemantica22025/cap2/Ejemplo cadena.excalidraw]]
- [[Humano/Materias/EstructuraYSemantica22025/cap2/cap2_Tipos.pdf]]
- [[Humano/Materias/EstructuraYSemantica22025/cap3/Cap3_Nombre_Enlaces.pdf]]
- [[Humano/Materias/EstructuraYSemantica22025/cap4/cap4_Expresiones_Asignaciones.pdf]]
- [[Humano/Materias/EstructuraYSemantica22025/cap4/Comandos.excalidraw]]
- [[Humano/Materias/EstructuraYSemantica22025/cap5/Cap5_Subprogramas.pdf]]
- [[Humano/Materias/EstructuraYSemantica22025/cap5/Mecanismodepasodeparametros.excalidraw]]
- [[Humano/Materias/EstructuraYSemantica22025/cap5/OrdenDeEvaluacion.excalidraw]]
- [[Humano/Materias/EstructuraYSemantica22025/cap5/efectoColateral.excalidraw]]
- [[Humano/Materias/EstructuraYSemantica22025/cap6/LP_Funcional.pdf]]
- [[Humano/Materias/EstructuraYSemantica22025/cap7/Prolog.pdf]]
- [[Humano/Materias/EstructuraYSemantica22025/Examenes pasados/Ejercicios_pp.pdf]]
- [[Humano/Materias/EstructuraYSemantica22025/Examenes pasados/EJERCICIOS_2025.pdf]]
- [[Humano/Materias/EstructuraYSemantica22025/Examenes pasados/Drawing 2025-09-29 11.40.02.excalidraw]]
- [[Humano/Materias/EstructuraYSemantica22025/Examenes pasados/ExamenPP1.excalidraw]]
- [[Humano/Materias/EstructuraYSemantica22025/Examenes pasados/ejemplo_examen1.pdf]]
- [[Humano/Materias/EstructuraYSemantica22025/Practica Segundo Parcial/EJERCICIOS_SEGUNDOP.pdf]]
- [[Humano/Materias/EstructuraYSemantica22025/Practica Segundo Parcial/ejemplo_examen.pdf]]
- [[Humano/Materias/EstructuraYSemantica22025/Practica Segundo Parcial/ejemplo_segundo.pdf]]
- [[Humano/Materias/EstructuraYSemantica22025/Practica Segundo Parcial/ejerciciosSegundo.pdf]]
- [[Humano/Materias/EstructuraYSemantica22025/Practica Segundo Parcial/spejemplo1.excalidraw]]
- [[Humano/Materias/EstructuraYSemantica22025/Practica Segundo Parcial/spejemplo2.excalidraw]]

## Retroalimentación

Crea un comentario con `./estudiar.sh comentar`. Los comentarios se conservan fuera de esta nota para no perderlos al regenerar.
