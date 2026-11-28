---
origen: ia
estado: pendiente_revision_humana
perfil: estudio
materia: estructura
tipo: observaciones
ejecucion: 20261126T133640-714b85b8
fuentes: ["Humano/Materias/EstructuraYSemantica22025/cap5/Cap 5. Estructuras y semántica de lenguajes de programación.md", "Humano/Materias/EstructuraYSemantica22025/cap5/Cap5_Subprogramas.pdf", "Humano/Materias/EstructuraYSemantica22025/cap5/introduccion.excalidraw.md", "Humano/Materias/EstructuraYSemantica22025/cap5/funcion.excalidraw.md", "Humano/Materias/EstructuraYSemantica22025/cap5/ParametrosyArgumentos.excalidraw.md", "Humano/Materias/EstructuraYSemantica22025/cap5/Mecanismodepasodeparametros.excalidraw.md", "Humano/Materias/EstructuraYSemantica22025/cap5/PasoDeParametrosPorDefinicion.excalidraw.md", "Humano/Materias/EstructuraYSemantica22025/Examenes pasados/EJERCICIOS_2025.pdf", "Humano/Materias/EstructuraYSemantica22025/Examenes pasados/ejemplo_examen1.pdf", "Humano/Materias/EstructuraYSemantica22025/Examenes pasados/ExamenPP1.excalidraw.md", "Humano/Materias/EstructuraYSemantica22025/Examenes pasados/Drawing 2025-09-29 11.40.02.excalidraw.md"]
tags: [dos-cerebros, ia, observaciones, estructura]
---
# Estructura y Semántica 2/2025 · 08 Subprogramas y paso de parámetros · Observaciones

> [!warning] Propuesta de IA
> Pendiente de revisión humana. No sustituye las fuentes ni acredita dominio.

[[Humano/Estudio/estructura/Estructura 2-2025 - Mapa de estudio|Mapa de estudio]] · [[Humano/Estudio/estructura/Apuntes/Estructura 2-2025 - 08 Subprogramas y paso de parámetros|Apunte]] · [[Humano/Estudio/estructura/Practicas/Estructura 2-2025 - 08 Subprogramas y paso de parámetros - Práctica|Práctica]] · [[Humano/Estudio/estructura/Soluciones/Estructura 2-2025 - 08 Subprogramas y paso de parámetros - Soluciones|Soluciones]]

## Ideas clave
- **Función:** abstracción de una expresión (devuelve un valor). **Procedimiento:** abstracción de un comando (cambia el estado).
- **Parámetro formal:** el nombre en la declaración. **Actual (argumento):** la expresión en la llamada.
- Mecanismos **por copia:** valor (copia de entrada), resultado (copia de salida al terminar), valor-resultado (ambas).
- Mecanismos **por enlace (definición):** referencia (el formal es un alias de la variable actual), nombre (el argumento se reevalúa cada vez que se usa).
- Valor-resultado y referencia dan el mismo resultado **salvo con alias** (la misma variable pasada dos veces, o accedida como global).

## Confusiones y errores frecuentes
- Pensar que pasar un puntero por valor es paso por referencia: se copia el puntero; el efecto es parecido pero el mecanismo es valor.
- Olvidar en qué momento se copia de vuelta en valor-resultado (y a qué dirección, si el índice cambió).
- Confundir paso por nombre con paso por referencia: el nombre reevalúa la expresión (`a[i]` puede referirse a otro elemento si `i` cambia).

## Lo que el original deja flojo
El ejercicio de examen (`adicionar`/`normal`) está resuelto; faltan ejemplos con alias que distingan referencia de valor-resultado.

## Conexiones
- Tema 07: referencia y alias comparten celdas del almacén.
- Tema 09: el paso por nombre corresponde a la evaluación perezosa sin memoria.

## Autoevaluación rápida
1. ¿Qué diferencia hay entre función y procedimiento?
2. ¿Cuándo dan resultados distintos referencia y valor-resultado?
3. ¿Qué mecanismo usa Java para los objetos?

## Fuentes originales

- [[Humano/Materias/EstructuraYSemantica22025/cap5/Cap 5. Estructuras y semántica de lenguajes de programación]]
- [[Humano/Materias/EstructuraYSemantica22025/cap5/Cap5_Subprogramas.pdf]]
- [[Humano/Materias/EstructuraYSemantica22025/cap5/introduccion.excalidraw]]
- [[Humano/Materias/EstructuraYSemantica22025/cap5/funcion.excalidraw]]
- [[Humano/Materias/EstructuraYSemantica22025/cap5/ParametrosyArgumentos.excalidraw]]
- [[Humano/Materias/EstructuraYSemantica22025/cap5/Mecanismodepasodeparametros.excalidraw]]
- [[Humano/Materias/EstructuraYSemantica22025/cap5/PasoDeParametrosPorDefinicion.excalidraw]]
- [[Humano/Materias/EstructuraYSemantica22025/Examenes pasados/EJERCICIOS_2025.pdf]]
- [[Humano/Materias/EstructuraYSemantica22025/Examenes pasados/ejemplo_examen1.pdf]]
- [[Humano/Materias/EstructuraYSemantica22025/Examenes pasados/ExamenPP1.excalidraw]]
- [[Humano/Materias/EstructuraYSemantica22025/Examenes pasados/Drawing 2025-09-29 11.40.02.excalidraw]]

## Retroalimentación

Crea un comentario con `./estudiar.sh comentar`. Los comentarios se conservan fuera de esta nota para no perderlos al regenerar.
