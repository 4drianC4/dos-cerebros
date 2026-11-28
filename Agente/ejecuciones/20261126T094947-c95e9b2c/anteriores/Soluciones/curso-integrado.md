---
origen: ia
estado: pendiente_revision_humana
perfil: estudio
materia: auditoria
tipo: soluciones
ejecucion: 20261120T181713-f5e7066b
fuentes: ["Humano/Materias/Apuntes Evaluación y Auditoría/1. Introducción.md", "Humano/Materias/Apuntes Evaluación y Auditoría/1.2 Introducción.md", "Humano/Materias/Apuntes Evaluación y Auditoría/2.1 Técnicas de prueba de Software.md", "Humano/Materias/Apuntes Evaluación y Auditoría/6. Pruebas de usabilidad.md", "Humano/Materias/Apuntes Evaluación y Auditoría/Auditoria.md", "Humano/Materias/Apuntes Evaluación y Auditoría/Causa y Efecto.md", "Humano/Materias/Apuntes Evaluación y Auditoría/Complejidad de McCabe.md", "Humano/Materias/Apuntes Evaluación y Auditoría/Diseño de pruebas de caja negra BVA.md", "Humano/Materias/Apuntes Evaluación y Auditoría/Encuenstas.md", "Humano/Materias/Apuntes Evaluación y Auditoría/Evaluación y Auditoría.md", "Humano/Materias/Apuntes Evaluación y Auditoría/PLAN DE PRUEBAS.md", "Humano/Materias/Apuntes Evaluación y Auditoría/Pruebas de caja blanca.md", "Humano/Materias/Apuntes Evaluación y Auditoría/Pruebas del sistema (uat).md"]
tags: [dos-cerebros, ia, soluciones]
---
# Evaluación y Auditoría: soluciones

> [!warning] Propuesta de IA
> Pendiente de revisión humana. No sustituye las fuentes ni acredita dominio.

[[Humano/Estudio/auditoria/00 - Mapa de estudio|Mapa de estudio]]

[[Humano/Estudio/auditoria/Apuntes/curso-integrado|Apuntes]] · [[Humano/Estudio/auditoria/Observaciones/curso-integrado|Observaciones]] · [[Humano/Estudio/auditoria/Practicas/curso-integrado|Practicas]] · [[Humano/Estudio/auditoria/Simulacros/curso-integrado|Simulacros]]

### Solución P1
«¿Qué porcentaje de transacciones se completa sin error?» o «¿cuál es el tiempo medio de respuesta?»: preguntas medibles.

### Solución P2
Entidad: API; atributo: tiempo de respuesta; regla: milisegundos medidos desde la solicitud hasta la respuesta (p. ej., percentil 95).

### Solución P3
Defecto: comportamiento no deseado; falta: causa en el código; falla: desviación que observa el usuario final.

### Solución P4
Repetir las mismas pruebas deja de encontrar defectos nuevos; revisar y ampliar continuamente el plan.

### Solución P5
V(G) = 9 − 7 + 2 = 4: cuatro caminos independientes; programa simple (≤ 10); al menos cuatro casos.

### Solución P6
Clases: < 100 (no válida), 100–500 (válida), > 500 (no válida). Límites: 99, 100, 101, 499, 500, 501.

### Solución P7
Alfa: equipo interno. Beta: usuarios reales en entorno real. Aceptación: el cliente verifica que cumple requisitos para aceptar la entrega.

### Solución P8
Válidos: «Evaluar los controles de acceso al sistema de ventas»; «Identificar riesgos en el respaldo de datos». Inválido: «Implementar un sistema de respaldo» (es desarrollo, no auditoría).

### Solución P9
Planificación → ejecución → dictamen.

### Solución S1
Presencia de defectos; imposible probarlo todo; probar temprano; agrupación de defectos; paradoja del pesticida; [falacia de ausencia de errores, propuesta de IA]; dependencia del contexto.

### Solución S2
Decisiones: `x > 0` y `x % 2 == 0` → V(G) = 2 + 1 = 3. Con nodos y aristas (leer, d1, d2, par, impar, no positivo, fin = 7 nodos; 8 aristas): 8 − 7 + 2 = 3. Caminos: x = 4 → «par»; x = 3 → «impar»; x = −1 → «no positivo».

### Solución S3
| Entrada | Esperada |
|---|---|
| moto | 3 Bs |
| auto | 5 Bs |
| camión | 10 Bs |
| bicicleta (no válida) | error / rechazo |

### Solución S4
Rama izquierda descendente (requisitos → diseño detallado), rama derecha ascendente (unitarias → aceptación), cada nivel con su prueba. Las revisiones de documentos de la rama izquierda son pruebas estáticas.

### Solución S5
5 estudiantes por ronda, nuevos y antiguos; escenarios: inscribirse a 3 materias, cambiar un paralelo, descargar comprobante; registrar tiempo, errores, éxito y comentarios; cuestionario final.

### Solución S6
Objetivos: evaluar el control de stock, verificar la integridad de registros de vencimiento, identificar accesos no autorizados. Herramientas: lista de verificación, entrevistas o cuestionarios.

**Rúbrica:** procedimiento 50 %, resultado 30 %, justificación 20 %.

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
