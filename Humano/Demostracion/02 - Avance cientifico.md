---
tags: [dos-cerebros, investigacion, avance]
---
# Dos cerebros piensan mejor que uno

## Método de estudio con Obsidian, IA y retroalimentación humana

**Autor:** Adrian Rafael Camara Reque.  
**Carrera:** Ingeniería Informática.  
**Institución:** Universidad Mayor de San Simon.

**Estado:** avance de diseño e implementación. No es todavía un artículo de resultados educativos. Formato de entrega pendiente de definir con el docente.

## Resumen provisional

Se presenta un prototipo de apoyo al estudio que organiza una bóveda de Obsidian en dos espacios complementarios: Humano, que reúne fuentes preexistentes y materiales para el estudiante, y Agente, que contiene instrucciones, contexto, criterios de calidad e historial de procesamiento. El prototipo conserva los archivos originales y produce apuntes, observaciones, práctica y simulacros con soluciones separadas. Los enlaces entre notas permiten navegar desde los recursos de estudio hacia sus fuentes. Los comentarios del estudiante se convierten en solicitudes de corrección trazables. El caso inicial comprende materiales de tres asignaturas universitarias. En esta etapa se evalúan preservación, separación de perfiles y funcionamiento del flujo; la utilidad pedagógica y el efecto sobre aprendizaje quedan pendientes de evaluación. La denominación «dos cerebros» es una metáfora de colaboración, no una explicación neurobiológica.

## Problema

Una bóveda puede acumular notas, diapositivas, capturas y ejercicios sin una ruta explícita para estudiar. Incorporar IA añade la necesidad de distinguir los materiales originales de las explicaciones generadas, rastrear sus fuentes y permitir correcciones. En el caso del autor se propone aprovechar su uso previo del grafo; esa experiencia personal motiva la propuesta, pero no constituye evidencia de eficacia.

## Pregunta de investigación

¿Cómo diseñar y evaluar un flujo de estudio con Obsidian e IA que preserve fuentes, facilite la navegación entre conceptos y permita al estudiante revisar y corregir los materiales generados?

## Objetivo general

Diseñar e implementar un prototipo de estudio con separación entre aportes humanos e instrucciones del agente, generación trazable y retroalimentación humana.

## Objetivos específicos

1. Inventariar y preservar materiales de tres asignaturas sin sustituir sus originales.
2. Generar materiales de estudio identificados como IA y vinculados a fuentes.
3. Organizar rutas de navegación mediante enlaces, mapas y grafo local.
4. Implementar comentarios, correcciones y conservación de versiones anteriores.
5. Definir una evaluación que distinga funcionamiento técnico de aprendizaje.

## Fundamento inicial y decisiones de diseño

Karpicke y Blunt (2011) compararon recuperación de información y estudio con mapas conceptuales, encontrando ventajas de recuperación en las condiciones experimentales evaluadas. Esto motiva incluir ejercicios sin consulta y soluciones separadas. No prueba que el grafo de Obsidian carezca de valor ni que este prototipo sea eficaz; la navegación y la práctica cumplen funciones diferentes. [Artículo original](https://doi.org/10.1126/science.1199327); [copia del artículo consultada](https://www.bates.edu/research/files/2018/07/science.1199327.full_.pdf).

Bastani y colaboradores (2025) estudiaron tutores de IA en matemáticas de secundaria y encontraron diferencias entre rendimiento asistido y desempeño posterior sin asistencia, según el diseño del tutor. Como decisión de diseño derivada de ese antecedente, este prototipo separa preguntas y soluciones y propone una evaluación sin IA. No se extrapolan sus resultados a estas asignaturas universitarias. [Artículo original en PNAS](https://www.pnas.org/doi/10.1073/pnas.2422633122).

La documentación de Obsidian describe el grafo como una representación de enlaces entre notas y permite abrir notas desde sus nodos. Aquí se utiliza como mecanismo de navegación, sin atribuir automáticamente significado pedagógico a cada arista. [Documentación oficial del grafo](https://obsidian.md/help/plugins/graph).

Estas referencias son un punto de partida; no se ha realizado una revisión sistemática de literatura.

## Método del avance

**Diseño:** desarrollo de prototipo con caso personal de uso. No se presenta como experimento controlado ni como revisión sistemática.

**Corpus:** primer avance con Algoritmos, Automatas y EstructuraYSemantica22025; ampliado el 20 de noviembre de 2026 a las 13 materias de la carrera, trasladadas a Humano/Materias (cerebro Humano) sin cambiar su contenido. Los materiales son preexistentes; no se verificó la autoría de cada nota. Las carpetas de trabajo y clientes quedan fuera del contexto procesado.

**Procedimiento:** inventario con hash SHA-256; extracción textual; preparación de paquetes por materia; generación estructurada con Codex; validación local de referencias y destinos; publicación separada; comentario del estudiante; corrección del resultado con versión anterior conservada.

**Reproducibilidad:** las solicitudes, respuestas, fuentes y publicaciones se conservan en Agente/ejecuciones. El modelo efectivo y su configuración se consultan en cada registro; no se asume que generaciones posteriores sean idénticas.

## Ampliación a 13 materias (20 de noviembre de 2026)

| Indicador | Valor |
|---|---:|
| Materias registradas | 13 |
| Archivos originales inventariados | 459 |
| Originales alterados respecto al inventario vigente | 0 |
| Apuntes mejorados por tema (26 de noviembre) | 100 |
| Observaciones, prácticas y soluciones por tema (26 de noviembre) | 100 de cada una |
| Simulacros por materia, con sus soluciones | 13 |
| Notas de IA con fuentes enlazadas | 426 |
| Pruebas locales | 27/27 |

**Revisión del 26 de noviembre:** el apunte único por materia se reemplazó por **apuntes mejorados por tema**: todos los apuntes originales reescritos, corregidos y ampliados con conocimiento del modelo (las secciones añadidas llevan ➕ y las correcciones un aviso que cita lo que decía el original). Después, también las **observaciones, prácticas y soluciones pasaron a ser por tema**: cada uno de los 100 temas tiene su apunte, sus observaciones, su práctica y sus soluciones con el mismo título; el simulacro queda como evaluación final de cada materia. Los nombres de archivo empiezan por la materia para que la búsqueda no las mezcle. El controlador avisa si alguna fuente con texto no queda citada por ningún apunte.

Las diez materias nuevas se procesaron con el mismo controlador y validación; los productos fueron redactados por un agente interactivo (Claude Code) y publicados con `aplicar-carpeta`, que deja el motor registrado en cada ejecución. Las fuentes de varias materias son muy breves (IA 2 y PLN tienen una sola nota), por lo que gran parte del contenido es **propuesta de IA pendiente de contrastar**; esto refuerza la necesidad de la auditoría de fidelidad. Detalle en [[Humano/Demostracion/04 - Resultados tecnicos]].

## Resultados técnicos observados del inventario inicial

| Materia | Archivos |
|---|---:|
| Algoritmos | 87 |
| Autómatas | 21 |
| Estructura y Semántica | 157 |
| Total | 265 |

Hay 35 notas Markdown no vacías, 5 notas vacías, 75 dibujos Excalidraw, 3 canvas, 130 imágenes y 17 PDF. De los PDF, 16 ofrecen texto extraíble y uno requiere OCR o lectura visual. Extraer texto de una diapositiva o dibujo no equivale a entender su contenido visual.

La referencia inicial de integridad se conserva en Agente/estado/baseline-inicial.json. El estado final de ejecución y pruebas se documenta en [[Humano/Demostracion/04 - Resultados tecnicos]].

## Evaluación propuesta, aún no realizada

| Dimensión | Procedimiento | Indicador |
|---|---|---|
| Integridad | Comparar hashes antes y después | Archivos originales modificados por el flujo |
| Fidelidad | Docente o estudiante contrasta una muestra de afirmaciones y ejemplos con sus fuentes | Afirmaciones respaldadas, errores y omisiones por unidad auditada |
| Navegación | Buscar recursos concretos con y sin grafo en tareas de dificultad comparable | Tiempo, acierto y dificultades observadas |
| Corrección | Introducir una petición concreta y revisar el cambio | Comentarios atendidos correctamente y pérdida de contenido no solicitado |
| Aprendizaje | Prueba inicial, estudio con tiempo registrado y prueba diferida sin IA ni apuntes | Cambio descriptivo de puntaje y errores por concepto |

Para un piloto personal, registrar tiempo y conocimientos previos. No reutilizar exactamente las mismas preguntas como única medida. Con un solo estudiante y sin asignación aleatoria no se puede atribuir causalmente un cambio al sistema. Una comparación más sólida requeriría un protocolo acordado con el docente, instrumentos comparables y más participantes.

## Limitaciones

Las respuestas de IA requieren auditoría; los enlaces pueden ser válidos y aun así no respaldar una afirmación. El inventario no mide cobertura conceptual. La extracción de texto pierde disposición, imágenes y relaciones espaciales. El prototipo no tiene interfaz propia ni seguimiento automático de dominio, y el perfil de trabajo no está implementado. Los efectos sobre aprendizaje no se han medido.

## Estructura prevista del artículo

Introducción y antecedentes; descripción del método; implementación; evaluación técnica; evaluación piloto cuando exista; discusión; limitaciones; conclusiones proporcionadas a la evidencia; referencias.

## Póster

Versión editable: `Humano/Demostracion/Poster cientifico.pptx` (A1 vertical, una diapositiva con tema, notas del orador y gráfico nativo). Se regenera con cifras actuales mediante `Agente/scripts/poster/generar_poster.js`. PDF: [[Humano/Demostracion/Poster cientifico.pdf]].

## Estructura prevista del póster (planteamiento original)

Título y subtítulo; problema y objetivo; arquitectura de los dos espacios; recorrido real de una unidad; resultados técnicos comprobados; límites y evaluación pendiente; referencias breves. El mensaje central será «fuentes preservadas, práctica y revisión humana», sin presentar una mejora educativa aún no medida.

## Referencias iniciales

- Karpicke, J. D., & Blunt, J. R. (2011). Retrieval practice produces more learning than elaborative studying with concept mapping. *Science, 331*(6018), 772–775. https://doi.org/10.1126/science.1199327
- Bastani, H., Bastani, O., Sungu, A., Ge, H., Kabakcı, Ö., & Mariman, R. (2025). Generative AI without guardrails can harm learning: Evidence from high school mathematics. *Proceedings of the National Academy of Sciences, 122*(26), e2422633122. https://doi.org/10.1073/pnas.2422633122

## Declaración de asistencia de IA provisional

Se utilizó Codex para desarrollar el prototipo y redactar propuestas de materiales y documentación. Los materiales generados se identifican como tales. El autor debe revisar el texto, las referencias y los resultados antes de presentarlos; adaptar esta declaración a las normas de la institución.
