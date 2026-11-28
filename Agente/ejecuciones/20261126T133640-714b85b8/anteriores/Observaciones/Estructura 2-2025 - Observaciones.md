---
origen: ia
estado: pendiente_revision_humana
perfil: estudio
materia: estructura
tipo: observaciones
ejecucion: 20261126T094230-d6bec732
fuentes: ["Humano/Materias/EstructuraYSemantica22025/-IMPORTANTES.md", "Humano/Materias/EstructuraYSemantica22025/cap1/Cap 1. Teoría de valores y tipos.md", "Humano/Materias/EstructuraYSemantica22025/cap2/Cap 2. Teoría de valores y tipos.md", "Humano/Materias/EstructuraYSemantica22025/cap2/Ejemplo cadena.excalidraw.md", "Humano/Materias/EstructuraYSemantica22025/cap2/cap2_Tipos.pdf", "Humano/Materias/EstructuraYSemantica22025/cap4/cap4. Expresiones y sentencias de asignación - Expresiones y comandos.md", "Humano/Materias/EstructuraYSemantica22025/cap4/cap4_Expresiones_Asignaciones.pdf", "Humano/Materias/EstructuraYSemantica22025/cap5/Cap5_Subprogramas.pdf", "Humano/Materias/EstructuraYSemantica22025/cap5/OrdenDeEvaluacion.excalidraw.md", "Humano/Materias/EstructuraYSemantica22025/cap5/PasoDeParametrosPorDefinicion.excalidraw.md", "Humano/Materias/EstructuraYSemantica22025/cap6/Cap6. Lenguajes de programación funcional.md", "Humano/Materias/EstructuraYSemantica22025/cap6/LP_Funcional.pdf", "Humano/Materias/EstructuraYSemantica22025/cap7/cap8. Prolog.md", "Humano/Materias/EstructuraYSemantica22025/cap7/Prolog.pdf", "Humano/Materias/EstructuraYSemantica22025/cap7/Drawing 2025-11-06 11.38.14.excalidraw.md", "Humano/Materias/EstructuraYSemantica22025/Examenes pasados/EJERCICIOS_2025.pdf", "Humano/Materias/EstructuraYSemantica22025/Examenes pasados/Drawing 2025-09-29 11.40.02.excalidraw.md", "Humano/Materias/EstructuraYSemantica22025/Examenes pasados/ExamenPP1.excalidraw.md", "Humano/Materias/EstructuraYSemantica22025/Examenes pasados/ejemplo_examen1.pdf", "Humano/Materias/EstructuraYSemantica22025/Practica Segundo Parcial/EX_SEG.pdf", "Humano/Materias/EstructuraYSemantica22025/Practica Segundo Parcial/ejemplo_examen.pdf", "Humano/Materias/EstructuraYSemantica22025/Practica Segundo Parcial/ejemplo_segundo.pdf", "Humano/Materias/EstructuraYSemantica22025/Practica Segundo Parcial/spejemplo1.excalidraw.md", "Humano/Materias/EstructuraYSemantica22025/Practica Segundo Parcial/spejemplo2.excalidraw.md"]
tags: [dos-cerebros, ia, observaciones, estructura]
---
# Vacíos, discrepancias y pautas para contrastar el curso

> [!warning] Propuesta de IA
> Pendiente de revisión humana. No sustituye las fuentes ni acredita dominio.

[[Humano/Estudio/estructura/Estructura 2-2025 - Mapa de estudio|Mapa de estudio]] · [[Humano/Estudio/estructura/Practicas/Estructura 2-2025 - Práctica|Práctica]] · [[Humano/Estudio/estructura/Simulacros/Estructura 2-2025 - Simulacro|Simulacro]] · [[Humano/Estudio/estructura/Soluciones/Estructura 2-2025 - Soluciones|Soluciones]]

# Estado de revisión
Observaciones generadas por IA, sin ejecución de programas ni revisión visual. Evidencia significa texto efectivamente entregado; una propuesta no cambia ni valida el original.

# Evidencia de inconsistencias internas
1. Administración: el laboratorio dice siete preguntas, pero enumera ocho. El segundo parcial aparece como 11/27 de diciembre y también 27 de noviembre. Son registros históricos incompatibles, no fechas vigentes. [[Humano/Materias/EstructuraYSemantica22025/-IMPORTANTES#Modalidad laboratorio]] [[Humano/Materias/EstructuraYSemantica22025/-IMPORTANTES#Segundo parcial]]
2. Vectores: el pseudoprograma normal divide por la suma 15 cuando c=(3,5,7). La extracción de la solución dice (1/5,1/3,1/7), que no coincide con esas instrucciones. La variante Ada divide por norma euclídea y comienza con ceros: es otro algoritmo y otro caso. [[Humano/Materias/EstructuraYSemantica22025/Examenes pasados/EJERCICIOS_2025.pdf]] [[Humano/Materias/EstructuraYSemantica22025/Examenes pasados/Drawing 2025-09-29 11.40.02.excalidraw]]
3. Condicionales: `if x>y then y else x` en la nota y `if x>y then x else y` en diapositivas seleccionan extremos diferentes; ambos pueden ser expresiones válidas, pero no representan la misma función. [[Humano/Materias/EstructuraYSemantica22025/cap4/cap4. Expresiones y sentencias de asignación - Expresiones y comandos#Expresiones condicionales]] [[Humano/Materias/EstructuraYSemantica22025/cap4/cap4_Expresiones_Asignaciones.pdf]], página 10
4. Sintaxis: adiciomar/adicionar, normaliza/normalize, `def operacion(ab)` usando a,b, `std: cout`, un `.)` sobrante en ultimo_elemento y varios `isX` requieren cotejo; no se presentan como programas probados. [[Humano/Materias/EstructuraYSemantica22025/Examenes pasados/EJERCICIOS_2025.pdf]] [[Humano/Materias/EstructuraYSemantica22025/Examenes pasados/Drawing 2025-09-29 11.40.02.excalidraw]] [[Humano/Materias/EstructuraYSemantica22025/Practica Segundo Parcial/spejemplo2.excalidraw]] [[Humano/Materias/EstructuraYSemantica22025/cap7/Prolog.pdf]]
5. En la selección lambda, `λz.3+z` y `λz.+ 3 z` son dos escrituras de la misma alternativa bajo la notación aritmética utilizada. La pregunta no tiene una opción única por contenido. [[Humano/Materias/EstructuraYSemantica22025/Practica Segundo Parcial/ejemplo_examen.pdf]] [[Humano/Materias/EstructuraYSemantica22025/Practica Segundo Parcial/ejemplo_segundo.pdf]]
6. La base de aprobados tiene una variante con examen_facil y otra que solo lo menciona. Su orden recursivo puede dificultar enumerar todas las respuestas; no basta obtener una solución para afirmar que la búsqueda completa termina. [[Humano/Materias/EstructuraYSemantica22025/cap7/Prolog.pdf]] [[Humano/Materias/EstructuraYSemantica22025/Practica Segundo Parcial/spejemplo1.excalidraw]]

# Propuestas de IA pendientes de contrastar
Cada entrada conserva la afirmación original; la fuente citada respalda ese original, no la corrección propuesta.

1. Original: un tipo tiene operaciones cuyos resultados pertenecen al mismo conjunto. **Propuesta de IA pendiente de contrastar:** distinguir operaciones cerradas y operaciones con otros tipos de resultado; una comparación numérica puede producir un booleano. La definición suministrada resulta demasiado restrictiva como regla general. [[Humano/Materias/EstructuraYSemantica22025/cap2/Cap 2. Teoría de valores y tipos]]
2. Original: Python pasa a entero largo al desbordar int. **Propuesta de IA pendiente de contrastar:** identificar la versión; la distinción histórica int/long no debe enseñarse sin ese dato. [[Humano/Materias/EstructuraYSemantica22025/cap2/cap2_Tipos.pdf]], página 4
3. Originales: una lista no permite índice; las cadenas Prolog son listas de caracteres; tamaños diferentes impiden comparar cadenas. **Propuesta de IA pendiente de contrastar:** separar estructura abstracta, implementación, operaciones del lenguaje y versión. No deducir igualdad, concatenación o complejidad solo del nombre lista/cadena. [[Humano/Materias/EstructuraYSemantica22025/cap2/Cap 2. Teoría de valores y tipos#Cadenas]] [[Humano/Materias/EstructuraYSemantica22025/cap2/Ejemplo cadena.excalidraw]]
4. Original: «variables pila (o del montón)». **Propuesta de IA pendiente de contrastar:** separar pila y montón y distinguir almacenamiento, alcance y vida. El PDF usa la equivalencia problemática; no se borra del registro. [[Humano/Materias/EstructuraYSemantica22025/cap4/cap4_Expresiones_Asignaciones.pdf]], página 19
5. Original: programación funcional sin variables, ciclos ni efectos y con evaluación floja como rasgo general. **Propuesta de IA pendiente de contrastar:** presentar esas propiedades como modelo puro o decisiones de ciertos lenguajes. Las propias fuentes incluyen Scheme y ML y ejemplos de evaluación de argumentos. [[Humano/Materias/EstructuraYSemantica22025/cap6/Cap6. Lenguajes de programación funcional#Características de la programación funcional]] [[Humano/Materias/EstructuraYSemantica22025/cap6/LP_Funcional.pdf]]
6. Original: error bajo evaluación voraz y éxito bajo normal significa que no se cumple Church–Rosser. **Propuesta de IA pendiente de contrastar:** separar confluencia, existencia de forma normal, estrategia para encontrarla y comportamiento con efectos. No afirmar que todas las estrategias terminan porque el resultado, cuando existe, sea único. [[Humano/Materias/EstructuraYSemantica22025/cap5/OrdenDeEvaluacion.excalidraw]] [[Humano/Materias/EstructuraYSemantica22025/cap5/Cap5_Subprogramas.pdf]], página 24
7. Original: `&` significa usar punteros. **Propuesta de IA pendiente de contrastar:** en el ejemplo C++ `int &x` declara referencia; no equiparar su sintaxis con `int *x`. [[Humano/Materias/EstructuraYSemantica22025/cap5/PasoDeParametrosPorDefinicion.excalidraw]]
8. Original: si alguna premisa de una cláusula de Horn es falsa, se puede inferir falsa la conclusión. **Propuesta de IA pendiente de contrastar:** de A1∧…∧An→A0 no se deduce ¬A0 al fallar una premisa; puede haber otras pruebas. Diferenciar falsedad lógica y fracaso operacional. [[Humano/Materias/EstructuraYSemantica22025/cap7/Prolog.pdf]]
9. Original: `_` fuerza la primera y única sustitución; no unificar produce error; `mujer(x)` devuelve x=ana. **Propuesta de IA pendiente de contrastar:** cada `_` debe tratarse como variable anónima independiente; su presencia no poda por sí misma la búsqueda. Distinguir fallo de unificación de error, y revisar el uso de mayúsculas para variables Prolog y minúsculas para átomos. [[Humano/Materias/EstructuraYSemantica22025/cap7/Prolog.pdf]] [[Humano/Materias/EstructuraYSemantica22025/cap7/Drawing 2025-11-06 11.38.14.excalidraw]] [[Humano/Materias/EstructuraYSemantica22025/cap7/cap8. Prolog#Hechos]]
10. Original: `X is sqr(4)` produce 2.0. **Propuesta de IA pendiente de contrastar:** verificar nombre y disponibilidad de la función; el texto puede confundir cuadrado y raíz. No atribuir 2.0 al fragmento sin conocer el intérprete. [[Humano/Materias/EstructuraYSemantica22025/cap7/Prolog.pdf]]
11. Original: el condicional con f(3),g(4),g(6) imprime f,g,g bajo voracidad. **Propuesta de IA pendiente de contrastar:** distinguir condicional especial de función ordinaria; en la interpretación usual de if solo se ejecuta una rama. Falta especificación para validar la traza preexistente. [[Humano/Materias/EstructuraYSemantica22025/Examenes pasados/Drawing 2025-09-29 11.40.02.excalidraw]]
12. Original: low code no resuelve problemas complejos; tipado dinámico siempre implica ejecución más lenta. **Propuesta de IA pendiente de contrastar:** presentar dependencias de plataforma, implementación y caso de uso; las fuentes no aportan mediciones ni condiciones para esas generalizaciones. [[Humano/Materias/EstructuraYSemantica22025/Practica Segundo Parcial/spejemplo1.excalidraw]] [[Humano/Materias/EstructuraYSemantica22025/cap2/cap2_Tipos.pdf]], páginas 18–19
13. Original: transpilación TypeScript→JavaScript para compatibilidad con navegadores antiguos. **Propuesta de IA pendiente de contrastar:** separar eliminación de tipos, transformación de sintaxis y compatibilidad de funcionalidades disponibles. [[Humano/Materias/EstructuraYSemantica22025/cap1/Cap 1. Teoría de valores y tipos#4. Concepto de transpilador, el caso de uso en Javascript]]

# Vacíos que el paquete no resuelve
Faltan imágenes incrustadas, código completo de varias preguntas, la tabla visual de precedencias, el ejemplo 25 completo, la exposición de Matz, un manual C++ y desarrollos completos de MOD en Church. Las trazas de ExamenPP1 no permiten asociar resultados con programas. La condición de elegir lenguajes no vistos en clase no puede verificarse con la lista parcial. Las fórmulas de alfa y factorial necesitan revisión de captura y paréntesis. Estos puntos quedan pendientes, sin recurrir a fuentes externas. [[Humano/Materias/EstructuraYSemantica22025/-IMPORTANTES#Modalidad laboratorio]] [[Humano/Materias/EstructuraYSemantica22025/Examenes pasados/ExamenPP1.excalidraw]] [[Humano/Materias/EstructuraYSemantica22025/Examenes pasados/ejemplo_examen1.pdf]] [[Humano/Materias/EstructuraYSemantica22025/Practica Segundo Parcial/EX_SEG.pdf]] [[Humano/Materias/EstructuraYSemantica22025/Practica Segundo Parcial/ejemplo_segundo.pdf]] [[Humano/Materias/EstructuraYSemantica22025/cap6/LP_Funcional.pdf]]

# Pautas de estudio
Primero recuperar definiciones sin apuntes; después contrastarlas con ejemplos. Separar cuatro pares: tipado/alcance, expresión/comando, alcance/vida, referencia/valor-resultado. Para cada traza anotar ambiente, almacén, parámetros y momento de copia; para lambda, marcar variables libres, redex y regla usada; para Prolog, registrar consulta, sustituciones, alternativas y dominio. Mantener aparte los ítems sin imagen en lugar de adivinar su opción. Son pautas propuestas por IA, no resultados demostrados de mejora educativa.

## Fuentes originales

- [[Humano/Materias/EstructuraYSemantica22025/-IMPORTANTES]]
- [[Humano/Materias/EstructuraYSemantica22025/cap1/Cap 1. Teoría de valores y tipos]]
- [[Humano/Materias/EstructuraYSemantica22025/cap2/Cap 2. Teoría de valores y tipos]]
- [[Humano/Materias/EstructuraYSemantica22025/cap2/Ejemplo cadena.excalidraw]]
- [[Humano/Materias/EstructuraYSemantica22025/cap2/cap2_Tipos.pdf]]
- [[Humano/Materias/EstructuraYSemantica22025/cap4/cap4. Expresiones y sentencias de asignación - Expresiones y comandos]]
- [[Humano/Materias/EstructuraYSemantica22025/cap4/cap4_Expresiones_Asignaciones.pdf]]
- [[Humano/Materias/EstructuraYSemantica22025/cap5/Cap5_Subprogramas.pdf]]
- [[Humano/Materias/EstructuraYSemantica22025/cap5/OrdenDeEvaluacion.excalidraw]]
- [[Humano/Materias/EstructuraYSemantica22025/cap5/PasoDeParametrosPorDefinicion.excalidraw]]
- [[Humano/Materias/EstructuraYSemantica22025/cap6/Cap6. Lenguajes de programación funcional]]
- [[Humano/Materias/EstructuraYSemantica22025/cap6/LP_Funcional.pdf]]
- [[Humano/Materias/EstructuraYSemantica22025/cap7/cap8. Prolog]]
- [[Humano/Materias/EstructuraYSemantica22025/cap7/Prolog.pdf]]
- [[Humano/Materias/EstructuraYSemantica22025/cap7/Drawing 2025-11-06 11.38.14.excalidraw]]
- [[Humano/Materias/EstructuraYSemantica22025/Examenes pasados/EJERCICIOS_2025.pdf]]
- [[Humano/Materias/EstructuraYSemantica22025/Examenes pasados/Drawing 2025-09-29 11.40.02.excalidraw]]
- [[Humano/Materias/EstructuraYSemantica22025/Examenes pasados/ExamenPP1.excalidraw]]
- [[Humano/Materias/EstructuraYSemantica22025/Examenes pasados/ejemplo_examen1.pdf]]
- [[Humano/Materias/EstructuraYSemantica22025/Practica Segundo Parcial/EX_SEG.pdf]]
- [[Humano/Materias/EstructuraYSemantica22025/Practica Segundo Parcial/ejemplo_examen.pdf]]
- [[Humano/Materias/EstructuraYSemantica22025/Practica Segundo Parcial/ejemplo_segundo.pdf]]
- [[Humano/Materias/EstructuraYSemantica22025/Practica Segundo Parcial/spejemplo1.excalidraw]]
- [[Humano/Materias/EstructuraYSemantica22025/Practica Segundo Parcial/spejemplo2.excalidraw]]

## Retroalimentación

Crea un comentario con `./estudiar.sh comentar`. Los comentarios se conservan fuera de esta nota para no perderlos al regenerar.
