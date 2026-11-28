---
tags: [dos-cerebros, inicio]
---
# Dos cerebros piensan mejor que uno

**Un método de estudio con Obsidian, IA y retroalimentación humana.**

Prototipo presentado en avance el 9 de noviembre de 2026; ampliado a 13 materias el 20 de noviembre y con apuntes mejorados por tema el 26 de noviembre de 2026. La frase del título es una metáfora y una pregunta de investigación, no un resultado demostrado.

## Empezar a estudiar

- [[Humano/Estudio/00 - Indice de materias|Índice de las 13 materias]] (se regenera con los scripts)
- [[Humano/Estudio/algoritmos/Algoritmos - Mapa de estudio|Algoritmos avanzados]] · [[Humano/Estudio/automatas/Autómatas - Mapa de estudio|Autómatas]] · [[Humano/Estudio/estructura/Estructura 2-2025 - Mapa de estudio|Estructura y Semántica 2/2025]]
- [[Humano/Estudio/bi-bigdata/BI y Big Data - Mapa de estudio|BI y Big Data]] · [[Humano/Estudio/auditoria/Auditoría - Mapa de estudio|Evaluación y Auditoría]] · [[Humano/Estudio/ihc/IHC - Mapa de estudio|IHC]] · [[Humano/Estudio/robotica/Robótica - Mapa de estudio|Robótica]] · [[Humano/Estudio/simulacion/Simulación - Mapa de estudio|Simulación]]
- [[Humano/Estudio/ia2/IA 2 - Mapa de estudio|IA 2]] · [[Humano/Estudio/npl/PLN - Mapa de estudio|PLN]] · [[Humano/Estudio/estructura-1-2025/Estructura 1-2025 - Mapa de estudio|Estructura 1/2025]] · [[Humano/Estudio/taller-grado-1/Taller de Grado 1 - Mapa de estudio|Taller de Grado 1]] · [[Humano/Estudio/taller-grado-2/Taller de Grado 2 - Mapa de estudio|Taller de Grado 2]]
- [[Humano/00 - Ruta de aprendizaje.canvas|Ruta visual del método]]
- [[Humano/03 - Usar el grafo|Usar el grafo como navegación]]

## Cómo funciona

1. **Aportas materiales.** Los apuntes originales de cada materia viven en `Humano/Materias` (movidos desde Material/Carrera con enlaces actualizados; contenido sin cambios). Una materia nueva se incorpora con `./estudiar.sh nueva <carpeta>`.
2. **El agente procesa.** Su contexto, reglas, configuración, extracciones y ejecuciones están en Agente.
3. **Recibes materiales separados.** Los resultados del perfil estudio están en Humano/Estudio. Se identifican como IA pendiente de revisión y conservan referencias a originales.
4. **Practicas antes de mirar las respuestas.** Los simulacros son propuestas del sistema, no predicciones de exámenes docentes.
5. **Comentas y corriges.** Humano/Comentarios conserva tus solicitudes. La corrección deja respaldo de la versión anterior y espera tu aceptación.

## Estructura de los dos cerebros

| Cerebro | Carpeta | Contenido |
|---|---|---|
| Humano | `Humano/Materias` | Originales de las 13 materias (no se modifican) |
| Humano | `Humano/Estudio` | Por materia y **por tema**: apunte mejorado (tus notas reescritas y ampliadas; ➕ marca lo añadido), observaciones, práctica y soluciones del tema; al final, un simulacro de la materia con sus soluciones. Cada archivo empieza por la materia y lleva el tema (`Robótica - 04 Morfología… - Práctica`) |
| Humano | `Humano/Comentarios` | Solicitudes de corrección del estudiante |
| Agente | `Agente/` | Criterios, configuración, scripts, extracciones, ejecuciones y pruebas |

## Estudio y trabajo son perfiles distintos

**Estudio:** apuntes, conceptos, práctica, simulacro y soluciones. Contexto limitado a cada materia.

**Trabajo:** perfil previsto pero desactivado. Sus entregables pueden ser ficha de cliente, requisitos, ideas, decisiones y próximos pasos. Antes de habilitarlo se debe elegir un cliente y sus fuentes; no se mezclan clientes ni se genera material académico para ellos.

## Exposición y manejo

- [[Humano/Demostracion/01 - Guion de demostracion|Guion para mostrar avances]]
- [[Humano/Demostracion/02 - Avance cientifico|Planteamiento del artículo y futuro póster]]
- [[Humano/Demostracion/03 - Guia de scripts|Ejecutar y comentar]]
- [[Humano/Demostracion/Poster cientifico.pdf|Póster científico A1 (PDF)]] · editable: `Humano/Demostracion/Poster cientifico.pptx`
- [[Humano/Demostracion/Poster de avance.pdf|Póster de avance del 9 de noviembre (histórico)]]

## Qué significa conservar información

Los originales no se reemplazan; el compendio permite abrirlos todos y el inventario conserva sus huellas SHA-256. Esto permite comprobar cambios de archivos. **No demuestra que la IA haya comprendido o incorporado toda su información.** La cobertura conceptual y visual sigue requiriendo revisión.
