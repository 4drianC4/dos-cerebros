---
origen: ia
estado: pendiente_revision_humana
perfil: estudio
materia: auditoria
tipo: apunte
ejecucion: 20261120T181713-f5e7066b
fuentes: ["Humano/Materias/Apuntes Evaluación y Auditoría/1. Introducción.md", "Humano/Materias/Apuntes Evaluación y Auditoría/1.2 Introducción.md", "Humano/Materias/Apuntes Evaluación y Auditoría/2.1 Técnicas de prueba de Software.md", "Humano/Materias/Apuntes Evaluación y Auditoría/6. Pruebas de usabilidad.md", "Humano/Materias/Apuntes Evaluación y Auditoría/Auditoria.md", "Humano/Materias/Apuntes Evaluación y Auditoría/Causa y Efecto.md", "Humano/Materias/Apuntes Evaluación y Auditoría/Complejidad de McCabe.md", "Humano/Materias/Apuntes Evaluación y Auditoría/Diseño de pruebas de caja negra BVA.md", "Humano/Materias/Apuntes Evaluación y Auditoría/Encuenstas.md", "Humano/Materias/Apuntes Evaluación y Auditoría/Evaluación y Auditoría.md", "Humano/Materias/Apuntes Evaluación y Auditoría/PLAN DE PRUEBAS.md", "Humano/Materias/Apuntes Evaluación y Auditoría/Pruebas de caja blanca.md", "Humano/Materias/Apuntes Evaluación y Auditoría/Pruebas del sistema (uat).md"]
tags: [dos-cerebros, ia, apunte]
---
# Evaluación y Auditoría de Sistemas: apunte integrado

> [!warning] Propuesta de IA
> Pendiente de revisión humana. No sustituye las fuentes ni acredita dominio.

[[Humano/Estudio/auditoria/00 - Mapa de estudio|Mapa de estudio]]

[[Humano/Estudio/auditoria/Observaciones/curso-integrado|Observaciones]] · [[Humano/Estudio/auditoria/Practicas/curso-integrado|Practicas]] · [[Humano/Estudio/auditoria/Simulacros/curso-integrado|Simulacros]] · [[Humano/Estudio/auditoria/Soluciones/curso-integrado|Soluciones]]

## Alcance y procedencia
Notas de clase: [[Humano/Materias/Apuntes Evaluación y Auditoría/1. Introducción]], [[Humano/Materias/Apuntes Evaluación y Auditoría/1.2 Introducción]], [[Humano/Materias/Apuntes Evaluación y Auditoría/2.1 Técnicas de prueba de Software]], [[Humano/Materias/Apuntes Evaluación y Auditoría/Complejidad de McCabe]], [[Humano/Materias/Apuntes Evaluación y Auditoría/Pruebas de caja blanca]], [[Humano/Materias/Apuntes Evaluación y Auditoría/Diseño de pruebas de caja negra BVA]], [[Humano/Materias/Apuntes Evaluación y Auditoría/Pruebas del sistema (uat)]], [[Humano/Materias/Apuntes Evaluación y Auditoría/6. Pruebas de usabilidad]], [[Humano/Materias/Apuntes Evaluación y Auditoría/Encuenstas]] y [[Humano/Materias/Apuntes Evaluación y Auditoría/Auditoria]]. «2.2», «Causa y Efecto» y «PLAN DE PRUEBAS» están vacías o solo tienen fecha. Dos fotografías de pizarra sin transcribir. Fechas históricas.

## 1. Estructura de la materia
**Evaluación de sistemas:** testing, estrategias de evaluación; diseño, ejecución y escritura de información. **Auditoría:** normas y regulaciones; metodología de auditoría de sistemas de información (ASI): introducción, tipos, ética profesional, campo de acción; etapas **planificación, ejecución y dictamen**; control interno informático (controles, modelos, tipos, **COBIT**); técnicas y herramientas. Evaluación histórica: primer parcial examen 80 % + prácticas 20 % (testing, automatización); segundo parcial examen 70 % + prácticas 30 % (auditoría de control interno informático). [[Humano/Materias/Apuntes Evaluación y Auditoría/1. Introducción]]

## 2. Evaluación y calidad
- Evitar palabras subjetivas («mejor», «bueno»): usar criterios objetivos. Preguntas como «¿qué tan bueno es?» son malas preguntas.
- **Evaluación:** cálculo o valoración de algo; emitir juicios exige conocimiento e información del objeto.
- **Objetivos de evaluar SI:** identificar fallos, comparar información de sistemas, determinar el impacto de una nueva característica.
- **Elementos clave:** objetivos (qué evaluar), producto o subproducto, herramientas y criterios (parámetros), resultados, solución.
- **Métricas:** medidas para ver progreso y ajustar planes. **Medición:** asignar símbolos a un atributo de una entidad mediante reglas. Ejemplo: entidad = programa en C++, atributo = complejidad, regla = notación Big O.
- **Calidad (ISO/IEC 9126):** totalidad de características de un producto de software que le confieren aptitud para satisfacer necesidades explícitas e implícitas. [[Humano/Materias/Apuntes Evaluación y Auditoría/1.2 Introducción]]

**Propuesta de IA pendiente de contrastar:** ISO/IEC 9126 fue reemplazada por **ISO/IEC 25010** (familia SQuaRE), que define características como adecuación funcional, eficiencia de desempeño, compatibilidad, usabilidad, fiabilidad, seguridad, mantenibilidad y portabilidad.

### Defecto, falta y falla (terminología de la fuente)
| Término | Fuente |
|---|---|
| Defecto | Comportamientos no deseados del sistema |
| Falta | En el código; causa un fallo de funcionamiento |
| Falla | Desviación identificada por el usuario final durante el uso |
| Error (usuario) | Diferencia entre resultado real y esperado |

**Propuesta de IA pendiente de contrastar:** en ISTQB la cadena es *error* humano (equivocación) → *defecto* (bug, falta en el artefacto) → *falla* (comportamiento observable incorrecto al ejecutar).

### Pruebas y principios
Probar es verificar que los resultados reales concuerden con los esperados; el testing busca y trata errores. Los **sistemas críticos** evitan pérdidas si funcionan bien. Principios registrados:
1. Las pruebas revelan la presencia de bugs (no su ausencia).
2. Es imposible probarlo todo.
3. Cuanto antes se pruebe, mejor (menor costo de corrección).
4. Agrupación de defectos: los bugs vienen «en pandilla».
5. Paradoja del pesticida: repetir las mismas pruebas deja de encontrar defectos; ajustar el plan.
6. *(La fuente salta del 5 al 7.)*
7. Las pruebas dependen del contexto.

**Propuesta de IA pendiente de contrastar:** el principio faltante en la lista ISTQB es «**la falacia de la ausencia de errores**»: un sistema sin defectos conocidos puede ser inútil si no satisface las necesidades del usuario. [[Humano/Materias/Apuntes Evaluación y Auditoría/1.2 Introducción#22/02]]

## 3. Ciclo de vida y modelos
**SDLC:** requerimientos → diseño → codificación → pruebas (verificación y validación) → soporte y mantenimiento. Modelos: **cascada** (secuencial; evaluación en integración y pruebas), **espiral** (prototipos; ciclos de desarrollo, evaluación y refinamiento), **modelo en V** (la rama izquierda es descendente y la derecha ascendente; toda revisión de documentos es prueba estática). [[Humano/Materias/Apuntes Evaluación y Auditoría/2.1 Técnicas de prueba de Software]]

**Propuesta de IA pendiente de contrastar — correspondencias del modelo en V:** requisitos ↔ pruebas de aceptación; diseño del sistema ↔ pruebas de sistema; diseño arquitectónico ↔ integración; diseño detallado ↔ pruebas unitarias.

**Proceso de pruebas (ágil, según la fuente):** plan de prueba (tiempo, personas, software, recursos) → diseño (salidas esperadas y reales) → entorno → ejecución sistemática → gestión de defectos → retesting y regresión → informe (métricas, errores) → finalización → entrega del informe.

**Tipos de prueba:** funcionales, unitarias, integración, no funcionales, rendimiento, usabilidad, compatibilidad, disponibilidad, estáticas. **Pruebas unitarias:** mínima cantidad que cubra todas las posibilidades; aisladas y automatizadas; cobertura de todas las rutas; independientes; fáciles de mantener.

**Pensamiento crítico:** analizar, evaluar y cuestionar información y argumentos; evaluar evidencias y sacar conclusiones fundamentadas.

## 4. Caja blanca y complejidad ciclomática
Caja blanca (de cristal) requiere conocimiento técnico, lenguaje, software base y herramientas. **Cobertura de sentencias:** mínimo de casos con máxima probabilidad de encontrar errores; probar cada decisión. [[Humano/Materias/Apuntes Evaluación y Auditoría/Pruebas de caja blanca]]

Complejidad de McCabe: a mayor complejidad, más difícil de mantener. Fórmulas:
- `V(G) = P + 1` (P = nodos predicado o decisiones).
- `V(G) = Regiones + 1` (fuente). **Propuesta de IA pendiente de contrastar:** la forma habitual es `V(G) = número de regiones` contando la región exterior; «+1» aplica si no se cuenta la exterior.
- `V(G) = A − N + 2` (aristas menos nodos más 2).
- `V(G) ≤ 10` indica un programa simple. [[Humano/Materias/Apuntes Evaluación y Auditoría/Complejidad de McCabe]]

Un **camino independiente** incluye al menos una arista no recorrida por caminos anteriores. V(G) da el número mínimo de casos para cubrir caminos independientes; se genera un caso por camino (el ejemplo de diapositivas da V(G) = 4, no disponible).

**Ejemplo (Propuesta de IA pendiente de contrastar):**
```
si (a > 0) entonces        // decisión 1
   mientras (b < 10)       // decisión 2
      b = b + a
si (b == 10) imprimir("ok") // decisión 3
```
P = 3 → V(G) = 4 → cuatro caminos independientes y al menos cuatro casos de prueba.

## 5. Caja negra
Técnicas: particiones de equivalencia (la fuente escribe «por equipo»), grafos causa-efecto, análisis de valores límite (BVA), pruebas por intuición, usabilidad. Un **caso de prueba** = entrada + salida esperada + salida real. [[Humano/Materias/Apuntes Evaluación y Auditoría/Diseño de pruebas de caja negra BVA]] [[Humano/Materias/Apuntes Evaluación y Auditoría/6. Pruebas de usabilidad]]

**Clases de equivalencia (fuente):**
1. **Rango:** edad 18 ≤ años ≤ 60 → 1 clase válida y 2 no válidas (menor de 18, mayor de 60).
2. **Conjunto de valores:** moto 3 Bs, auto 5 Bs, camión 10 Bs → una clase válida por valor más una no válida.
3. **Lógico:** apellido de casada, puede estar en blanco → válida en blanco, válida con caracteres, no válida con números.

**BVA (Propuesta de IA pendiente de contrastar):** probar en y alrededor de los límites: 17, 18, 19, 59, 60, 61.

**Tablas de decisión / causa-efecto:** solo el título aparece en la fuente.

## 6. Pruebas de sistema, aceptación y usabilidad
Alfa (internas, equipo o testers), beta (usuarios reales en escenario real), aceptación. Las pruebas de carga y estrés se aplican sobre todo a sistemas web. [[Humano/Materias/Apuntes Evaluación y Auditoría/Pruebas del sistema (uat)]] (La fuente dice que las no funcionales «se centran en las funcionalidades», posible error: se centran en atributos de calidad.)

**Usabilidad:** pruebas de caja negra que descubren problemas de factor humano, consecuencia de defectos de diseño o ergonomía. Preguntas guía: ¿la interfaz se adapta a la educación y presiones del usuario?, ¿las salidas son significativas y respetuosas?, ¿los mensajes de error son sencillos?, ¿hay integridad conceptual, coherencia y uniformidad de sintaxis? Consideraciones: ir más allá de opiniones; plan con escenarios reales y repetibles; observar, grabar, tomar notas; cuestionarios. Usuarios: mercado general → usuarios al azar («pruebas de pasillo»); software específico → usuarios del dominio. Todo sistema nuevo requiere aprendizaje; si no sigue estándares, no será usable. [[Humano/Materias/Apuntes Evaluación y Auditoría/6. Pruebas de usabilidad]]

**Propuesta de IA pendiente de contrastar:** a la pregunta «¿cuántos usuarios?», Nielsen sugiere que unas 5 personas por ronda descubren la mayoría de problemas, repitiendo rondas iterativas.

## 7. Auditoría de sistemas de información
Metodología ASI: **planificación → ejecución → dictamen**; técnicas: recopilación, análisis y presentación de informe. Los objetivos se redactan **empezando con un verbo** como evaluar, auditar, comprobar, probar, analizar, identificar, promover, proponer, clasificar, examinar. No usar: implementar, automatizar, modificar, adiestrar, mantener (son acciones de desarrollo, no de auditoría). [[Humano/Materias/Apuntes Evaluación y Auditoría/Auditoria]]

**Recopilación y representación de información:** encuestas (entrevistas y cuestionarios), inventarios (ej. tabla de empleados: código, apellido, nombre, sueldo, cargo, fecha de ingreso), matriz de evaluación o rúbrica, lista de verificación; representación con FODA, roseta, árbol de problemas, diagrama de pez (Ishikawa) y gráficos estadísticos. [[Humano/Materias/Apuntes Evaluación y Auditoría/Encuenstas]]

**Propuesta de IA pendiente de contrastar:** COBIT (ISACA) es un marco de gobierno y gestión de TI que organiza objetivos de control por dominios; se usa como referencia de controles en la etapa de ejecución.

## Información que falta
Grafos causa-efecto, plan de pruebas, diapositivas del ejemplo V(G)=4, control interno y COBIT (solo títulos), dos fotografías.

## Fuentes registradas

- [[Humano/Materias/Apuntes Evaluación y Auditoría/1. Introducción]]
- [[Humano/Materias/Apuntes Evaluación y Auditoría/1.2 Introducción]]
- [[Humano/Materias/Apuntes Evaluación y Auditoría/2.1 Técnicas de prueba de Software]]
- [[Humano/Materias/Apuntes Evaluación y Auditoría/6. Pruebas de usabilidad]]
- [[Humano/Materias/Apuntes Evaluación y Auditoría/Auditoria]]
- [[Humano/Materias/Apuntes Evaluación y Auditoría/Causa y Efecto]]
- [[Humano/Materias/Apuntes Evaluación y Auditoría/Complejidad de McCabe]]
- [[Humano/Materias/Apuntes Evaluación y Auditoría/Diseño de pruebas de caja negra BVA]]
- [[Humano/Materias/Apuntes Evaluación y Auditoría/Encuenstas]]
- [[Humano/Materias/Apuntes Evaluación y Auditoría/Evaluación y Auditoría]]
- [[Humano/Materias/Apuntes Evaluación y Auditoría/PLAN DE PRUEBAS]]
- [[Humano/Materias/Apuntes Evaluación y Auditoría/Pruebas de caja blanca]]
- [[Humano/Materias/Apuntes Evaluación y Auditoría/Pruebas del sistema (uat)]]

## Retroalimentación

Crea un comentario con el script `comentar`. Los comentarios se conservan fuera de esta nota para no perderlos al regenerar.
