---
origen: ia
estado: pendiente_revision_humana
perfil: estudio
materia: estructura
tipo: observaciones
ejecucion: 20261126T133640-714b85b8
fuentes: ["Humano/Materias/EstructuraYSemantica22025/cap5/Cap 5. Estructuras y semántica de lenguajes de programación.md", "Humano/Materias/EstructuraYSemantica22025/cap5/OrdenDeEvaluacion.excalidraw.md", "Humano/Materias/EstructuraYSemantica22025/cap5/efectoColateral.excalidraw.md", "Humano/Materias/EstructuraYSemantica22025/cap5/Preguntas.excalidraw.md", "Humano/Materias/EstructuraYSemantica22025/Examenes pasados/EJERCICIOS_2025.pdf", "Humano/Materias/EstructuraYSemantica22025/Examenes pasados/Ejercicios_pp.pdf"]
tags: [dos-cerebros, ia, observaciones, estructura]
---
# Estructura y Semántica 2/2025 · 09 Orden de evaluación y efectos colaterales · Observaciones

> [!warning] Propuesta de IA
> Pendiente de revisión humana. No sustituye las fuentes ni acredita dominio.

[[Humano/Estudio/estructura/Estructura 2-2025 - Mapa de estudio|Mapa de estudio]] · [[Humano/Estudio/estructura/Apuntes/Estructura 2-2025 - 09 Orden de evaluación y efectos colaterales|Apunte]] · [[Humano/Estudio/estructura/Practicas/Estructura 2-2025 - 09 Orden de evaluación y efectos colaterales - Práctica|Práctica]] · [[Humano/Estudio/estructura/Soluciones/Estructura 2-2025 - 09 Orden de evaluación y efectos colaterales - Soluciones|Soluciones]]

## Ideas clave
- **Evaluación voraz (aplicativa, estricta):** los argumentos se evalúan antes de entrar a la función.
- **Evaluación normal:** el argumento se evalúa cuando se usa (cada vez). **Perezosa:** se evalúa la primera vez que se usa y se recuerda.
- **Church-Rosser:** si una expresión **sin efectos colaterales** tiene forma normal, todos los órdenes que terminan llegan al mismo resultado. La normal termina siempre que exista resultado.
- Una función es **estricta** en un argumento si necesita evaluarlo siempre (si el argumento no termina, la función no termina).
- Los **efectos colaterales** hacen que el resultado dependa del orden y del número de evaluaciones.

## Confusiones y errores frecuentes
- Creer que perezosa y normal son iguales en costo: la normal puede repetir la evaluación; la perezosa no.
- Aplicar Church-Rosser a programas con efectos colaterales.
- Pensar que la evaluación perezosa evita errores en argumentos que **sí** se usan.

## Lo que el original deja flojo
El ejercicio de examen de Haskell (`7.0 / 0.0`) depende de la aritmética IEEE 754; el apunte lo aclara. Revisa con el docente qué respuesta espera.

## Conexiones
- Tema 08: el paso por nombre es evaluación normal.
- Tema 11: orden normal y aplicativo en el cálculo λ.

## Autoevaluación rápida
1. ¿Qué diferencia hay entre evaluación normal y perezosa?
2. ¿Qué garantiza Church-Rosser?
3. ¿`(&&)` es estricta en su segundo argumento?

## Fuentes originales

- [[Humano/Materias/EstructuraYSemantica22025/cap5/Cap 5. Estructuras y semántica de lenguajes de programación]]
- [[Humano/Materias/EstructuraYSemantica22025/cap5/OrdenDeEvaluacion.excalidraw]]
- [[Humano/Materias/EstructuraYSemantica22025/cap5/efectoColateral.excalidraw]]
- [[Humano/Materias/EstructuraYSemantica22025/cap5/Preguntas.excalidraw]]
- [[Humano/Materias/EstructuraYSemantica22025/Examenes pasados/EJERCICIOS_2025.pdf]]
- [[Humano/Materias/EstructuraYSemantica22025/Examenes pasados/Ejercicios_pp.pdf]]

## Retroalimentación

Crea un comentario con `./estudiar.sh comentar`. Los comentarios se conservan fuera de esta nota para no perderlos al regenerar.
